
from uuid import UUID

from pydantic import BaseModel, ConfigDict


class ObjectCreate(BaseModel):
    room_id: UUID | None = None
    category_id: UUID
    name: str
    description: str | None = None
    brand: str | None = None
    model: str | None = None


class ObjectResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    room_id: UUID | None
    category_id: UUID
    name: str
    description: str | None
    brand: str | None
    model: str | None


class ObjectUpdate(BaseModel):
    room_id: UUID | None = None
    category_id: UUID
    name: str
    description: str | None = None
    brand: str | None = None
    model: str | None = None
