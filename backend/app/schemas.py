from pydantic import BaseModel

from .models import Role


class LoginRequest(BaseModel):
    email: str
    password: str
    role: Role  # which login tab the user used: "student" or "teacher"


class UserOut(BaseModel):
    id: int
    email: str
    full_name: str
    role: Role
    mfa_enabled: bool

    model_config = {"from_attributes": True}


class TokenOut(BaseModel):
    access_token: str
    token_type: str = "bearer"
    # Teammate hook: when MFA is built, return mfa_required=True and a short-lived
    # "pre-auth" token instead of a full access token. See README.
    mfa_required: bool = False
    user: UserOut


class ChapterProgressOut(BaseModel):
    chapter: int
    mastery: float
    attempted: int


class StudentSummary(BaseModel):
    id: int
    full_name: str
    email: str
    overall_mastery: float
    progress: list[ChapterProgressOut]


class PasswordRequest(BaseModel):
    old_pass: str
    new_pass: str
