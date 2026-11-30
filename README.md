# CalcAI-Assess — Authentication module (v0.1)

Login system for the **CalcAI-Assess** FYP platform (ELEC4900, Project MWH02): separate
**student** and **teacher** roles, role-protected dashboards, and a hand-off plan for the
MFA and Profile pages.

## What is built

| Area | Status |
|---|---|
| Login page with Student / Teacher tabs | Done |
| Email + password auth (bcrypt hashes, signed JWT, 60 min expiry) | Done |
| Role enforcement (backend returns 403 on the wrong role; frontend redirects) | Done |
| Session restore on page reload, sign out | Done |
| Student dashboard: clickable list of Stewart chapters 1–11 with their sections, plus the student's own mastery per chapter | Done |
| Teacher dashboard: 4 mock students, overall mastery, click a student for per-chapter progress | Done |
| Seeded demo data (accounts + progress) | Done |
| Backend tests (login, role separation, 401/403) | Done |
| MFA | **Stub only** (teammate) |
| Profile: personal info, password change | Done |
| Progress tracking (charts) | **Stub only** |
| Practice/tutor/quiz buttons on chapters | Placeholder (later modules) |

### Stack and why

Matches the proposal's component list (React/JavaScript, Python, PostgreSQL) so the later
modules (RAG, Socratic tutor, adaptive quiz with LangChain/LangGraph) can plug into the same backend.

- **Frontend:** React 18 + Vite + React Router
- **Backend:** FastAPI (Python), SQLAlchemy 2, PyJWT, bcrypt
- **Database:** SQLite for local dev; switch to PostgreSQL by changing one env var (`DATABASE_URL`)

## Demo accounts (seeded automatically, demo only)

| Role | Email | Password |
|---|---|---|
| Teacher | `teacher@calcai.test` | `Teacher123!` |
| Student | `alice@calcai.test` | `Student123!` |
| Student | `ben@calcai.test`, `chen@calcai.test`, `dana@calcai.test` | `Student123!` |

The login page has a "Fill demo credentials" link. A student account cannot sign in on the
Teacher tab and vice versa.

## How to run

You need Python 3.10+ and Node 18+. Use two terminals.

**Terminal 1: backend (http://localhost:8000)**
```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env               # Windows: copy .env.example .env
uvicorn app.main:app --reload --port 8000
```
Interactive API docs: http://localhost:8000/docs

**Terminal 2: frontend (http://localhost:5173)**
```bash
cd frontend
npm install
npm run dev
```
Open **http://localhost:5173**. Vite proxies `/api/*` to port 8000, so no CORS setup is needed in dev.

**Run backend tests**
```bash
cd backend && pytest -q
```

**Reset demo data:** stop the backend and delete `backend/calcai.db`; it is recreated and re-seeded on next start.

## Project layout

```
calcai-auth/
├── README.md
├── backend/
│   ├── requirements.txt
│   ├── .env.example
│   ├── app/
│   │   ├── main.py            # app setup, CORS, router registration, startup seeding
│   │   ├── config.py          # settings from env / .env
│   │   ├── database.py        # engine + session
│   │   ├── models.py          # User (role, mfa_enabled, mfa_secret), ChapterProgress
│   │   ├── schemas.py         # request/response models
│   │   ├── security.py        # bcrypt + JWT helpers
│   │   ├── deps.py            # get_current_user, require_student, require_teacher
│   │   ├── seed.py            # demo teacher, 4 students, mock progress
│   │   └── routers/
│   │       ├── auth.py        # POST /api/auth/login, GET /api/auth/me
│   │       ├── student.py     # GET /api/student/progress   (student only)
│   │       ├── teacher.py     # GET /api/teacher/students   (teacher only)
│   │       ├── mfa.py         # STUB, returns 501
│   │       └── profile.py     # GET /api/profile, PATCH /api/profile, PUT /zpi/profile/change-password
│   └── tests/test_auth.py
└── frontend/
    ├── package.json, vite.config.js, index.html
    └── src/
        ├── main.jsx, App.jsx, api.js, styles.css
        ├── auth/              # AuthContext (login/logout/session), ProtectedRoute
        ├── data/stewartChapters.js   # chapters 1–11 + sections
        ├── components/        # Shell (nav rail), MasteryBar, GraphArt
        └── pages/             # LoginPage, StudentDashboard, TeacherDashboard, Placeholder (MFA/Profile stubs)
```

## How auth works

1. The user picks a tab (Student/Teacher) and submits email + password.
2. `POST /api/auth/login` receives `{email, password, role}`. It returns the same generic 401 for
   unknown email, wrong password, **or** wrong role tab, so it does not reveal which accounts exist.
3. On success it returns `{access_token, mfa_required, user}`. The frontend keeps the token in
   `sessionStorage` and sends `Authorization: Bearer <token>` on every call.
4. Protected endpoints use `Depends(require_student)` / `Depends(require_teacher)` / `Depends(get_current_user)`.
   The frontend `ProtectedRoute` only improves UX; **the backend is the real gate**.

## Hand-off: MFA (teammate 1)

Applies to **both** roles. The route `/mfa` (frontend) and `/api/auth/mfa/*` (backend) are already wired as stubs.

**Backend** (`routers/mfa.py`, `models.py`, `routers/auth.py`)
1. `pip install pyotp qrcode` and add both to `requirements.txt`.
2. `POST /api/auth/mfa/setup`: generate `pyotp.random_base32()`, store it in `user.mfa_secret`
   (encrypt at rest, e.g. Fernet with a key from `.env`), return the `otpauth://` URI (and/or a QR image).
3. `POST /api/auth/mfa/enable`: take a 6-digit code, check with `pyotp.TOTP(secret).verify(code, valid_window=1)`,
   then set `user.mfa_enabled = True`. Generate ~8 one-time recovery codes (store hashed).
4. Change `login` in `routers/auth.py` (see the `TODO(MFA teammate)`): if `user.mfa_enabled`, return
   `mfa_required=True` and a **short-lived pre-auth token** (e.g. 5 min, claim `"scope": "mfa"`), not a full token.
   Make `get_current_user` reject tokens with that scope.
5. `POST /api/auth/mfa/verify`: pre-auth token + code (or recovery code) → full access token. Rate-limit attempts.
6. Add a "disable MFA" endpoint that requires the current password.
7. Add tests in `tests/` (valid code, wrong code, reused recovery code, pre-auth token cannot call other APIs).

**Frontend** (`pages/Placeholder.jsx` → new `pages/MfaPage.jsx`, `auth/AuthContext.jsx`)
1. Build the setup screen at `/mfa`: QR + manual key, a code input, and the recovery codes shown once.
2. Add a `/mfa/verify` route; in `AuthContext.login`, when `data.mfa_required` is true, keep the pre-auth token
   in memory and navigate there instead of storing a session.
3. Show the on/off state from `user.mfa_enabled` (already returned by the API).

Suggestion: require MFA for teacher accounts, since they can see all student data.

## Hand-off: Profile + password change + progress (teammate 2)

Route `/profile` (frontend) and `/api/profile/*`. One page for both roles, with role-specific sections.

**Backend** (`routers/profile.py`, `schemas.py`)
1. `GET /api/profile`: name, email, role, `mfa_enabled`.
2. `PATCH /api/profile`: update `full_name` (email changes should need re-verification; leave out of scope for now).
3. `POST /api/profile/change-password`: require `current_password`, enforce a policy (e.g. ≥ 10 chars),
   store with `hash_password`. Optionally add a `token_version` column to `User` and put it in the JWT so old
   tokens stop working after a change.
4. (Todo) **Student:** progress tracking. `GET /api/student/progress` already returns per-chapter mastery; add a history table
   (`user_id, chapter, mastery, recorded_at`) for charts over time, and let the adaptive quiz engine write to it.
5. (Todo) **Teacher:** class settings (e.g. course name) can be a small `Course` table; start simple.

**Frontend** (`pages/Placeholder.jsx` → new `pages/ProfilePage.jsx`)
1. Student sections: personal info form, change-password form, progress panel (reuse `MasteryBar` and `CHAPTERS`).
2. Teacher sections: personal info form, change-password form, class settings.
3. Use the existing `api()` helper; show errors like `LoginPage` does (message under the form, `role="alert"`).

## Known limitations before production

- Demo accounts and the default `SECRET_KEY` are for local use only. Set a long random `SECRET_KEY` in `.env`.
- No login rate limiting or lockout yet (add alongside MFA).
- Token is in `sessionStorage`; an `httpOnly` cookie is safer against XSS if you move to a single domain.
- No registration or password-reset flow; accounts are seeded. Real accounts would come from HKUST SSO or an admin import.
- Tables are created with `create_all`; adopt Alembic migrations once the schema starts changing.
- Chapter progress is mock data until the quiz engine (Objective 4) writes real results.

## Next steps for the wider project

The tutor (Objective 3), RAG (Objective 2) and quiz engine (Objective 4) can be added as new routers under
`backend/app/routers/` using the same `require_student` / `require_teacher` dependencies.
