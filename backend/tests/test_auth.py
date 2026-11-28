import os

os.environ["DATABASE_URL"] = "sqlite:///./test.db"

from fastapi.testclient import TestClient  # noqa: E402

from app.main import app  # noqa: E402


def login(c, email, password, role):
    return c.post("/api/auth/login", json={"email": email, "password": password, "role": role})


def test_flow():
    with TestClient(app) as c:
        # student login OK
        r = login(c, "alice@calcai.test", "Student123!", "student")
        assert r.status_code == 200
        st = r.json()["access_token"]
        h = {"Authorization": f"Bearer {st}"}
        assert c.get("/api/auth/me", headers=h).json()["role"] == "student"
        assert len(c.get("/api/student/progress", headers=h).json()) == 11

        # student cannot see teacher data
        assert c.get("/api/teacher/students", headers=h).status_code == 403

        # wrong password / wrong role tab / unknown user -> same 401
        assert login(c, "alice@calcai.test", "bad", "student").status_code == 401
        assert login(c, "alice@calcai.test", "Student123!", "teacher").status_code == 401
        assert login(c, "nobody@calcai.test", "x", "student").status_code == 401

        # teacher login + student list
        r = login(c, "teacher@calcai.test", "Teacher123!", "teacher")
        th = {"Authorization": f"Bearer {r.json()['access_token']}"}
        students = c.get("/api/teacher/students", headers=th).json()
        assert len(students) == 4
        assert c.get("/api/student/progress", headers=th).status_code == 403

        # no token
        assert c.get("/api/auth/me").status_code == 401
