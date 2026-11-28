"""Demo data. Mock accounts + mock progress so both dashboards have something to show."""
from sqlalchemy import select
from sqlalchemy.orm import Session

from .models import ChapterProgress, Role, User
from .security import hash_password

DEMO_TEACHER_PASSWORD = "Teacher123!"
DEMO_STUDENT_PASSWORD = "Student123!"

TEACHER = ("teacher@calcai.test", "Dr. Demo Teacher")

# mastery per Stewart chapter 1..11 (hand-written so the demo is deterministic)
STUDENTS = [
    ("alice@calcai.test", "Alice Wong",
     [95, 92, 90, 84, 78, 70, 62, 40, 35, 20, 10]),
    ("ben@calcai.test", "Ben Carter",
     [80, 72, 65, 55, 48, 30, 22, 10, 0, 0, 0]),
    ("chen@calcai.test", "Chen Yu",
     [100, 98, 96, 94, 92, 90, 88, 80, 76, 70, 64]),
    ("dana@calcai.test", "Dana Ismail",
     [60, 45, 50, 30, 25, 15, 5, 0, 0, 0, 0]),
]


def seed_demo_data(db: Session) -> None:
    if db.scalar(select(User.id).limit(1)) is not None:
        return  # already seeded

    db.add(User(email=TEACHER[0], full_name=TEACHER[1], role=Role.teacher,
                password_hash=hash_password(DEMO_TEACHER_PASSWORD)))

    for email, name, mastery in STUDENTS:
        student = User(email=email, full_name=name, role=Role.student,
                       password_hash=hash_password(DEMO_STUDENT_PASSWORD))
        student.progress = [
            ChapterProgress(chapter=i + 1, mastery=m, attempted=round(m / 100 * 20))
            for i, m in enumerate(mastery)
        ]
        db.add(student)
    db.commit()
