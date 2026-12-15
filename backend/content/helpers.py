"""Tiny helpers so course content stays compact and readable."""


def Q(prompt, correct, wrong1, wrong2, wrong3, explanation):
    """A multiple-choice question. The correct answer is written first; the database shuffles options."""
    return (prompt, correct, wrong1, wrong2, wrong3, explanation)


def L(title, summary, theory, code, real_world, exercise, points, yt, quiz, lang="text"):
    assert len(quiz) == 3, f"Lesson '{title}' needs exactly 3 quiz questions"
    return {"title": title, "summary": summary, "theory": theory, "code": code, "real_world": real_world,
            "exercise": exercise, "points": points, "yt": yt, "quiz": quiz, "lang": lang}


def C(course_id, name, icon, color, description, lessons):
    assert len(lessons) == 5, f"Course '{name}' needs exactly 5 lessons"
    return {"id": course_id, "name": name, "icon": icon, "color": color,
            "description": description, "lessons": lessons}
