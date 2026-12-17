
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from database.dependencies import get_db
from database.models import Image, Instruction, Object

from api.schemas.image import (
    ImageCreate,
    ImageResponse,
    ImageUpdate
)


router = APIRouter(
    prefix="/images",
    tags=["Images"]
)


def validate_image_parent(
    object_id: UUID | None,
    instruction_id: UUID | None,
    db: Session
):
    # An image must belong to exactly one parent.
    if (object_id is None) == (instruction_id is None):
        raise HTTPException(
            status_code=422,
            detail="An image must belong to exactly one object or instruction"
        )

    if object_id is not None and db.get(Object, object_id) is None:
        raise HTTPException(
            status_code=404,
            detail="Object not found"
        )

    if instruction_id is not None and db.get(Instruction, instruction_id) is None:
        raise HTTPException(
            status_code=404,
            detail="Instruction not found"
        )


@router.get("/", response_model=list[ImageResponse])
def get_images(db: Session = Depends(get_db)):
    statement = select(Image)
    images = db.scalars(statement).all()

    return images


@router.post("/", response_model=ImageResponse, status_code=201)
def create_image(
    image_data: ImageCreate,
    db: Session = Depends(get_db)
):
    validate_image_parent(
        image_data.object_id,
        image_data.instruction_id,
        db
    )

    image = Image(
        object_id=image_data.object_id,
        instruction_id=image_data.instruction_id,
        file_path=image_data.file_path,
        description=image_data.description
    )

    db.add(image)

    try:
        db.commit()
    except IntegrityError:
        db.rollback()

        raise HTTPException(
            status_code=409,
            detail="Image violates a database constraint"
        )

    db.refresh(image)

    return image


@router.get("/{image_id}", response_model=ImageResponse)
def get_image(
    image_id: UUID,
    db: Session = Depends(get_db)
):
    image = db.get(Image, image_id)

    if image is None:
        raise HTTPException(
            status_code=404,
            detail="Image not found"
        )

    return image


@router.put("/{image_id}", response_model=ImageResponse)
def update_image(
    image_id: UUID,
    image_data: ImageUpdate,
    db: Session = Depends(get_db)
):
    image = db.get(Image, image_id)

    if image is None:
        raise HTTPException(
            status_code=404,
            detail="Image not found"
        )

    validate_image_parent(
        image_data.object_id,
        image_data.instruction_id,
        db
    )

    image.object_id = image_data.object_id
    image.instruction_id = image_data.instruction_id
    image.file_path = image_data.file_path
    image.description = image_data.description

    try:
        db.commit()
    except IntegrityError:
        db.rollback()

        raise HTTPException(
            status_code=409,
            detail="Image violates a database constraint"
        )

    db.refresh(image)

    return image


@router.delete("/{image_id}", status_code=204)
def delete_image(
    image_id: UUID,
    db: Session = Depends(get_db)
):
    image = db.get(Image, image_id)

    if image is None:
        raise HTTPException(
            status_code=404,
            detail="Image not found"
        )

    db.delete(image)
    db.commit()
