"""Shared learning logic: XP, levels, streaks, statistics and badges."""
from datetime import date, datetime, timedelta, timezone

XP_PER_LEVEL = 250
PASS_PERCENT = 70          # final assessment / boss battle pass mark
LESSON_QUIZ_PASS = 2       # correct answers needed (out of 3) to complete a lesson
LESSON_PERFECT_BONUS = 10
FINAL_ASSESSMENT_XP = 100
FINAL_ASSESSMENT_QUESTIONS = 10

LEVEL_TITLES = [
    "Curious Newcomer", "Code Cadet", "Bug Hunter", "Script Knight", "Logic Ranger",
    "Syntax Sage", "Stack Master", "Algorithm Ace", "Tech Champion", "NEXVORA Legend",
]


def now_iso():
    return datetime.now(timezone.utc).isoformat()


def level_for(xp):
    return xp // XP_PER_LEVEL + 1


def level_title(level):
    return LEVEL_TITLES[min(level - 1, len(LEVEL_TITLES) - 1)]


def award_xp(connection, user_id, source, ref, xp):
    """Award XP once per (source, ref). Returns the XP actually awarded."""
    cursor = connection.execute(
        "INSERT OR IGNORE INTO xp_events (user_id, source, ref, xp, created_at) VALUES (?, ?, ?, ?, ?)",
        (user_id, source, str(ref), xp, now_iso()),
    )
    return xp if cursor.rowcount else 0


def local_date(timestamp):
    try:
        parsed = datetime.fromisoformat(timestamp.replace("Z", "+00:00"))
        if parsed.tzinfo is not None:
            parsed = parsed.astimezone()
        return parsed.date().isoformat()
    except (ValueError, AttributeError):
        return (timestamp or "")[:10]


def activity_dates(connection, user_id):
    dates = set()
    for table in ("xp_events", "quiz_attempts", "battles", "lesson_completions"):
        for row in connection.execute(f"SELECT {'completed_at' if table == 'lesson_completions' else 'created_at'} AS t FROM {table} WHERE user_id = ?", (user_id,)):
            dates.add(local_date(row["t"]))
    return sorted(d for d in dates if d)


def calculate_streak(dates):
    completed = set(dates)
    day = date.today()
    if day.isoformat() not in completed:
        day -= timedelta(days=1)
    streak = 0
    while day.isoformat() in completed:
        streak += 1
        day -= timedelta(days=1)
    return streak


def longest_streak(dates):
    best = run = 0
    previous = None
    for text in sorted(set(dates)):
        current = date.fromisoformat(text)
        run = run + 1 if previous and (current - previous).days == 1 else 1
        best = max(best, run)
        previous = current
    return best


def course_progress(connection, user_id):
    """Per-course progress rows, in catalogue order."""
    rows = connection.execute("""
        SELECT c.id, c.position, c.name, c.description, c.icon, c.color, c.level,
               (SELECT COUNT(*) FROM lessons l WHERE l.course_id = c.id) AS lesson_count,
               (SELECT COUNT(*) FROM lesson_completions lc JOIN lessons l ON l.id = lc.lesson_id
                 WHERE l.course_id = c.id AND lc.user_id = ?) AS completed_lessons,
               (SELECT passed_at FROM final_assessments f WHERE f.course_id = c.id AND f.user_id = ?) AS final_passed_at,
               (SELECT best_score FROM final_assessments f WHERE f.course_id = c.id AND f.user_id = ?) AS final_best,
               (SELECT certificate_id FROM certificates ce WHERE ce.course_id = c.id AND ce.user_id = ?) AS certificate_id
        FROM courses c ORDER BY c.position
    """, (user_id, user_id, user_id, user_id)).fetchall()
    result = []
    for row in rows:
        item = dict(row)
        count = item["lesson_count"] or 1
        item["progress"] = round(item["completed_lessons"] / count * 100)
        item["all_lessons_done"] = item["completed_lessons"] >= item["lesson_count"]
        item["completed"] = item["final_passed_at"] is not None and item["all_lessons_done"]
        result.append(item)
    return result


def get_stats(connection, user_id):
    total_xp = connection.execute(
        "SELECT COALESCE(SUM(xp), 0) AS xp FROM xp_events WHERE user_id = ?", (user_id,)
    ).fetchone()["xp"]
    lessons_done = connection.execute(
        "SELECT COUNT(*) AS n FROM lesson_completions WHERE user_id = ?", (user_id,)
    ).fetchone()["n"]
    total_lessons = connection.execute("SELECT COUNT(*) AS n FROM lessons").fetchone()["n"]
    total_courses = connection.execute("SELECT COUNT(*) AS n FROM courses").fetchone()["n"]
    courses_done = connection.execute(
        "SELECT COUNT(*) AS n FROM certificates WHERE user_id = ?", (user_id,)
    ).fetchone()["n"]
    courses_started = connection.execute("""
        SELECT COUNT(DISTINCT l.course_id) AS n FROM lesson_completions lc
        JOIN lessons l ON l.id = lc.lesson_id WHERE lc.user_id = ?""", (user_id,)).fetchone()["n"]
    perfect_quizzes = connection.execute(
        "SELECT COUNT(*) AS n FROM quiz_attempts WHERE user_id = ? AND kind = 'lesson' AND correct = total",
        (user_id,)).fetchone()["n"]
    battle = connection.execute("""
        SELECT COUNT(*) AS n, COALESCE(SUM(correct), 0) AS correct, COALESCE(SUM(total), 0) AS total,
               COALESCE(SUM(CASE WHEN correct = total THEN 1 ELSE 0 END), 0) AS perfect,
               COALESCE(MAX(score), 0) AS best FROM battles WHERE user_id = ?""", (user_id,)).fetchone()
    quiz = connection.execute("""
        SELECT COUNT(*) AS n, COALESCE(SUM(correct), 0) AS correct, COALESCE(SUM(total), 0) AS total
        FROM quiz_attempts WHERE user_id = ? AND kind IN ('lesson', 'final')""", (user_id,)).fetchone()
    dates = activity_dates(connection, user_id)
    level = level_for(total_xp)
    return {
        "total_xp": total_xp,
        "level": level,
        "level_title": level_title(level),
        "xp_into_level": total_xp % XP_PER_LEVEL,
        "xp_per_level": XP_PER_LEVEL,
        "lessons_completed": lessons_done,
        "total_lessons": total_lessons,
        "lesson_percentage": round(lessons_done / total_lessons * 100) if total_lessons else 0,
        "courses_completed": courses_done,
        "total_courses": total_courses,
        "courses_started": courses_started,
        "perfect_quizzes": perfect_quizzes,
        "quiz_attempts": quiz["n"],
        "quiz_correct": quiz["correct"],
        "quiz_total": quiz["total"],
        "quiz_accuracy": round(quiz["correct"] / quiz["total"] * 100) if quiz["total"] else 0,
        "battles_played": battle["n"],
        "battle_correct": battle["correct"],
        "battle_total": battle["total"],
        "perfect_battles": battle["perfect"],
        "best_battle_score": battle["best"],
        "streak": calculate_streak(dates),
        "longest_streak": longest_streak(dates),
        "active_days": len(dates),
        "activity_dates": dates,
    }


# ---------------------------------------------------------------- badges
# (id, name, description, icon, stat key, target)
MILESTONE_BADGES = [
    ("first-lesson", "First Step", "Complete your first lesson.", "footprints", "lessons_completed", 1),
    ("lessons-5", "Warming Up", "Complete 5 lessons.", "flame", "lessons_completed", 5),
    ("lessons-10", "Dedicated Learner", "Complete 10 lessons.", "book-open", "lessons_completed", 10),
    ("lessons-25", "Knowledge Seeker", "Complete 25 lessons.", "library", "lessons_completed", 25),
    ("lessons-50", "Scholar", "Complete 50 lessons.", "graduation-cap", "lessons_completed", 50),
    ("explorer", "Explorer", "Start learning in 5 different courses.", "compass", "courses_started", 5),
    ("quiz-ace", "Quiz Ace", "Score 3/3 on a lesson quiz.", "target", "perfect_quizzes", 1),
    ("quiz-master", "Quiz Master", "Score 3/3 on 10 lesson quizzes.", "medal", "perfect_quizzes", 10),
    ("xp-500", "Rising Star", "Earn 500 XP.", "star", "total_xp", 500),
    ("xp-1000", "XP Hunter", "Earn 1,000 XP.", "zap", "total_xp", 1000),
    ("xp-2500", "XP Legend", "Earn 2,500 XP.", "crown", "total_xp", 2500),
    ("streak-3", "On a Roll", "Reach a 3-day learning streak.", "calendar-check", "longest_streak", 3),
    ("streak-7", "Unstoppable", "Reach a 7-day learning streak.", "rocket", "longest_streak", 7),
    ("boss-first", "Boss Challenger", "Finish your first Boss Battle.", "swords", "battles_played", 1),
    ("boss-5", "Boss Veteran", "Finish 5 Boss Battles.", "shield", "battles_played", 5),
    ("boss-perfect", "Flawless Victory", "Win a Boss Battle with 100%.", "trophy", "perfect_battles", 1),
    ("course-1", "Course Conqueror", "Complete your first course and earn a certificate.", "award", "courses_completed", 1),
    ("course-5", "Multi-Skilled", "Complete 5 courses.", "layers", "courses_completed", 5),
    ("course-all", "NEXVORA Master", "Complete all 16 courses.", "gem", "courses_completed", 16),
]


def badge_catalogue(connection):
    """Every badge definition including one badge per course."""
    catalogue = [
        {"id": b[0], "name": b[1], "description": b[2], "icon": b[3], "stat": b[4], "target": b[5], "category": "Milestone"}
        for b in MILESTONE_BADGES
    ]
    for row in connection.execute("SELECT id, name, icon, color FROM courses ORDER BY position"):
        catalogue.append({
            "id": f"course-{row['id']}", "name": f"{row['name']} Graduate",
            "description": f"Pass the {row['name']} final assessment and earn the certificate.",
            "icon": "badge-check", "stat": None, "target": 1, "category": "Course", "color": row["color"],
        })
    return catalogue


def check_badges(connection, user_id, stats=None):
    """Persist any newly earned badges and return them."""
    stats = stats or get_stats(connection, user_id)
    earned = {r["badge_id"] for r in connection.execute(
        "SELECT badge_id FROM user_badges WHERE user_id = ?", (user_id,))}
    certificates = {f"course-{r['course_id']}" for r in connection.execute(
        "SELECT course_id FROM certificates WHERE user_id = ?", (user_id,))}
    new = []
    for badge in badge_catalogue(connection):
        if badge["id"] in earned:
            continue
        unlocked = badge["id"] in certificates if badge["stat"] is None else stats[badge["stat"]] >= badge["target"]
        if unlocked:
            connection.execute(
                "INSERT OR IGNORE INTO user_badges (user_id, badge_id, earned_at) VALUES (?, ?, ?)",
                (user_id, badge["id"], now_iso()))
            new.append({"id": badge["id"], "name": badge["name"], "description": badge["description"], "icon": badge["icon"]})
    return new
