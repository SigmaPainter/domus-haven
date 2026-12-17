
import uuid

from sqlalchemy import String, Text, Uuid
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database.base import Base


class ObjectCategory(Base):
    """Defines categories used to classify household objects."""

    __tablename__ = "object_categories"

    id: Mapped[uuid.UUID] = mapped_column(
        Uuid,
        primary_key=True,
        default=uuid.uuid4
    )

    name: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    # Optional additional information about the category.
    description: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )

    # All objects belonging to this category.
    objects: Mapped[list["Object"]] = relationship(
        "Object",
        back_populates="category"
    )
