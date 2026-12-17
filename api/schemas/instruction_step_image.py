from uuid import UUID

from pydantic import BaseModel, ConfigDict


class InstructionStepImageCreate(BaseModel):
    instruction_step_id: UUID
    file_path: str
    description: str | None = None


class InstructionStepImageResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: UUID
    instruction_step_id: UUID
    file_path: str
    description: str | None


class InstructionStepImageUpdate(BaseModel):
    instruction_step_id: UUID
    file_path: str
    description: str | None = None
