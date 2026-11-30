from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select, update
from sqlalchemy.orm import Session

from ..database import get_db
from ..deps import get_current_user
from ..models import User
from ..schemas import PasswordRequest, UserOut
from ..security import hash_password, verify_password

router = APIRouter(prefix="/api/profile", tags=["profile"])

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
    if (
        updated.id == orig.id
        and updated.email == orig.email
        and updated.full_name == orig.full_name
        and updated.role == orig.role
        and updated.mfa_enabled == orig.mfa_enabled
    ):
        raise HTTPException(status.HTTP_400_BAD_REQUEST, "No changes made")

    if (
        updated.id != orig.id
        or updated.email != orig.email
        or updated.role != orig.role
        or updated.mfa_enabled != orig.mfa_enabled
    ):
        raise HTTPException(status.HTTP_403_FORBIDDEN, "Forbidden")

    db.execute(update(User).where(User.id == orig.id).values(full_name=updated.full_name))
    db.commit()

    return


@router.post("/change-password")
def change_password(pr: PasswordRequest, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    if not verify_password(pr.old_pass, user.password_hash):
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Incorrect password")

    if pr.new_pass == "": # change password requirements maybe?
        raise HTTPException(status.HTTP_400_BAD_REQUEST, "Invalid password")

    newhash = hash_password(pr.new_pass)
    db.execute(update(User).where(User.id == user.id).values(password_hash=newhash))
    db.commit()

    return
