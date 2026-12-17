
import uuid
from datetime import datetime

from sqlalchemy import DateTime, String, Uuid, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database.base import Base


class Household(Base):
    """Represents a household that contains users and rooms."""

    __tablename__ = "households"

    id: Mapped[uuid.UUID] = mapped_column(
        Uuid,
        primary_key=True,
        default=uuid.uuid4
    )

    name: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    # Automatically records when the household was created.
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    # All users and rooms belonging to this household.
    # Deleting a household also deletes its users and rooms.
    users: Mapped[list["User"]] = relationship(
        "User",
        back_populates="household",
        cascade="all, delete-orphan"
    )

    rooms: Mapped[list["Room"]] = relationship(
        "Room",
        back_populates="household",
        cascade="all, delete-orphan"
    )
