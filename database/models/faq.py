
import uuid

from sqlalchemy import ForeignKey, Text, Uuid
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database.base import Base


class FAQ(Base):
    """Stores frequently asked questions about a household object."""

    __tablename__ = "faqs"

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

    question: Mapped[str] = mapped_column(
        Text,
        nullable=False
    )

    answer: Mapped[str] = mapped_column(
        Text,
        nullable=False
    )

    object: Mapped["Object"] = relationship(
        "Object",
        back_populates="faqs"
    )
