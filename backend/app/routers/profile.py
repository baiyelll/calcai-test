"""STUB for the Profile teammate. See README -> "Hand-off: Profile".
Endpoints are registered so the frontend can already call them; they return 501 for now."""
from fastapi import APIRouter, Depends, HTTPException

from ..deps import get_current_user
from ..models import User

router = APIRouter(prefix="/api/profile", tags=["profile (todo)"])


def _todo():
    raise HTTPException(501, "Profile endpoints not implemented yet")


@router.get("")
def get_profile(user: User = Depends(get_current_user)):
    """TODO: personal info (name, email, role) + MFA status."""
    _todo()


@router.patch("")
def update_profile(user: User = Depends(get_current_user)):
    """TODO: update display name etc."""
    _todo()


@router.post("/change-password")
def change_password(user: User = Depends(get_current_user)):
    """TODO: verify current password, enforce policy, store new hash."""
    _todo()
