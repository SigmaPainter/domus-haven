
from uuid import UUID
from datetime import datetime

from pydantic import BaseModel, ConfigDict


class ImageCreate(BaseModel):
    object_id: UUID | None = None
    instruction_id: UUID | None = None
    file_path: str
    description: str | None = None


class ImageResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    object_id: UUID | None
    instruction_id: UUID | None
    file_path: str
    description: str | None
    created_at: datetime


class ImageUpdate(BaseModel):
    object_id: UUID | None = None
    instruction_id: UUID | None = None
    file_path: str
    description: str | None = None
