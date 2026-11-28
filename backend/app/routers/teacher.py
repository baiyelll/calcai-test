from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from ..database import get_db
from ..deps import require_teacher
from ..models import Role, User
from ..schemas import ChapterProgressOut, StudentSummary

router = APIRouter(prefix="/api/teacher", tags=["teacher"])


@router.get("/students", response_model=list[StudentSummary])
def list_students(_: User = Depends(require_teacher), db: Session = Depends(get_db)):
    students = db.scalars(select(User).where(User.role == Role.student).order_by(User.full_name))
    out = []
    for s in students:
        prog = sorted(s.progress, key=lambda p: p.chapter)
        overall = round(sum(p.mastery for p in prog) / len(prog), 1) if prog else 0.0
        out.append(StudentSummary(
            id=s.id, full_name=s.full_name, email=s.email, overall_mastery=overall,
            progress=[ChapterProgressOut(chapter=p.chapter, mastery=p.mastery, attempted=p.attempted)
                      for p in prog],
        ))
    return out
