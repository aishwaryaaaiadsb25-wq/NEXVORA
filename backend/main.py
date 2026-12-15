"""NEXVORA API - FastAPI + SQLite."""
import hashlib
import hmac
import json
import os
import random
import re
import secrets
import sqlite3
import uuid
from contextlib import asynccontextmanager
from datetime import datetime, timedelta, timezone
from pathlib import Path

from fastapi import Depends, FastAPI, Header, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field


def load_env_file():
    """Tiny .env loader so no extra dependency is needed."""
    path = Path(__file__).resolve().parent / ".env"
    if not path.exists():
        return
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            key, value = line.split("=", 1)
            os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


load_env_file()

import db  # noqa: E402  (after env load)
import mentor  # noqa: E402
from logic import (  # noqa: E402
    FINAL_ASSESSMENT_QUESTIONS, FINAL_ASSESSMENT_XP, LESSON_PERFECT_BONUS, LESSON_QUIZ_PASS,
    PASS_PERCENT, award_xp, badge_catalogue, check_badges, course_progress, get_stats, local_date, now_iso,
)

APP_NAME = "NEXVORA"
BATTLE_COUNTS = {5, 10}
SECONDS_PER_BATTLE_QUESTION = 30
BATTLE_GRACE_SECONDS = 20
BATTLE_XP_PER_CORRECT = 10
BATTLE_PERFECT_BONUS = 25


@asynccontextmanager
async def lifespan(app: FastAPI):
    db.initialize_database()
    yield


app = FastAPI(title=APP_NAME, description="Learn. Explore. Build. Level Up.", version="3.0.0", lifespan=lifespan)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[f"http://{host}:{port}" for host in ("localhost", "127.0.0.1") for port in (5173, 4173, 3000)],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


def connect():
    return db.get_connection()


# =============================================================== auth
def hash_password(password, salt):
    return hashlib.pbkdf2_hmac("sha256", password.encode(), bytes.fromhex(salt), 120_000).hex()


class AuthRequest(BaseModel):
    username: str = Field(min_length=3, max_length=30)
    password: str = Field(min_length=6, max_length=100)
    display_name: str | None = Field(default=None, max_length=60)


def current_user(authorization: str | None = Header(default=None)):
    if not authorization or not authorization.lower().startswith("bearer "):
        raise HTTPException(status_code=401, detail="Please log in.")
    token = authorization.split(" ", 1)[1].strip()
    with connect() as connection:
        row = connection.execute(
            "SELECT u.id, u.username, u.display_name FROM sessions s JOIN users u ON u.id = s.user_id WHERE s.token = ?",
            (token,)).fetchone()
    if row is None:
        raise HTTPException(status_code=401, detail="Your session has expired. Please log in again.")
    return {"id": row["id"], "username": row["username"], "display_name": row["display_name"], "token": token}


def new_session(connection, user_id):
    token = secrets.token_urlsafe(32)
    connection.execute("INSERT INTO sessions (token, user_id, created_at) VALUES (?, ?, ?)", (token, user_id, now_iso()))
    return token


@app.post("/api/auth/register")
def register(request: AuthRequest):
    username = request.username.strip()
    if not re.fullmatch(r"[A-Za-z0-9_.-]{3,30}", username):
        raise HTTPException(status_code=422, detail="Username may only contain letters, numbers, dots, dashes and underscores.")
    salt = secrets.token_hex(16)
    with connect() as connection:
        try:
            cursor = connection.execute(
                "INSERT INTO users (username, display_name, password_hash, salt, created_at) VALUES (?, ?, ?, ?, ?)",
                (username, (request.display_name or username).strip() or username, hash_password(request.password, salt), salt, now_iso()))
        except sqlite3.IntegrityError:
            raise HTTPException(status_code=409, detail="That username is already taken.")
        token = new_session(connection, cursor.lastrowid)
        connection.commit()
        user = connection.execute("SELECT id, username, display_name FROM users WHERE id = ?", (cursor.lastrowid,)).fetchone()
    return {"token": token, "user": dict(user)}


@app.post("/api/auth/login")
def login(request: AuthRequest):
    with connect() as connection:
        row = connection.execute("SELECT * FROM users WHERE username = ?", (request.username.strip(),)).fetchone()
        if row is None or not hmac.compare_digest(hash_password(request.password, row["salt"]), row["password_hash"]):
            raise HTTPException(status_code=401, detail="Incorrect username or password.")
        token = new_session(connection, row["id"])
        connection.commit()
    return {"token": token, "user": {"id": row["id"], "username": row["username"], "display_name": row["display_name"]}}


@app.post("/api/auth/logout")
def logout(user=Depends(current_user)):
    with connect() as connection:
        connection.execute("DELETE FROM sessions WHERE token = ?", (user["token"],))
        connection.commit()
    return {"success": True}


@app.get("/api/auth/me")
def me(user=Depends(current_user)):
    return {"id": user["id"], "username": user["username"], "display_name": user["display_name"]}


# =============================================================== health
@app.get("/")
def root():
    return {"app": APP_NAME, "message": "Learn. Explore. Build. Level Up.", "status": "running"}


@app.get("/api/health")
def health():
    try:
        with connect() as connection:
            courses = connection.execute("SELECT COUNT(*) AS n FROM courses").fetchone()["n"]
            lessons = connection.execute("SELECT COUNT(*) AS n FROM lessons").fetchone()["n"]
            questions = connection.execute("SELECT COUNT(*) AS n FROM questions").fetchone()["n"]
    except sqlite3.Error as exc:
        raise HTTPException(status_code=503, detail=f"Database unavailable: {exc}")
    return {"app": APP_NAME, "status": "running", "database": "connected",
            "courses": courses, "lessons": lessons, "questions": questions}


# =============================================================== helpers
def public_question(row):
    return {"id": row["id"], "prompt": row["prompt"], "options": json.loads(row["options"])}


def grade(connection, question_ids, answers):
    """Grade answers server-side. answers maps question id -> chosen option index (or null)."""
    placeholders = ",".join("?" * len(question_ids))
    rows = {r["id"]: r for r in connection.execute(
        f"SELECT * FROM questions WHERE id IN ({placeholders})", list(question_ids))}
    results, correct = [], 0
    for qid in question_ids:
        row = rows[qid]
        chosen = answers.get(qid)
        is_correct = isinstance(chosen, int) and chosen == row["answer_index"]
        correct += is_correct
        options = json.loads(row["options"])
        results.append({
            "id": qid, "prompt": row["prompt"], "options": options, "chosen": chosen,
            "answer_index": row["answer_index"], "correct": is_correct, "explanation": row["explanation"],
        })
    return correct, results


def lesson_row(connection, lesson_id):
    row = connection.execute(
        "SELECT l.*, c.name AS course_name, c.color AS course_color FROM lessons l JOIN courses c ON c.id = l.course_id WHERE l.id = ?",
        (lesson_id,)).fetchone()
    if row is None:
        raise HTTPException(status_code=404, detail="Lesson not found.")
    return row


# =============================================================== courses & lessons
@app.get("/api/courses")
def list_courses(user=Depends(current_user)):
    with connect() as connection:
        return course_progress(connection, user["id"])


@app.get("/api/courses/{course_id}")
def get_course(course_id: str, user=Depends(current_user)):
    with connect() as connection:
        course = next((c for c in course_progress(connection, user["id"]) if c["id"] == course_id), None)
        if course is None:
            raise HTTPException(status_code=404, detail="Course not found.")
        lessons = connection.execute("""
            SELECT l.id, l.position, l.title, l.summary, l.xp, l.difficulty,
                   (SELECT completed_at FROM lesson_completions lc WHERE lc.lesson_id = l.id AND lc.user_id = ?) AS completed_at,
                   (SELECT MAX(correct) FROM quiz_attempts qa WHERE qa.ref_id = l.id AND qa.kind = 'lesson' AND qa.user_id = ?) AS best_quiz
            FROM lessons l WHERE l.course_id = ? ORDER BY l.position""", (user["id"], user["id"], course_id)).fetchall()
        course["lessons"] = [dict(r) | {"completed": r["completed_at"] is not None} for r in lessons]
        course["final_unlocked"] = course["all_lessons_done"]
        course["final_questions"] = FINAL_ASSESSMENT_QUESTIONS
        return course


@app.get("/api/lessons/{lesson_id}")
def get_lesson(lesson_id: str, user=Depends(current_user)):
    with connect() as connection:
        row = lesson_row(connection, lesson_id)
        questions = connection.execute("SELECT * FROM questions WHERE lesson_id = ? ORDER BY id", (lesson_id,)).fetchall()
        completed = connection.execute(
            "SELECT completed_at FROM lesson_completions WHERE user_id = ? AND lesson_id = ?", (user["id"], lesson_id)).fetchone()
        best = connection.execute(
            "SELECT MAX(correct) AS best FROM quiz_attempts WHERE user_id = ? AND kind = 'lesson' AND ref_id = ?",
            (user["id"], lesson_id)).fetchone()["best"]
        siblings = connection.execute(
            "SELECT id, title, position FROM lessons WHERE course_id = ? ORDER BY position", (row["course_id"],)).fetchall()
        index = next(i for i, s in enumerate(siblings) if s["id"] == lesson_id)
        return {
            "id": row["id"], "course_id": row["course_id"], "course_name": row["course_name"],
            "course_color": row["course_color"], "position": row["position"], "total_lessons": len(siblings),
            "title": row["title"], "summary": row["summary"], "theory": row["theory"], "code": row["code"],
            "code_language": row["code_language"], "real_world": row["real_world"], "exercise": row["exercise"],
            "key_points": json.loads(row["key_points"]), "youtube_query": row["youtube_query"],
            "xp": row["xp"], "difficulty": row["difficulty"],
            "completed": completed is not None, "completed_at": completed["completed_at"] if completed else None,
            "best_quiz": best, "pass_mark": LESSON_QUIZ_PASS,
            "questions": [public_question(q) for q in questions],
            "previous": dict(siblings[index - 1]) if index > 0 else None,
            "next": dict(siblings[index + 1]) if index < len(siblings) - 1 else None,
        }


class QuizSubmission(BaseModel):
    answers: dict[str, int | None]


@app.post("/api/lessons/{lesson_id}/quiz")
def submit_lesson_quiz(lesson_id: str, submission: QuizSubmission, user=Depends(current_user)):
    with connect() as connection:
        lesson = lesson_row(connection, lesson_id)
        question_ids = [r["id"] for r in connection.execute(
            "SELECT id FROM questions WHERE lesson_id = ? ORDER BY id", (lesson_id,))]
        correct, results = grade(connection, question_ids, submission.answers)
        total = len(question_ids)
        connection.execute(
            "INSERT INTO quiz_attempts (user_id, kind, ref_id, correct, total, created_at) VALUES (?, 'lesson', ?, ?, ?, ?)",
            (user["id"], lesson_id, correct, total, now_iso()))
        passed = correct >= LESSON_QUIZ_PASS
        awarded, newly_completed = 0, False
        if passed:
            cursor = connection.execute(
                "INSERT OR IGNORE INTO lesson_completions (user_id, lesson_id, completed_at) VALUES (?, ?, ?)",
                (user["id"], lesson_id, now_iso()))
            newly_completed = cursor.rowcount > 0
            awarded += award_xp(connection, user["id"], "lesson", lesson_id, lesson["xp"])
            if correct == total:
                awarded += award_xp(connection, user["id"], "lesson-perfect", lesson_id, LESSON_PERFECT_BONUS)
        new_badges = check_badges(connection, user["id"])
        connection.commit()
        course = next(c for c in course_progress(connection, user["id"]) if c["id"] == lesson["course_id"])
    return {
        "passed": passed, "correct": correct, "total": total, "pass_mark": LESSON_QUIZ_PASS, "results": results,
        "awarded_xp": awarded, "newly_completed": newly_completed, "new_badges": new_badges,
        "course_all_lessons_done": course["all_lessons_done"],
    }


# =============================================================== final assessment & certificate
def require_course(connection, course_id):
    course = connection.execute("SELECT * FROM courses WHERE id = ?", (course_id,)).fetchone()
    if course is None:
        raise HTTPException(status_code=404, detail="Course not found.")
    return course


@app.get("/api/courses/{course_id}/final")
def start_final_assessment(course_id: str, user=Depends(current_user)):
    with connect() as connection:
        course = require_course(connection, course_id)
        progress = next(c for c in course_progress(connection, user["id"]) if c["id"] == course_id)
        if not progress["all_lessons_done"]:
            raise HTTPException(status_code=403, detail="Complete all lessons in this course to unlock the final assessment.")
        rows = connection.execute("SELECT * FROM questions WHERE course_id = ?", (course_id,)).fetchall()
        picked = random.sample(rows, min(FINAL_ASSESSMENT_QUESTIONS, len(rows)))
        return {"course_id": course_id, "course_name": course["name"], "pass_percent": PASS_PERCENT,
                "questions": [public_question(q) for q in picked]}


@app.post("/api/courses/{course_id}/final")
def submit_final_assessment(course_id: str, submission: QuizSubmission, user=Depends(current_user)):
    with connect() as connection:
        course = require_course(connection, course_id)
        progress = next(c for c in course_progress(connection, user["id"]) if c["id"] == course_id)
        if not progress["all_lessons_done"]:
            raise HTTPException(status_code=403, detail="Complete all lessons first.")
        valid = {r["id"] for r in connection.execute("SELECT id FROM questions WHERE course_id = ?", (course_id,))}
        question_ids = [qid for qid in submission.answers if qid in valid]
        if len(question_ids) != len(submission.answers) or not question_ids:
            raise HTTPException(status_code=422, detail="Invalid assessment submission.")
        correct, results = grade(connection, question_ids, submission.answers)
        total = len(question_ids)
        score = round(correct / total * 100)
        passed = score >= PASS_PERCENT
        connection.execute(
            "INSERT INTO quiz_attempts (user_id, kind, ref_id, correct, total, created_at) VALUES (?, 'final', ?, ?, ?, ?)",
            (user["id"], course_id, correct, total, now_iso()))
        existing = connection.execute(
            "SELECT * FROM final_assessments WHERE user_id = ? AND course_id = ?", (user["id"], course_id)).fetchone()
        if existing is None:
            connection.execute(
                "INSERT INTO final_assessments (user_id, course_id, best_score, attempts, passed_at) VALUES (?, ?, ?, 1, ?)",
                (user["id"], course_id, score, now_iso() if passed else None))
        else:
            connection.execute(
                "UPDATE final_assessments SET best_score = MAX(best_score, ?), attempts = attempts + 1, "
                "passed_at = COALESCE(passed_at, ?) WHERE user_id = ? AND course_id = ?",
                (score, now_iso() if passed else None, user["id"], course_id))
        awarded, certificate_id = 0, None
        if passed:
            awarded = award_xp(connection, user["id"], "final", course_id, FINAL_ASSESSMENT_XP)
            certificate_id = issue_certificate(connection, user["id"], course_id)
        new_badges = check_badges(connection, user["id"])
        connection.commit()
    return {"passed": passed, "score": score, "correct": correct, "total": total, "pass_percent": PASS_PERCENT,
            "results": results, "awarded_xp": awarded, "certificate_id": certificate_id,
            "course_name": course["name"], "new_badges": new_badges}


def issue_certificate(connection, user_id, course_id):
    row = connection.execute(
        "SELECT certificate_id FROM certificates WHERE user_id = ? AND course_id = ?", (user_id, course_id)).fetchone()
    if row:
        return row["certificate_id"]
    certificate_id = f"NXV-{course_id[:3].upper()}-{uuid.uuid4().hex[:8].upper()}"
    connection.execute(
        "INSERT INTO certificates (certificate_id, user_id, course_id, issued_at) VALUES (?, ?, ?, ?)",
        (certificate_id, user_id, course_id, now_iso()))
    return certificate_id


@app.get("/api/courses/{course_id}/certificate")
def get_certificate(course_id: str, user=Depends(current_user)):
    with connect() as connection:
        course = require_course(connection, course_id)
        row = connection.execute(
            "SELECT * FROM certificates WHERE user_id = ? AND course_id = ?", (user["id"], course_id)).fetchone()
        if row is None:
            progress = next(c for c in course_progress(connection, user["id"]) if c["id"] == course_id)
            missing = []
            if not progress["all_lessons_done"]:
                missing.append(f"complete all lessons ({progress['completed_lessons']}/{progress['lesson_count']} done)")
            if not progress["final_passed_at"]:
                missing.append(f"pass the final assessment ({PASS_PERCENT}% or higher)")
            raise HTTPException(status_code=403, detail="To earn this certificate you must " + " and ".join(missing) + ".")
        final = connection.execute(
            "SELECT best_score FROM final_assessments WHERE user_id = ? AND course_id = ?", (user["id"], course_id)).fetchone()
        lesson_count = connection.execute("SELECT COUNT(*) AS n FROM lessons WHERE course_id = ?", (course_id,)).fetchone()["n"]
    return {
        "certificate_id": row["certificate_id"], "student_name": user["display_name"], "course_id": course_id,
        "course_name": course["name"], "issued_at": row["issued_at"], "issued_date": local_date(row["issued_at"]),
        "final_score": final["best_score"] if final else None, "lessons": lesson_count,
    }


# =============================================================== boss battle
@app.get("/api/boss-battle/start")
def start_boss_battle(count: int = Query(default=5), user=Depends(current_user)):
    if count not in BATTLE_COUNTS:
        raise HTTPException(status_code=422, detail="Choose 5 or 10 questions.")
    with connect() as connection:
        rows = connection.execute("SELECT * FROM questions").fetchall()
        picked = random.sample(rows, count)
        token = secrets.token_urlsafe(16)
        limit = count * SECONDS_PER_BATTLE_QUESTION
        connection.execute(
            "INSERT INTO battle_sessions (token, user_id, question_ids, started_at, time_limit) VALUES (?, ?, ?, ?, ?)",
            (token, user["id"], json.dumps([r["id"] for r in picked]), now_iso(), limit))
        connection.commit()
    return {"token": token, "time_limit": limit, "seconds_per_question": SECONDS_PER_BATTLE_QUESTION,
            "questions": [public_question(q) for q in picked]}


class BattleSubmission(BaseModel):
    token: str
    answers: dict[str, int | None]


@app.post("/api/boss-battle/submit")
def submit_boss_battle(submission: BattleSubmission, user=Depends(current_user)):
    with connect() as connection:
        session = connection.execute(
            "SELECT * FROM battle_sessions WHERE token = ? AND user_id = ?", (submission.token, user["id"])).fetchone()
        if session is None:
            raise HTTPException(status_code=404, detail="Battle not found.")
        if session["used"]:
            raise HTTPException(status_code=409, detail="This battle has already been submitted.")
        started = datetime.fromisoformat(session["started_at"])
        elapsed = int((datetime.now(timezone.utc) - started).total_seconds())
        if elapsed > session["time_limit"] + BATTLE_GRACE_SECONDS:
            connection.execute("UPDATE battle_sessions SET used = 1 WHERE token = ?", (submission.token,))
            connection.commit()
            raise HTTPException(status_code=410, detail="This battle expired. Start a new one.")
        question_ids = json.loads(session["question_ids"])
        correct, results = grade(connection, question_ids, submission.answers)
        total = len(question_ids)
        wrong = total - correct
        score = round(correct / total * 100)
        xp = correct * BATTLE_XP_PER_CORRECT + (BATTLE_PERFECT_BONUS if correct == total else 0)
        time_taken = min(elapsed, session["time_limit"])
        cursor = connection.execute(
            "INSERT INTO battles (user_id, total, correct, wrong, score, time_taken, xp_earned, created_at) VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
            (user["id"], total, correct, wrong, score, time_taken, xp, now_iso()))
        award_xp(connection, user["id"], "battle", cursor.lastrowid, xp)
        connection.execute("UPDATE battle_sessions SET used = 1 WHERE token = ?", (submission.token,))
        new_badges = check_badges(connection, user["id"])
        connection.commit()
    return {"battle_id": cursor.lastrowid, "total": total, "correct": correct, "wrong": wrong, "score": score,
            "victory": score >= PASS_PERCENT, "time_taken": time_taken, "time_limit": session["time_limit"],
            "awarded_xp": xp, "results": results, "new_badges": new_badges}


@app.get("/api/boss-battle/history")
def boss_battle_history(user=Depends(current_user)):
    with connect() as connection:
        rows = connection.execute(
            "SELECT id, total, correct, wrong, score, time_taken, xp_earned, created_at FROM battles "
            "WHERE user_id = ? ORDER BY id DESC LIMIT 50", (user["id"],)).fetchall()
        stats = get_stats(connection, user["id"])
    return {"battles": [dict(r) for r in rows], "played": stats["battles_played"],
            "best_score": stats["best_battle_score"], "perfect": stats["perfect_battles"]}


# =============================================================== dashboard, progress, achievements
@app.get("/api/dashboard")
def dashboard(user=Depends(current_user)):
    with connect() as connection:
        stats = get_stats(connection, user["id"])
        courses = course_progress(connection, user["id"])
        nxt = mentor.next_lesson(connection, user["id"])
        recent = connection.execute(
            "SELECT badge_id, earned_at FROM user_badges WHERE user_id = ? ORDER BY earned_at DESC LIMIT 3",
            (user["id"],)).fetchall()
        catalogue = {b["id"]: b for b in badge_catalogue(connection)}
    in_progress = [c for c in courses if 0 < c["completed_lessons"] and not c["completed"]]
    untouched = [c for c in courses if c["completed_lessons"] == 0]
    recommended = (in_progress + untouched)[:4]
    stats.pop("activity_dates")
    return {
        "user": {"display_name": user["display_name"]}, "stats": stats, "continue": nxt,
        "recommended": recommended,
        "recent_badges": [catalogue[r["badge_id"]] | {"earned_at": r["earned_at"]} for r in recent if r["badge_id"] in catalogue],
    }


@app.get("/api/achievements")
def achievements(user=Depends(current_user)):
    with connect() as connection:
        stats = get_stats(connection, user["id"])
        new = check_badges(connection, user["id"], stats)
        connection.commit()
        earned = {r["badge_id"]: r["earned_at"] for r in connection.execute(
            "SELECT badge_id, earned_at FROM user_badges WHERE user_id = ?", (user["id"],))}
        catalogue = badge_catalogue(connection)
    badges = []
    for badge in catalogue:
        current = stats.get(badge["stat"], 0) if badge["stat"] else (1 if badge["id"] in earned else 0)
        badges.append(badge | {"earned": badge["id"] in earned, "earned_at": earned.get(badge["id"]),
                               "current": min(current, badge["target"])})
    return {"badges": badges, "earned": len(earned), "total": len(badges), "new_badges": new}


@app.get("/api/progress")
def progress(user=Depends(current_user)):
    with connect() as connection:
        stats = get_stats(connection, user["id"])
        courses = course_progress(connection, user["id"])
        today = datetime.now().date()
        start = today - timedelta(days=13)
        per_day = {(start + timedelta(days=i)).isoformat(): 0 for i in range(14)}
        for row in connection.execute("SELECT xp, created_at FROM xp_events WHERE user_id = ?", (user["id"],)):
            day = local_date(row["created_at"])
            if day in per_day:
                per_day[day] += row["xp"]
        quizzes = connection.execute("""
            SELECT qa.kind, qa.ref_id, qa.correct, qa.total, qa.created_at,
                   COALESCE(l.title, c.name) AS title
            FROM quiz_attempts qa
            LEFT JOIN lessons l ON qa.kind = 'lesson' AND l.id = qa.ref_id
            LEFT JOIN courses c ON qa.kind = 'final' AND c.id = qa.ref_id
            WHERE qa.user_id = ? ORDER BY qa.id DESC LIMIT 15""", (user["id"],)).fetchall()
        certificates = connection.execute("""
            SELECT ce.certificate_id, ce.course_id, ce.issued_at, c.name AS course_name
            FROM certificates ce JOIN courses c ON c.id = ce.course_id WHERE ce.user_id = ? ORDER BY ce.issued_at DESC""",
            (user["id"],)).fetchall()
        battles = connection.execute(
            "SELECT id, total, correct, score, xp_earned, created_at FROM battles WHERE user_id = ? ORDER BY id DESC LIMIT 5",
            (user["id"],)).fetchall()
    dates = stats.pop("activity_dates")
    return {
        "stats": stats, "courses": courses, "active_dates": dates,
        "xp_by_day": [{"date": d, "xp": xp} for d, xp in per_day.items()],
        "quiz_history": [dict(r) for r in quizzes], "certificates": [dict(r) for r in certificates],
        "recent_battles": [dict(r) for r in battles],
    }


# =============================================================== AI mentor
class MentorMessage(BaseModel):
    message: str = Field(min_length=1, max_length=1000)


@app.get("/api/mentor/status")
def mentor_status(user=Depends(current_user)):
    return mentor.mentor_status()


@app.get("/api/mentor/history")
def mentor_history(user=Depends(current_user)):
    with connect() as connection:
        rows = connection.execute(
            "SELECT role, content, mode, created_at FROM mentor_messages WHERE user_id = ? ORDER BY id DESC LIMIT 40",
            (user["id"],)).fetchall()
    return {"messages": [dict(r) for r in reversed(rows)]}


@app.delete("/api/mentor/history")
def clear_mentor_history(user=Depends(current_user)):
    with connect() as connection:
        connection.execute("DELETE FROM mentor_messages WHERE user_id = ?", (user["id"],))
        connection.commit()
    return {"success": True}


@app.post("/api/mentor/chat")
def mentor_chat(request: MentorMessage, user=Depends(current_user)):
    with connect() as connection:
        stats = get_stats(connection, user["id"])
        courses = course_progress(connection, user["id"])
        history = [dict(r) for r in reversed(connection.execute(
            "SELECT role, content FROM mentor_messages WHERE user_id = ? ORDER BY id DESC LIMIT 10", (user["id"],)).fetchall())]
        reply, actions, mode = mentor.respond(connection, user["id"], request.message.strip(), history, stats, courses)
        connection.execute("INSERT INTO mentor_messages (user_id, role, content, mode, created_at) VALUES (?, 'user', ?, ?, ?)",
                           (user["id"], request.message.strip(), mode, now_iso()))
        connection.execute("INSERT INTO mentor_messages (user_id, role, content, mode, created_at) VALUES (?, 'assistant', ?, ?, ?)",
                           (user["id"], reply, mode, now_iso()))
        connection.commit()
    return {"reply": reply, "actions": actions, "mode": mode}
