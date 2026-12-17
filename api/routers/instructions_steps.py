
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from database.dependencies import get_db
from database.models import Instruction, InstructionStep

from api.schemas.instruction_step import (
    InstructionStepCreate,
    InstructionStepResponse,
    InstructionStepUpdate
)


router = APIRouter(
    prefix="/instruction-steps",
    tags=["Instruction Steps"]
)


@router.get("/", response_model=list[InstructionStepResponse])
def get_instruction_steps(db: Session = Depends(get_db)):
    statement = select(InstructionStep)
    instruction_steps = db.scalars(statement).all()

    return instruction_steps


@router.post("/", response_model=InstructionStepResponse, status_code=201)
def create_instruction_step(
    step_data: InstructionStepCreate,
    db: Session = Depends(get_db)
):
    instruction = db.get(Instruction, step_data.instruction_id)

    if instruction is None:
        raise HTTPException(
            status_code=404,
            detail="Instruction not found"
        )

    step = InstructionStep(
        instruction_id=step_data.instruction_id,
        step_number=step_data.step_number,
        content=step_data.content,
        warning=step_data.warning
    )

    db.add(step)

    try:
        db.commit()
    except IntegrityError:
        db.rollback()

        raise HTTPException(
            status_code=409,
            detail="Step number already exists for this instruction"
        )

    db.refresh(step)

    return step


@router.get("/{step_id}", response_model=InstructionStepResponse)
def get_instruction_step(
    step_id: UUID,
    db: Session = Depends(get_db)
):
    step = db.get(InstructionStep, step_id)

    if step is None:
        raise HTTPException(
            status_code=404,
            detail="Instruction step not found"
        )

    return step


@router.put("/{step_id}", response_model=InstructionStepResponse)
def update_instruction_step(
    step_id: UUID,
    step_data: InstructionStepUpdate,
    db: Session = Depends(get_db)
):
    step = db.get(InstructionStep, step_id)

    if step is None:
        raise HTTPException(
            status_code=404,
            detail="Instruction step not found"
        )

    instruction = db.get(Instruction, step_data.instruction_id)

    if instruction is None:
        raise HTTPException(
            status_code=404,
            detail="Instruction not found"
        )

    step.instruction_id = step_data.instruction_id
    step.step_number = step_data.step_number
    step.content = step_data.content
    step.warning = step_data.warning

    try:
        db.commit()
    except IntegrityError:
        db.rollback()

        raise HTTPException(
            status_code=409,
            detail="Step number already exists for this instruction"
        )

    db.refresh(step)

    return step


@router.delete("/{step_id}", status_code=204)
def delete_instruction_step(
    step_id: UUID,
    db: Session = Depends(get_db)
):
    step = db.get(InstructionStep, step_id)

    if step is None:
        raise HTTPException(
            status_code=404,
            detail="Instruction step not found"
        )

    db.delete(step)
    db.commit()
