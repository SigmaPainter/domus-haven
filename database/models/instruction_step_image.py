
import uuid

from sqlalchemy import ForeignKey, String, Text, Uuid
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database.base import Base


class InstructionStepImage(Base):
    """Stores images associated with individual instruction steps."""

    __tablename__ = "instruction_step_images"

    id: Mapped[uuid.UUID] = mapped_column(
        Uuid,
        primary_key=True,
        default=uuid.uuid4
    )

    instruction_step_id: Mapped[uuid.UUID] = mapped_column(
        Uuid,
        ForeignKey("instruction_steps.id", ondelete="CASCADE"),
        nullable=False
    )

    # Path or storage key pointing to the actual image file.
    file_path: Mapped[str] = mapped_column(
        String(500),
        nullable=False
    )

    description: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )

    instruction_step: Mapped["InstructionStep"] = relationship(
        "InstructionStep",
        back_populates="images"
    )
