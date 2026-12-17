
from uuid import UUID

from pydantic import BaseModel, ConfigDict


class RoomCreate(BaseModel):
    household_id: UUID
    name: str
    description: str | None = None


class RoomResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    household_id: UUID
    name: str
    description: str | None


class RoomUpdate(BaseModel):
    name: str
    description: str | None = None
