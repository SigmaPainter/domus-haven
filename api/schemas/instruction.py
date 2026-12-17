
from uuid import UUID
from datetime import datetime

from pydantic import BaseModel, ConfigDict


class InstructionCreate(BaseModel):
    object_id: UUID
    title: str
    description: str | None = None


class InstructionResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    object_id: UUID
    title: str
    description: str | None
    created_at: datetime
    updated_at: datetime


class InstructionUpdate(BaseModel):
    object_id: UUID
    title: str
    description: str | None = None
