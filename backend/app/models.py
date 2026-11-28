import enum

from sqlalchemy import Enum, Float, ForeignKey, Integer, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .database import Base


class Role(str, enum.Enum):
    student = "student"
    teacher = "teacher"


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True)
    full_name: Mapped[str] = mapped_column(String(120))
    role: Mapped[Role] = mapped_column(Enum(Role))
    password_hash: Mapped[str] = mapped_column(String(255))

    # --- Hooks for teammates (see README "Hand-off") -------------------------
    # MFA: store the TOTP secret here (encrypt it!) and flip mfa_enabled once verified.
    mfa_enabled: Mapped[bool] = mapped_column(default=False)
    mfa_secret: Mapped[str | None] = mapped_column(String(255), nullable=True)

    progress: Mapped[list["ChapterProgress"]] = relationship(
        back_populates="user", cascade="all, delete-orphan"
    )


class ChapterProgress(Base):
    """Mastery (0-100) and questions attempted per Stewart chapter, per student."""

    __tablename__ = "chapter_progress"
    __table_args__ = (UniqueConstraint("user_id", "chapter"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    chapter: Mapped[int] = mapped_column(Integer)  # 1..11
    mastery: Mapped[float] = mapped_column(Float, default=0.0)
    attempted: Mapped[int] = mapped_column(Integer, default=0)

    user: Mapped[User] = relationship(back_populates="progress")
