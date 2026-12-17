
from uuid import UUID
from datetime import datetime

from pydantic import BaseModel, ConfigDict


class UserCreate(BaseModel):
    household_id: UUID
    name: str
    email: str


class UserResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    household_id: UUID
    name: str
    email: str
    created_at: datetime


class UserUpdate(BaseModel):
    household_id: UUID
    name: str
    email: str
