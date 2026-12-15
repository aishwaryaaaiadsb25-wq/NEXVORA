"""SQLite database layer for NEXVORA: schema, connection helper and content seeding."""
import json
import random
import sqlite3
from contextlib import contextmanager
from pathlib import Path

from content import COURSES

BASE_DIR = Path(__file__).resolve().parent
DATABASE_PATH = BASE_DIR / "nexvora.db"

LESSON_XP = [25, 25, 30, 35, 40]
LESSON_DIFFICULTY = ["Beginner", "Beginner", "Beginner", "Intermediate", "Intermediate"]

SCHEMA = """
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL UNIQUE COLLATE NOCASE,
    display_name TEXT NOT NULL,
    password_hash TEXT NOT NULL,
    salt TEXT NOT NULL,
    created_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS sessions (
    token TEXT PRIMARY KEY,
    user_id INTEGER NOT NULL,
    created_at TEXT NOT NULL,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);
CREATE TABLE IF NOT EXISTS courses (
    id TEXT PRIMARY KEY,
    position INTEGER NOT NULL,
    name TEXT NOT NULL,
    description TEXT NOT NULL,
    icon TEXT NOT NULL,
    color TEXT NOT NULL,
    level TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS lessons (
    id TEXT PRIMARY KEY,
    course_id TEXT NOT NULL,
    position INTEGER NOT NULL,
    title TEXT NOT NULL,
    summary TEXT NOT NULL,
    theory TEXT NOT NULL,
    code TEXT NOT NULL,
    code_language TEXT NOT NULL,
    real_world TEXT NOT NULL,
    exercise TEXT NOT NULL,
    key_points TEXT NOT NULL,
    youtube_query TEXT NOT NULL,
    xp INTEGER NOT NULL,
    difficulty TEXT NOT NULL,
    FOREIGN KEY (course_id) REFERENCES courses(id)
);
CREATE TABLE IF NOT EXISTS questions (
    id TEXT PRIMARY KEY,
    lesson_id TEXT NOT NULL,
    course_id TEXT NOT NULL,
    prompt TEXT NOT NULL,
    options TEXT NOT NULL,
    answer_index INTEGER NOT NULL,
    explanation TEXT NOT NULL,
    FOREIGN KEY (lesson_id) REFERENCES lessons(id)
);
CREATE TABLE IF NOT EXISTS lesson_completions (
    user_id INTEGER NOT NULL,
    lesson_id TEXT NOT NULL,
    completed_at TEXT NOT NULL,
    PRIMARY KEY (user_id, lesson_id),
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);
CREATE TABLE IF NOT EXISTS quiz_attempts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    kind TEXT NOT NULL,
    ref_id TEXT NOT NULL,
    correct INTEGER NOT NULL,
    total INTEGER NOT NULL,
    created_at TEXT NOT NULL,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);
CREATE TABLE IF NOT EXISTS battle_sessions (
    token TEXT PRIMARY KEY,
    user_id INTEGER NOT NULL,
    question_ids TEXT NOT NULL,
    started_at TEXT NOT NULL,
    time_limit INTEGER NOT NULL,
    used INTEGER NOT NULL DEFAULT 0,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);
CREATE TABLE IF NOT EXISTS battles (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    total INTEGER NOT NULL,
    correct INTEGER NOT NULL,
    wrong INTEGER NOT NULL,
    score INTEGER NOT NULL,
    time_taken INTEGER NOT NULL,
    xp_earned INTEGER NOT NULL,
    created_at TEXT NOT NULL,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);
CREATE TABLE IF NOT EXISTS xp_events (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    source TEXT NOT NULL,
    ref TEXT NOT NULL,
    xp INTEGER NOT NULL,
    created_at TEXT NOT NULL,
    UNIQUE (user_id, source, ref),
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);
CREATE TABLE IF NOT EXISTS final_assessments (
    user_id INTEGER NOT NULL,
    course_id TEXT NOT NULL,
    best_score INTEGER NOT NULL,
    attempts INTEGER NOT NULL DEFAULT 1,
    passed_at TEXT,
    PRIMARY KEY (user_id, course_id),
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);
CREATE TABLE IF NOT EXISTS user_badges (
    user_id INTEGER NOT NULL,
    badge_id TEXT NOT NULL,
    earned_at TEXT NOT NULL,
    PRIMARY KEY (user_id, badge_id),
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);
CREATE TABLE IF NOT EXISTS certificates (
    certificate_id TEXT PRIMARY KEY,
    user_id INTEGER NOT NULL,
    course_id TEXT NOT NULL,
    issued_at TEXT NOT NULL,
    UNIQUE (user_id, course_id),
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);
CREATE TABLE IF NOT EXISTS mentor_messages (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    role TEXT NOT NULL,
    content TEXT NOT NULL,
    mode TEXT NOT NULL DEFAULT 'local',
    created_at TEXT NOT NULL,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);
"""


@contextmanager
def get_connection():
    connection = sqlite3.connect(DATABASE_PATH, timeout=15)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    try:
        yield connection
    finally:
        connection.close()


def seed_content(connection):
    """Insert the 16 courses, 80 lessons and all quiz questions (idempotent)."""
    for position, course in enumerate(COURSES, start=1):
        connection.execute(
            "INSERT OR REPLACE INTO courses (id, position, name, description, icon, color, level) "
            "VALUES (?, ?, ?, ?, ?, ?, ?)",
            (course["id"], position, course["name"], course["description"],
             course["icon"], course["color"], course.get("level", "Beginner to Intermediate")),
        )
        for index, lesson in enumerate(course["lessons"]):
            lesson_id = f"{course['id']}-{index + 1}"
            connection.execute(
                "INSERT OR REPLACE INTO lessons (id, course_id, position, title, summary, theory, code, "
                "code_language, real_world, exercise, key_points, youtube_query, xp, difficulty) "
                "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (lesson_id, course["id"], index + 1, lesson["title"], lesson["summary"],
                 lesson["theory"].strip(), lesson["code"].strip("\n"), lesson.get("lang", "text"),
                 lesson["real_world"], lesson["exercise"], json.dumps(lesson["points"]),
                 lesson["yt"], LESSON_XP[index], LESSON_DIFFICULTY[index]),
            )
            connection.execute("DELETE FROM questions WHERE lesson_id = ?", (lesson_id,))
            for q_index, (prompt, correct, w1, w2, w3, explanation) in enumerate(lesson["quiz"], start=1):
                question_id = f"{lesson_id}-q{q_index}"
                options = [correct, w1, w2, w3]
                random.Random(question_id).shuffle(options)  # stable shuffle, same on every run
                connection.execute(
                    "INSERT INTO questions (id, lesson_id, course_id, prompt, options, answer_index, explanation) "
                    "VALUES (?, ?, ?, ?, ?, ?, ?)",
                    (question_id, lesson_id, course["id"], prompt, json.dumps(options),
                     options.index(correct), explanation),
                )


def initialize_database():
    with get_connection() as connection:
        connection.executescript(SCHEMA)
        seed_content(connection)
        connection.commit()
