from fastapi import APIRouter, Depends

from ..deps import require_student
from ..models import User
from ..schemas import ChapterProgressOut

router = APIRouter(prefix="/api/student", tags=["student"])


@router.get("/progress", response_model=list[ChapterProgressOut])
def my_progress(user: User = Depends(require_student)):
    return sorted(user.progress, key=lambda p: p.chapter)
