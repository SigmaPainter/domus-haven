from uuid import UUID
from datetime import datetime

from pydantic import BaseModel, ConfigDict


class ObjectDocumentCreate(BaseModel):
    object_id: UUID
    title: str
    file_path: str
    file_type: str
    description: str | None = None


class ObjectDocumentResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    object_id: UUID
    title: str
    file_path: str
    file_type: str
    description: str | None
    processing_status: str
    created_at: datetime


class ObjectDocumentUpdate(BaseModel):
    object_id: UUID
    title: str
    file_path: str
    file_type: str
    description: str | None = None
    processing_status: str
