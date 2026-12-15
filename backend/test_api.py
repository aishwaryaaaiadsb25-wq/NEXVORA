"""End-to-end API tests. Run with:  python -m unittest test_api.py -v"""
import os
import tempfile
import unittest
from pathlib import Path
from unittest import mock

os.environ.pop("ANTHROPIC_API_KEY", None)

from fastapi.testclient import TestClient  # noqa: E402

import db  # noqa: E402
import main  # noqa: E402


class NexvoraApiTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory()
        cls.original_path = db.DATABASE_PATH
        db.DATABASE_PATH = Path(cls.temp.name) / "test.db"
        cls.context = TestClient(main.app)
        cls.client = cls.context.__enter__()

    @classmethod
    def tearDownClass(cls):
        cls.context.__exit__(None, None, None)
        db.DATABASE_PATH = cls.original_path
        cls.temp.cleanup()

    # ------------------------------------------------------------ helpers
    def register(self, username):
        response = self.client.post("/api/auth/register", json={
            "username": username, "password": "secret123", "display_name": username.title()})
        self.assertEqual(response.status_code, 200, response.text)
        return {"Authorization": f"Bearer {response.json()['token']}"}

    def correct_answers(self, question_ids):
        with db.get_connection() as connection:
            return {qid: connection.execute("SELECT answer_index FROM questions WHERE id = ?", (qid,)).fetchone()[0]
                    for qid in question_ids}

    def pass_lesson(self, headers, lesson_id, perfect=True):
        lesson = self.client.get(f"/api/lessons/{lesson_id}", headers=headers).json()
        answers = self.correct_answers([q["id"] for q in lesson["questions"]])
        if not perfect:
            first = lesson["questions"][0]["id"]
            answers[first] = (answers[first] + 1) % 4
        return self.client.post(f"/api/lessons/{lesson_id}/quiz", json={"answers": answers}, headers=headers).json()

    # ------------------------------------------------------------ tests
    def test_catalogue_size(self):
        health = self.client.get("/api/health").json()
        self.assertEqual((health["courses"], health["lessons"], health["questions"]), (16, 80, 240))

    def test_auth_required_and_login(self):
        self.assertEqual(self.client.get("/api/courses").status_code, 401)
        self.register("alice")
        self.assertEqual(self.client.post("/api/auth/register", json={"username": "ALICE", "password": "secret123"}).status_code, 409)
        bad = self.client.post("/api/auth/login", json={"username": "alice", "password": "wrongpass"})
        self.assertEqual(bad.status_code, 401)
        good = self.client.post("/api/auth/login", json={"username": "alice", "password": "secret123"})
        self.assertEqual(good.status_code, 200)
        headers = {"Authorization": f"Bearer {good.json()['token']}"}
        self.assertEqual(self.client.get("/api/auth/me", headers=headers).json()["username"], "alice")
        self.client.post("/api/auth/logout", headers=headers)
        self.assertEqual(self.client.get("/api/auth/me", headers=headers).status_code, 401)

    def test_lesson_content_is_complete_and_hides_answers(self):
        headers = self.register("bob")
        courses = self.client.get("/api/courses", headers=headers).json()
        self.assertEqual(len(courses), 16)
        lesson = self.client.get("/api/lessons/python-1", headers=headers).json()
        self.assertEqual(len(lesson["questions"]), 3)
        self.assertNotIn("answer_index", lesson["questions"][0])
        for field in ("theory", "code", "real_world", "exercise", "youtube_query", "key_points"):
            self.assertTrue(lesson[field])

    def test_lesson_quiz_xp_once_and_failed_quiz(self):
        headers = self.register("carol")
        fail = self.client.post("/api/lessons/python-1/quiz", json={"answers": {}}, headers=headers).json()
        self.assertFalse(fail["passed"])
        self.assertEqual(fail["awarded_xp"], 0)
        first = self.pass_lesson(headers, "python-1")
        self.assertTrue(first["passed"])
        self.assertEqual(first["awarded_xp"], 25 + 10)  # lesson XP + perfect bonus
        self.assertIn("first-lesson", [b["id"] for b in first["new_badges"]])
        again = self.pass_lesson(headers, "python-1")
        self.assertEqual(again["awarded_xp"], 0)
        stats = self.client.get("/api/dashboard", headers=headers).json()["stats"]
        self.assertEqual(stats["total_xp"], 35)
        self.assertEqual(stats["lessons_completed"], 1)

    def test_users_are_isolated(self):
        a, b = self.register("dave"), self.register("erin")
        self.pass_lesson(a, "java-1")
        self.assertEqual(self.client.get("/api/dashboard", headers=b).json()["stats"]["total_xp"], 0)

    def test_final_assessment_and_certificate_flow(self):
        headers = self.register("frank")
        self.assertEqual(self.client.get("/api/courses/python/final", headers=headers).status_code, 403)
        self.assertEqual(self.client.get("/api/courses/python/certificate", headers=headers).status_code, 403)
        for n in range(1, 6):
            self.pass_lesson(headers, f"python-{n}")
        final = self.client.get("/api/courses/python/final", headers=headers).json()
        self.assertEqual(len(final["questions"]), 10)
        # failing attempt (no answers)
        failed = self.client.post("/api/courses/python/final", json={"answers": {q["id"]: None for q in final["questions"]}}, headers=headers).json()
        self.assertFalse(failed["passed"])
        self.assertEqual(self.client.get("/api/courses/python/certificate", headers=headers).status_code, 403)
        # passing attempt
        answers = self.correct_answers([q["id"] for q in final["questions"]])
        passed = self.client.post("/api/courses/python/final", json={"answers": answers}, headers=headers).json()
        self.assertTrue(passed["passed"])
        self.assertEqual(passed["score"], 100)
        self.assertEqual(passed["awarded_xp"], 100)
        self.assertTrue(passed["certificate_id"].startswith("NXV-PYT-"))
        self.assertIn("course-python", [b["id"] for b in passed["new_badges"]])
        certificate = self.client.get("/api/courses/python/certificate", headers=headers).json()
        self.assertEqual(certificate["student_name"], "Frank")
        self.assertEqual(certificate["course_name"], "Python Programming")
        # XP only awarded once, certificate stable
        again = self.client.post("/api/courses/python/final", json={"answers": answers}, headers=headers).json()
        self.assertEqual(again["awarded_xp"], 0)
        self.assertEqual(again["certificate_id"], certificate["certificate_id"])
        course = self.client.get("/api/courses/python", headers=headers).json()
        self.assertTrue(course["completed"])
        # question ids from another course are rejected
        bad = self.client.post("/api/courses/python/final", json={"answers": {"java-1-q1": 0}}, headers=headers)
        self.assertEqual(bad.status_code, 422)

    def test_boss_battle_flow(self):
        headers = self.register("grace")
        self.assertEqual(self.client.get("/api/boss-battle/start?count=7", headers=headers).status_code, 422)
        battle = self.client.get("/api/boss-battle/start?count=5", headers=headers).json()
        self.assertEqual(len(battle["questions"]), 5)
        self.assertEqual(battle["time_limit"], 150)
        answers = self.correct_answers([q["id"] for q in battle["questions"]])
        result = self.client.post("/api/boss-battle/submit", json={"token": battle["token"], "answers": answers}, headers=headers).json()
        self.assertEqual((result["correct"], result["wrong"], result["score"]), (5, 0, 100))
        self.assertTrue(result["victory"])
        self.assertEqual(result["awarded_xp"], 5 * 10 + 25)
        self.assertIn("boss-perfect", [b["id"] for b in result["new_badges"]])
        replay = self.client.post("/api/boss-battle/submit", json={"token": battle["token"], "answers": answers}, headers=headers)
        self.assertEqual(replay.status_code, 409)
        other = self.register("heidi")
        steal = self.client.post("/api/boss-battle/submit", json={"token": battle["token"], "answers": answers}, headers=other)
        self.assertEqual(steal.status_code, 404)
        history = self.client.get("/api/boss-battle/history", headers=headers).json()
        self.assertEqual(history["played"], 1)
        # a lost battle records but gives reduced XP
        second = self.client.get("/api/boss-battle/start?count=10", headers=headers).json()
        lost = self.client.post("/api/boss-battle/submit", json={"token": second["token"], "answers": {}}, headers=headers).json()
        self.assertEqual((lost["correct"], lost["wrong"], lost["victory"], lost["awarded_xp"]), (0, 10, False, 0))

    def test_expired_battle_rejected(self):
        headers = self.register("ivan")
        battle = self.client.get("/api/boss-battle/start?count=5", headers=headers).json()
        with db.get_connection() as connection:
            connection.execute("UPDATE battle_sessions SET started_at = '2020-01-01T00:00:00+00:00' WHERE token = ?", (battle["token"],))
            connection.commit()
        response = self.client.post("/api/boss-battle/submit", json={"token": battle["token"], "answers": {}}, headers=headers)
        self.assertEqual(response.status_code, 410)

    def test_achievements_and_progress(self):
        headers = self.register("judy")
        self.pass_lesson(headers, "c-1")
        data = self.client.get("/api/achievements", headers=headers).json()
        self.assertEqual(data["total"], 19 + 16)
        earned = {b["id"] for b in data["badges"] if b["earned"]}
        self.assertTrue({"first-lesson", "quiz-ace"} <= earned)
        progress = self.client.get("/api/progress", headers=headers).json()
        self.assertEqual(progress["stats"]["lessons_completed"], 1)
        self.assertEqual(len(progress["xp_by_day"]), 14)
        self.assertEqual(progress["stats"]["streak"], 1)
        self.assertEqual(len(progress["courses"]), 16)

    def test_mentor_local_mode(self):
        headers = self.register("ken")
        status = self.client.get("/api/mentor/status", headers=headers).json()
        self.assertFalse(status["live_ai"])
        for message, expect in [("make me a study plan for 1 hour", "Day 1"),
                                ("explain recursion", "recursion"),
                                ("recommend a course", "recommend"),
                                ("what should I study next?", "lesson"),
                                ("how is my progress", "Level")]:
            reply = self.client.post("/api/mentor/chat", json={"message": message}, headers=headers).json()
            self.assertEqual(reply["mode"], "local-guide")
            self.assertIn(expect.lower(), reply["reply"].lower(), message)
        history = self.client.get("/api/mentor/history", headers=headers).json()["messages"]
        self.assertEqual(len(history), 10)
        self.client.delete("/api/mentor/history", headers=headers)
        self.assertEqual(self.client.get("/api/mentor/history", headers=headers).json()["messages"], [])

    def test_mentor_live_mode_uses_api_and_falls_back(self):
        headers = self.register("lena")
        with mock.patch.dict(os.environ, {"ANTHROPIC_API_KEY": "test-key"}):
            fake = mock.Mock()
            fake.raise_for_status = lambda: None
            fake.json.return_value = {"content": [{"type": "text", "text": "Live answer"}]}
            with mock.patch("mentor.httpx.post", return_value=fake) as post:
                reply = self.client.post("/api/mentor/chat", json={"message": "explain loops"}, headers=headers).json()
                self.assertEqual((reply["mode"], reply["reply"]), ("live-ai", "Live answer"))
                self.assertEqual(post.call_args.kwargs["headers"]["x-api-key"], "test-key")
            with mock.patch("mentor.httpx.post", side_effect=RuntimeError("boom")):
                reply = self.client.post("/api/mentor/chat", json={"message": "explain loops"}, headers=headers).json()
                self.assertEqual(reply["mode"], "local-guide")
                self.assertIn("unavailable", reply["reply"])


if __name__ == "__main__":
    unittest.main()
