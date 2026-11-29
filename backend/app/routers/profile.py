"""STUB for the Profile teammate. See README -> "Hand-off: Profile".
Endpoints are registered so the frontend can already call them; they return 501 for now."""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import update
from sqlalchemy.orm import Session

from ..deps import get_current_user
from ..models import User
from ..schemas import UserOut
from ..database import get_db

import json

router = APIRouter(prefix="/api/profile", tags=["profile"])


def _todo():
    raise HTTPException(501, "Profile endpoints not implemented yet")


@router.get("", response_model=UserOut)
def get_profile(user: User = Depends(get_current_user)):
    return user
    ret = {
        "id": user.id,
        "email": user.email,
        "full_name": user.full_name,
        "role": user.role,
        "mfa_enabled": user.mfa_enabled
    }
    return ret


@router.patch("")
def update_profile(updated: UserOut, orig: User = Depends(get_current_user), db: Session = Depends(get_db)):
    if (updated.full_name == orig.full_name):
        return

    usr = db.get(User, orig.id)
    if not usr:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Not found")

    db.execute(update(User).where(User.id == orig.id).values(full_name=updated.full_name))
    db.commit()

    return


@router.post("/change-password")
def change_password(user: User = Depends(get_current_user)):
    """TODO: verify current password, enforce policy, store new hash."""
    _todo()
