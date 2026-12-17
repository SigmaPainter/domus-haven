
import uuid

from sqlalchemy import ForeignKey, String, Text, Uuid
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database.base import Base


class Object(Base):
    """Represents a household object or appliance."""

    __tablename__ = "objects"

    id: Mapped[uuid.UUID] = mapped_column(
        Uuid,
        primary_key=True,
        default=uuid.uuid4
    )

    # The room is optional because an object does not always have
    # a fixed location within the household.
    room_id: Mapped[uuid.UUID | None] = mapped_column(
        Uuid,
        ForeignKey("rooms.id", ondelete="SET NULL"),
        nullable=True
    )

    # Every object must belong to a category.
    category_id: Mapped[uuid.UUID] = mapped_column(
        Uuid,
        ForeignKey("object_categories.id"),
        nullable=False
    )

    name: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    description: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )

    brand: Mapped[str | None] = mapped_column(
        String(255),
        nullable=True
    )

    model: Mapped[str | None] = mapped_column(
        String(255),
        nullable=True
    )

    # Relationships to the room and category.
    room: Mapped["Room | None"] = relationship(
        "Room",
        back_populates="objects"
    )

    category: Mapped["ObjectCategory"] = relationship(
        "ObjectCategory",
        back_populates="objects"
    )

    # An object can have multiple instructions, FAQs,
    # images and original documents.
    instructions: Mapped[list["Instruction"]] = relationship(
        "Instruction",
        back_populates="object",
        cascade="all, delete-orphan"
    )

    faqs: Mapped[list["FAQ"]] = relationship(
        "FAQ",
        back_populates="object",
        cascade="all, delete-orphan"
    )

    images: Mapped[list["Image"]] = relationship(
        "Image",
        back_populates="object",
        cascade="all, delete-orphan"
    )

    documents: Mapped[list["ObjectDocument"]] = relationship(
        "ObjectDocument",
        back_populates="object",
        cascade="all, delete-orphan"
    )
