
import uuid
from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, String, Text, Uuid, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database.base import Base


class Instruction(Base):
    """Contains an instruction for using a household object."""

    __tablename__ = "instructions"

    id: Mapped[uuid.UUID] = mapped_column(
        Uuid,
        primary_key=True,
        default=uuid.uuid4
    )

    object_id: Mapped[uuid.UUID] = mapped_column(
        Uuid,
        ForeignKey("objects.id", ondelete="CASCADE"),
        nullable=False
    )

    title: Mapped[str] = mapped_column(
        String(255),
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

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False
    )

    # The object this instruction belongs to.
    object: Mapped["Object"] = relationship(
        "Object",
        back_populates="instructions"
    )

    # An instruction consists of ordered steps.
    steps: Mapped[list["InstructionStep"]] = relationship(
        "InstructionStep",
        back_populates="instruction",
        cascade="all, delete-orphan",
        order_by="InstructionStep.step_number"
    )

    # Images that illustrate the instruction as a whole.
    images: Mapped[list["Image"]] = relationship(
        "Image",
        back_populates="instruction",
        cascade="all, delete-orphan"
    )
