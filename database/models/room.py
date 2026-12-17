
import uuid

from sqlalchemy import ForeignKey, String, Text, Uuid
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database.base import Base


class Room(Base):
    """Represents a room within a household that can contain objects."""

    __tablename__ = "rooms"

    id: Mapped[uuid.UUID] = mapped_column(
        Uuid,
        primary_key=True,
        default=uuid.uuid4
    )

    household_id: Mapped[uuid.UUID] = mapped_column(
        Uuid,
        ForeignKey("households.id"),
        nullable=False
    )

    name: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    # Optional additional information about the room.
    description: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )

    # The household this room belongs to.
    household: Mapped["Household"] = relationship(
        "Household",
        back_populates="rooms"
    )


    # All objects located in this room.
    # Objects are retained when the room is deleted, with room_id set to NULL.
    objects: Mapped[list["Object"]] = relationship(
        "Object",
        back_populates="room",
        passive_deletes=True
    )

