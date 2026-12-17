
from uuid import UUID

from pydantic import BaseModel, ConfigDict


class ObjectCategoryCreate(BaseModel):
    name: str
    description: str | None = None


class ObjectCategoryResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    name: str
    description: str | None


class ObjectCategoryUpdate(BaseModel):
    name: str
    description: str | None = None
