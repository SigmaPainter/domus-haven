from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from database.dependencies import get_db
from database.models import InstructionStep, InstructionStepImage

from api.schemas.instruction_step_image import (
    InstructionStepImageCreate,
    InstructionStepImageResponse,
    InstructionStepImageUpdate
)


router = APIRouter(
    prefix="/instruction-step-images",
    tags=["Instruction Step Images"]
)


@router.get("/", response_model=list[InstructionStepImageResponse])
def get_instruction_step_images(db: Session = Depends(get_db)):
    statement = select(InstructionStepImage)
    images = db.scalars(statement).all()
    return images


@router.post("/", response_model=InstructionStepImageResponse, status_code=201)
def create_instruction_step_image(
    image_data: InstructionStepImageCreate,
    db: Session = Depends(get_db)
):
    instruction_step = db.get(
        InstructionStep,
        image_data.instruction_step_id
    )

    if instruction_step is None:
        raise HTTPException(
            status_code=404,
            detail="Instruction step not found"
        )

    image = InstructionStepImage(
        instruction_step_id=image_data.instruction_step_id,
        file_path=image_data.file_path,
        description=image_data.description
    )

    db.add(image)
    db.commit()
    db.refresh(image)

    return image


@router.get("/{image_id}", response_model=InstructionStepImageResponse)
def get_instruction_step_image(
    image_id: UUID,
    db: Session = Depends(get_db)
):
    image = db.get(InstructionStepImage, image_id)

    if image is None:
        raise HTTPException(
            status_code=404,
            detail="Instruction step image not found"
        )

    return image


@router.put("/{image_id}", response_model=InstructionStepImageResponse)
def update_instruction_step_image(
    image_id: UUID,
    image_data: InstructionStepImageUpdate,
    db: Session = Depends(get_db)
):
    image = db.get(InstructionStepImage, image_id)

    if image is None:
        raise HTTPException(
            status_code=404,
            detail="Instruction step image not found"
        )

    instruction_step = db.get(
        InstructionStep,
        image_data.instruction_step_id
    )

    if instruction_step is None:
        raise HTTPException(
            status_code=404,
            detail="Instruction step not found"
        )

    image.instruction_step_id = image_data.instruction_step_id
    image.file_path = image_data.file_path
    image.description = image_data.description

    db.commit()
    db.refresh(image)

    return image


@router.delete("/{image_id}", status_code=204)
def delete_instruction_step_image(
    image_id: UUID,
    db: Session = Depends(get_db)
):
    image = db.get(InstructionStepImage, image_id)

    if image is None:
        raise HTTPException(
            status_code=404,
            detail="Instruction step image not found"
        )

    db.delete(image)
    db.commit()
