
from uuid import UUID

from pydantic import BaseModel, ConfigDict


class InstructionStepCreate(BaseModel):
    instruction_id: UUID
    step_number: int
    content: str
    warning: str | None = None


class InstructionStepResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    instruction_id: UUID
    step_number: int
    content: str
    warning: str | None


class InstructionStepUpdate(BaseModel):
    instruction_id: UUID
    step_number: int
    content: str
    warning: str | None = None
