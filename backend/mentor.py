"""AI Mentor.

Two honest modes:
  * "live-ai"     - a real Claude API call, used only when ANTHROPIC_API_KEY is configured.
  * "local-guide" - a built-in rule-based study guide that searches NEXVORA's own lessons.
The API always reports which mode produced a reply so the UI never misrepresents it.
"""
import json
import os
import re

import httpx

ANTHROPIC_URL = "https://api.anthropic.com/v1/messages"
STOP_WORDS = {
    "the", "a", "an", "is", "are", "what", "how", "why", "do", "does", "i", "me", "my", "to", "of", "in",
    "on", "and", "or", "for", "with", "explain", "tell", "about", "can", "you", "please", "learn", "want",
    "teach", "understand", "mean", "means", "give", "show", "it", "this", "that", "should", "next",
}


def api_key():
    return os.environ.get("ANTHROPIC_API_KEY", "").strip()


def mentor_status():
    live = bool(api_key())
    return {
        "live_ai": live,
        "mode": "live-ai" if live else "local-guide",
        "model": os.environ.get("ANTHROPIC_MODEL", "claude-sonnet-5-5") if live else None,
        "note": ("Connected to a live AI model." if live else
                 "Local study guide mode. It answers from NEXVORA's own lessons and your progress. "
                 "Add ANTHROPIC_API_KEY to backend/.env to enable live AI."),
    }


# ------------------------------------------------------------------ context
def learner_context(connection, user_id, stats, courses):
    lines = [f"Learner level {stats['level']} ({stats['level_title']}), {stats['total_xp']} XP, "
             f"{stats['streak']}-day streak, {stats['lessons_completed']}/{stats['total_lessons']} lessons done."]
    for course in courses:
        lines.append(f"- {course['name']}: {course['completed_lessons']}/{course['lesson_count']} lessons"
                     + (", COMPLETED" if course["completed"] else ""))
    return "\n".join(lines)


def next_lesson(connection, user_id, preferred_course=None):
    """First unfinished lesson, preferring the course the learner is partway through."""
    rows = connection.execute("""
        SELECT l.id, l.title, l.course_id, c.name AS course_name, l.position,
               (SELECT COUNT(*) FROM lesson_completions lc JOIN lessons l2 ON l2.id = lc.lesson_id
                 WHERE l2.course_id = l.course_id AND lc.user_id = ?) AS done
        FROM lessons l JOIN courses c ON c.id = l.course_id
        WHERE l.id NOT IN (SELECT lesson_id FROM lesson_completions WHERE user_id = ?)
        ORDER BY c.position, l.position""", (user_id, user_id)).fetchall()
    if not rows:
        return None
    if preferred_course:
        for row in rows:
            if row["course_id"] == preferred_course:
                return dict(row)
    started = [r for r in rows if r["done"] > 0]
    return dict(started[0] if started else rows[0])


def search_lessons(connection, text, limit=3):
    words = [w for w in re.findall(r"[a-zA-Z+#]+", text.lower()) if w not in STOP_WORDS and len(w) > 1]
    if not words:
        return []
    scored = []
    for row in connection.execute("""SELECT l.id, l.title, l.summary, l.theory, l.key_points, l.course_id, c.name AS course_name
                                     FROM lessons l JOIN courses c ON c.id = l.course_id"""):
        title = f"{row['title']} {row['course_name']}".lower()
        body = f"{row['summary']} {row['key_points']}".lower()
        theory = row["theory"].lower()
        score = 0
        for w in words:
            score += 6 * (w in title) + 3 * (w in body) + 1 * (w in theory)
        if score:
            scored.append((score, dict(row)))
    scored.sort(key=lambda item: -item[0])
    return [item[1] for item in scored[:limit]]


def lesson_link(lesson_id):
    return f"#/courses/{lesson_id.rsplit('-', 1)[0]}/{lesson_id}"


# ------------------------------------------------------------------ local guide
def local_reply(connection, user_id, message, stats, courses):
    text = message.lower().strip()
    actions = []

    def open_lesson(item, label=None):
        actions.append({"label": label or f"Open: {item['title']}", "link": lesson_link(item["id"])})

    if re.search(r"\b(hi|hello|hey|vanakkam|namaste)\b", text) and len(text.split()) <= 4:
        return ("Hello! I'm your NEXVORA study guide. I can build a study plan, recommend a course, "
                "explain a topic from our lessons, or tell you what to study next. What would you like?"), actions

    if re.search(r"progress|how am i|how.*doing|my stats", text):
        unfinished = [c for c in courses if not c["completed"] and c["completed_lessons"] > 0]
        reply = (f"You're Level {stats['level']} ({stats['level_title']}) with {stats['total_xp']} XP and a "
                 f"{stats['streak']}-day streak. You've completed {stats['lessons_completed']} of "
                 f"{stats['total_lessons']} lessons and {stats['courses_completed']} course(s).")
        if unfinished:
            reply += " In progress: " + ", ".join(f"{c['name']} ({c['progress']}%)" for c in unfinished[:4]) + "."
        nxt = next_lesson(connection, user_id)
        if nxt:
            reply += f" Next up: {nxt['title']} in {nxt['course_name']}."
            open_lesson(nxt, "Continue learning")
        return reply, actions

    if re.search(r"study plan|plan|schedule|timetable|roadmap", text):
        minutes_match = re.search(r"(\d+)\s*(min|minute|hour|hr|h)\b", text)
        minutes = 30
        if minutes_match:
            minutes = int(minutes_match.group(1)) * (60 if minutes_match.group(2) in ("hour", "hr", "h") else 1)
            minutes = max(10, min(minutes, 480))
        lessons_per_day = max(1, minutes // 25)
        queue = []
        preferred = None
        for course in courses:
            if course["name"].lower() in text or course["id"] in text:
                preferred = course["id"]
        pending = connection.execute("""
            SELECT l.id, l.title, c.name AS course_name FROM lessons l JOIN courses c ON c.id = l.course_id
            WHERE l.id NOT IN (SELECT lesson_id FROM lesson_completions WHERE user_id = ?)
            ORDER BY c.position, l.position""", (user_id,)).fetchall()
        if preferred:
            pending = [r for r in pending if r["id"].startswith(preferred + "-")] or pending
        else:
            nxt = next_lesson(connection, user_id)
            if nxt:
                pending = [r for r in pending if r["id"].startswith(nxt["course_id"] + "-")] or pending
        queue = [dict(r) for r in pending[:lessons_per_day * 5]]
        if not queue:
            return "You've completed every lesson. Try Boss Battles to keep your skills sharp!", actions
        lines = [f"Here's a 5-day plan for about {minutes} minutes a day "
                 f"({lessons_per_day} lesson(s) per day, each about 25 minutes including the quiz):"]
        for day in range(5):
            chunk = queue[day * lessons_per_day:(day + 1) * lessons_per_day]
            if chunk:
                lines.append(f"Day {day + 1}: " + "; ".join(f"{c['title']} ({c['course_name']})" for c in chunk))
        lines.append("Finish with a Boss Battle on day 5 to lock in what you learned.")
        open_lesson(queue[0], "Start Day 1")
        return "\n".join(lines), actions

    if re.search(r"recommend|suggest|which course|what course|best course|where (do|should) i start|beginner", text):
        interest_words = [w for w in re.findall(r"[a-z+#]+", text) if w not in STOP_WORDS and len(w) > 2]
        picks = []
        for course in courses:
            haystack = f"{course['name']} {course['description']}".lower()
            if any(w in haystack for w in interest_words) and not course["completed"]:
                picks.append(course)
        if not picks:
            order = ["python", "html-css", "javascript", "sql-dbms", "data-structures", "machine-learning"]
            picks = [c for oid in order for c in courses if c["id"] == oid and not c["completed"]]
        picks = picks[:3]
        if not picks:
            return "You've finished the courses I'd suggest. Take a Boss Battle to stay sharp.", actions
        reply = "Based on your question and progress, I recommend:\n" + "\n".join(
            f"- {c['name']}: {c['description']}" for c in picks)
        for c in picks:
            actions.append({"label": f"Open {c['name']}", "link": f"#/courses/{c['id']}"})
        return reply, actions

    if re.search(r"what.*(study|learn|do).*next|study next|what next|next lesson|continue", text):
        nxt = next_lesson(connection, user_id)
        if not nxt:
            return "You've completed every lesson. Great work! Try a Boss Battle or revisit a course.", actions
        open_lesson(nxt, "Open next lesson")
        return (f"I suggest '{nxt['title']}' (lesson {nxt['position']} of {nxt['course_name']}). "
                "Read the theory, run the example, then pass the quiz to earn XP."), actions

    if re.search(r"boss|battle", text):
        actions.append({"label": "Go to Boss Battle", "link": "#/boss-battle"})
        return ("Boss Battles are timed quizzes drawn from every course (5 or 10 questions, 30 seconds each). "
                "Review your completed lessons first, answer the quick ones first, and aim for 70%+ to "
                "earn bonus XP. A perfect score unlocks the Flawless Victory badge."), actions

    if re.search(r"certificate|badge|achievement", text):
        return ("Pass every lesson quiz in a course, then pass its final assessment (70%+) to unlock the "
                "course badge and certificate. Open the course page to see your requirements."), actions

    matches = search_lessons(connection, message)
    if matches:
        top = matches[0]
        points = json.loads(top["key_points"])
        reply = (f"From the lesson '{top['title']}' ({top['course_name']}): {top['summary']}\n"
                 "Key points:\n" + "\n".join(f"- {p}" for p in points[:4]))
        open_lesson(top)
        for extra in matches[1:3]:
            open_lesson(extra, f"Related: {extra['title']}")
        return reply, actions

    return ("I couldn't match that to a lesson. Try asking about a topic (for example 'explain recursion'), "
            "or say 'make me a study plan', 'recommend a course' or 'what should I study next?'."), actions


# ------------------------------------------------------------------ live AI
def live_reply(message, history, context):
    system = (
        "You are the AI Mentor inside NEXVORA, a gamified technical learning platform for students. "
        "Be encouraging, clear and concise. Give accurate explanations with short examples. "
        "NEXVORA courses: Python, Java, C, C++, Data Structures & Algorithms, HTML & CSS, JavaScript, React, "
        "SQL & DBMS, Artificial Intelligence, Machine Learning, Data Science, Cybersecurity, Cloud Computing, "
        "Generative AI and Computer Networks. Recommend lessons and courses from this list. "
        "Do not invent features. Learner context:\n" + context
    )
    messages = [{"role": m["role"], "content": m["content"]} for m in history[-10:]]
    messages.append({"role": "user", "content": message})
    response = httpx.post(
        ANTHROPIC_URL,
        headers={"x-api-key": api_key(), "anthropic-version": "2023-06-01", "content-type": "application/json"},
        json={"model": os.environ.get("ANTHROPIC_MODEL", "claude-sonnet-5-5"), "max_tokens": 800,
              "system": system, "messages": messages},
        timeout=45,
    )
    response.raise_for_status()
    blocks = response.json().get("content", [])
    text = "".join(b.get("text", "") for b in blocks if b.get("type") == "text").strip()
    if not text:
        raise ValueError("Empty AI response")
    return text


def respond(connection, user_id, message, history, stats, courses):
    """Return (reply, actions, mode)."""
    if api_key():
        try:
            context = learner_context(connection, user_id, stats, courses)
            reply = live_reply(message, history, context)
            actions = []
            nxt = next_lesson(connection, user_id)
            if nxt:
                actions.append({"label": "Continue learning", "link": lesson_link(nxt["id"])})
            return reply, actions, "live-ai"
        except Exception as exc:  # network/auth/model errors fall back honestly
            reply, actions = local_reply(connection, user_id, message, stats, courses)
            return (f"(Live AI is unavailable right now: {type(exc).__name__}. Showing the local study guide instead.)\n"
                    + reply), actions, "local-guide"
    reply, actions = local_reply(connection, user_id, message, stats, courses)
    return reply, actions, "local-guide"
