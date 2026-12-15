# NEXVORA - Learn. Explore. Build. Level Up.

An AI-powered, gamified learning platform: **16 courses, 80 lessons, 240 quiz questions**, Boss Battles,
XP, badges, progress tracking and downloadable completion certificates.

**Stack:** React + Vite (frontend) | Python + FastAPI (backend) | SQLite (database)

## Run it (two terminals)

| | Windows | macOS / Linux |
|---|---|---|
| Terminal 1 - backend | double-click `START_BACKEND.bat` | `./start_backend.sh` |
| Terminal 2 - frontend | double-click `START_FRONTEND.bat` | `./start_frontend.sh` |

Then open **http://localhost:5173** (or http://127.0.0.1:5173), choose **Create account** and start learning.

Requirements: Python 3.10+ and Node.js 20+ (LTS). The scripts install everything on first run.

Manual commands:

```bash
# backend
cd backend && python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python -m uvicorn main:app --reload --host 127.0.0.1 --port 8000

# frontend (new terminal, project root)
npm install
npm run dev -- --host 127.0.0.1
```

The database (`backend/nexvora.db`) is created and filled with all course content automatically on first start.
API docs: http://127.0.0.1:8000/docs

## Features

| Section | What it does |
|---|---|
| **Home** | Level and XP bar, continue-learning card, recommended courses, streak, latest badges |
| **Courses** | 16 courses x 5 lessons. Each lesson: theory, step-by-step code, real-world use, key points, practice exercise, YouTube links (language and style picker) and a 3-question quiz |
| **AI Mentor** | Study plans, course recommendations, topic explanations, "what next?". See the AI note below |
| **Boss Battle** | 5 or 10 random questions from all courses, 30 s each, server-side scoring, XP, saved history |
| **Achievements** | 35 badges: 19 milestones + one badge per course |
| **My Progress** | Lessons, courses, XP chart, streak calendar, quiz scores, battles, certificates |

Navigation contains only: Home, Courses, AI Mentor, Boss Battle, Achievements, My Progress.
Missions, Skill Tree, Analytics and Machines were removed.

### Course completion workflow
Select a course -> study lessons -> pass each lesson quiz (2 of 3 correct) -> all 5 lessons done unlocks the
**final assessment** (10 questions, 70% to pass) -> course badge -> **certificate** (print / save as PDF, or download PNG).

### XP rules
Lesson 25-40 XP (+10 bonus for a perfect quiz), final assessment +100, Boss Battle 10 per correct answer (+25 for a perfect run).
Each lesson, bonus and assessment reward is given once. Level = every 250 XP.

### Persistence
Accounts use salted PBKDF2 password hashes and session tokens. All progress lives in SQLite, so it survives logout, refresh and restarts.
The current page is kept in the URL, so refreshing keeps your place.

## AI Mentor: honest status
* **Default - Local study guide.** Works offline with no key. It searches NEXVORA's own lessons and your progress. The page says clearly that it is not a live AI model.
* **Live AI (optional).** Copy `backend/.env.example` to `backend/.env`, add `ANTHROPIC_API_KEY=...`, restart the backend.
  The mentor then calls the Claude API with your progress as context, and the page shows "Live AI connected".
  If the call fails it falls back to the local guide and says so. Keep the key on the server only.
  (Live mode was verified with a mocked API call in the tests, not against the real service.)

## Tests

```bash
cd backend && python -m unittest test_api.py -v     # 11 API tests
npm run lint && npm run build                        # frontend checks
```

## Project layout
```
backend/  main.py (API) - db.py (schema + seeding) - logic.py (XP, streaks, badges) - mentor.py
          content/ (16 courses, 80 lessons, 240 questions) - test_api.py
src/      App.jsx (shell + routing) - api.js - components/ (one file per screen) - styles.css
```
To edit lessons, change `backend/content/*.py`, delete `backend/nexvora.db` (or just restart; content is re-synced) and restart the backend.
