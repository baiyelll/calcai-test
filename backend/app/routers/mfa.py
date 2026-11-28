"""STUB for the MFA teammate. See README -> "Hand-off: MFA".
Endpoints are registered so the frontend can already call them; they return 501 for now."""
from fastapi import APIRouter, Depends, HTTPException

from ..deps import get_current_user
from ..models import User

router = APIRouter(prefix="/api/auth/mfa", tags=["mfa (todo)"])


def _todo():
    raise HTTPException(501, "MFA not implemented yet")


@router.post("/setup")
def setup(user: User = Depends(get_current_user)):
    """TODO: generate TOTP secret, return otpauth:// URI / QR."""
    _todo()


@router.post("/enable")
def enable(user: User = Depends(get_current_user)):
    """TODO: verify first 6-digit code, set user.mfa_enabled = True."""
    _todo()


@router.post("/verify")
def verify():
    """TODO: exchange pre-auth token + 6-digit code for a full access token."""
    _todo()
