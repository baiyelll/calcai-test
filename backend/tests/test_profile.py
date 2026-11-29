import os
import shutil
import tempfile

tmpdir = tempfile.TemporaryDirectory()
shutil.copyfile("test.db", tmpdir.name + "test.db.cpy.db")
os.environ["DATABASE_URL"] = "sqlite:///" + tmpdir.name + "/test.db.cpy.db"


from fastapi.testclient import TestClient  # noqa: E402

from app.main import app  # noqa: E402


def login(c, email, password, role):
    return c.post("/api/auth/login", json={"email": email, "password": password, "role": role})

def get_profile(c, tok):
    return c.get("/api/profile", headers={"Authorization": f"Bearer {tok}"})

def change_profile(c, tok, id, email, full_name, role, mfa_enabled):
    return c.patch("/api/profile", json={"id": id, "email": email, "full_name": full_name, "role": role, "mfa_enabled": mfa_enabled}, headers={"Authorization": f"Bearer {tok}"})

def change_password(c, tok, old_pass, new_pass):
    return c.post("/api/profile/change-password", json={"old_pass": old_pass, "new_pass": new_pass}, headers={"Authorization": f"Bearer {tok}"})

def test_flow():
    with TestClient(app) as c:
        # student login OK
        r = login(c, "alice@calcai.test", "Student123!", "student")
        assert r.status_code == 200
        tok = r.json()["access_token"]

        # getting profile
        r = get_profile(c, tok)
        assert r.status_code == 200

        # no changes not allowed
        r = change_profile(c, tok, 2, "alice@calcai.test", "Alice Wong", "student", False)
        assert r.status_code == 400

        # setting email not allowed
        r = change_profile(c, tok, 2, "foo@bar.baz", "Alice Wong", "student", False)
        assert r.status_code == 403

        # setting role not allowed
        r = change_profile(c, tok, 2, "alice@calcai.test", "Alice Wong", "teacher", False)
        assert r.status_code == 403

        # setting name allowed
        r = change_profile(c, tok, 2, "alice@calcai.test", "Alice Wong 123", "student", False)
        assert r.status_code == 200
        r = get_profile(c, tok)
        assert r.json()["full_name"] == "Alice Wong 123"

        # change 'er back
        r = change_profile(c, tok, 2, "alice@calcai.test", "Alice Wong", "student", False)
        assert r.status_code == 200
        r = get_profile(c, tok)
        assert r.json()["full_name"] == "Alice Wong"

        # pw change w/ incorrect orig pw
        r = change_password(c, tok, "wrongpw", "hunter2")
        assert r.status_code == 401

        # pw change w/ invalid new pw
        r = change_password(c, tok, "Student123!", "")
        assert r.status_code == 400

        # pw change
        r = change_password(c, tok, "Student123!", "hunter2")
        assert r.status_code == 200
        r = login(c, "alice@calcai.test", "Student123!", "student")
        assert r.status_code == 401
        r = login(c, "alice@calcai.test", "hunter2", "student")
        assert r.status_code == 200

        # cleanup
        tmpdir.cleanup()
