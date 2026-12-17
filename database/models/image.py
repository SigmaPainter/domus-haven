
import uuid
from datetime import datetime

from sqlalchemy import (
    CheckConstraint,
    DateTime,
    ForeignKey,
    String,
    Text,
    Uuid,
    func
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database.base import Base


class Image(Base):
    """Stores images belonging to an object or an instruction."""

    __tablename__ = "images"

    # An image must belong to exactly one parent:
    # either an object or an instruction, never both.
    __table_args__ = (
        CheckConstraint(
            """
            (object_id IS NOT NULL AND instruction_id IS NULL)
            OR
            (object_id IS NULL AND instruction_id IS NOT NULL)
            """,
            name="ck_image_exactly_one_parent"
        ),
    )

    id: Mapped[uuid.UUID] = mapped_column(
        Uuid,
        primary_key=True,
        default=uuid.uuid4
    )

    object_id: Mapped[uuid.UUID | None] = mapped_column(
        Uuid,
        ForeignKey("objects.id", ondelete="CASCADE"),
        nullable=True
    )

    instruction_id: Mapped[uuid.UUID | None] = mapped_column(
        Uuid,
        ForeignKey("instructions.id", ondelete="CASCADE"),
        nullable=True
    )

    file_path: Mapped[str] = mapped_column(
        String(500),
        nullable=False
    )

    description: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    object: Mapped["Object | None"] = relationship(
        "Object",
        back_populates="images"
    )

    instruction: Mapped["Instruction | None"] = relationship(
        "Instruction",
        back_populates="images"
    )
