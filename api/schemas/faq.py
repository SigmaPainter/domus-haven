from uuid import UUID

from pydantic import BaseModel, ConfigDict


class FAQCreate(BaseModel):
    object_id: UUID
    question: str
    answer: str


class FAQResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    object_id: UUID
    question: str
    answer: str


class FAQUpdate(BaseModel):
    object_id: UUID
    question: str
    answer: str
