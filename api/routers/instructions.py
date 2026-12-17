
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from database.dependencies import get_db
from database.models import Instruction, Object

from api.schemas.instruction import (
    InstructionCreate,
    InstructionResponse,
    InstructionUpdate
)


router = APIRouter(
    prefix="/instructions",
    tags=["Instructions"]
)


@router.get("/", response_model=list[InstructionResponse])
def get_instructions(db: Session = Depends(get_db)):
    statement = select(Instruction)
    instructions = db.scalars(statement).all()

    return instructions


@router.post("/", response_model=InstructionResponse, status_code=201)
def create_instruction(
    instruction_data: InstructionCreate,
    db: Session = Depends(get_db)
):
    object = db.get(Object, instruction_data.object_id)

    if object is None:
        raise HTTPException(
            status_code=404,
            detail="Object not found"
        )

    instruction = Instruction(
        object_id=instruction_data.object_id,
        title=instruction_data.title,
        description=instruction_data.description
    )

    db.add(instruction)
    db.commit()
    db.refresh(instruction)

    return instruction


@router.get("/{instruction_id}", response_model=InstructionResponse)
def get_instruction(
    instruction_id: UUID,
    db: Session = Depends(get_db)
):
    instruction = db.get(Instruction, instruction_id)

    if instruction is None:
        raise HTTPException(
            status_code=404,
            detail="Instruction not found"
        )

    return instruction


@router.put("/{instruction_id}", response_model=InstructionResponse)
def update_instruction(
    instruction_id: UUID,
    instruction_data: InstructionUpdate,
    db: Session = Depends(get_db)
):
    instruction = db.get(Instruction, instruction_id)

    if instruction is None:
        raise HTTPException(
            status_code=404,
            detail="Instruction not found"
        )

    object = db.get(Object, instruction_data.object_id)

    if object is None:
        raise HTTPException(
            status_code=404,
            detail="Object not found"
        )

    instruction.object_id = instruction_data.object_id
    instruction.title = instruction_data.title
    instruction.description = instruction_data.description

    db.commit()
    db.refresh(instruction)

    return instruction


@router.delete("/{instruction_id}", status_code=204)
def delete_instruction(
    instruction_id: UUID,
    db: Session = Depends(get_db)
):
    instruction = db.get(Instruction, instruction_id)

    if instruction is None:
        raise HTTPException(
            status_code=404,
            detail="Instruction not found"
        )

    db.delete(instruction)
    db.commit()
