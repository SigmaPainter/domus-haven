
import uuid

from sqlalchemy import ForeignKey, Integer, Text, UniqueConstraint, Uuid
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database.base import Base


class InstructionStep(Base):
    """Represents one ordered step within an instruction."""

    __tablename__ = "instruction_steps"

    # Prevent duplicate step numbers within the same instruction.
    __table_args__ = (
        UniqueConstraint(
            "instruction_id",
            "step_number",
            name="uq_instruction_step_number"
        ),
    )

    id: Mapped[uuid.UUID] = mapped_column(
        Uuid,
        primary_key=True,
        default=uuid.uuid4
    )

    instruction_id: Mapped[uuid.UUID] = mapped_column(
        Uuid,
        ForeignKey("instructions.id", ondelete="CASCADE"),
        nullable=False
    )

    step_number: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )

    content: Mapped[str] = mapped_column(
        Text,
        nullable=False
    )

    # Optional warning or safety information for this step.
    warning: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )

    instruction: Mapped["Instruction"] = relationship(
        "Instruction",
        back_populates="steps"
    )

    # A step can have multiple explanatory images.
    images: Mapped[list["InstructionStepImage"]] = relationship(
        "InstructionStepImage",
        back_populates="instruction_step",
        cascade="all, delete-orphan"
    )
