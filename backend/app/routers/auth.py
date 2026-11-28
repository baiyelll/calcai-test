from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from ..database import get_db
from ..deps import get_current_user
from ..models import User
from ..schemas import LoginRequest, TokenOut, UserOut
from ..security import create_access_token, hash_password, verify_password

router = APIRouter(prefix="/api/auth", tags=["auth"])

# Used to burn the same CPU time when the email is unknown (blunts user enumeration by timing).
_DUMMY_HASH = hash_password("not-a-real-password")


@router.post("/login", response_model=TokenOut)
def login(body: LoginRequest, db: Session = Depends(get_db)):
    user = db.scalar(select(User).where(User.email == body.email.strip().lower()))
    ok = verify_password(body.password, user.password_hash if user else _DUMMY_HASH)

    # One generic error for: unknown email, wrong password, or wrong role tab.
    if not user or not ok or user.role != body.role:
        raise HTTPException(
            status.HTTP_401_UNAUTHORIZED,
            f"Incorrect email or password for a {body.role.value} account.",
        )

    # TODO(MFA teammate): if user.mfa_enabled, return mfa_required=True + a short-lived
    # pre-auth token here, and issue the real token from POST /api/auth/mfa/verify.
    return TokenOut(
        access_token=create_access_token(user.id, user.role.value),
        mfa_required=False,
        user=UserOut.model_validate(user),
    )


@router.get("/me", response_model=UserOut)
def me(user: User = Depends(get_current_user)):
    return user
