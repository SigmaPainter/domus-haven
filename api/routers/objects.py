
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from database.dependencies import get_db
from database.models import Object, ObjectCategory, Room

from api.schemas.object import (
    ObjectCreate,
    ObjectResponse,
    ObjectUpdate
)


router = APIRouter(
    prefix="/objects",
    tags=["Objects"]
)


@router.get("/", response_model=list[ObjectResponse])
def get_objects(db: Session = Depends(get_db)):
    statement = select(Object)
    objects = db.scalars(statement).all()

    return objects


@router.post("/", response_model=ObjectResponse, status_code=201)
def create_object(
    object_data: ObjectCreate,
    db: Session = Depends(get_db)
):
    category = db.get(ObjectCategory, object_data.category_id)

    if category is None:
        raise HTTPException(
            status_code=404,
            detail="Object category not found"
        )

    if object_data.room_id is not None:
        room = db.get(Room, object_data.room_id)

        if room is None:
            raise HTTPException(
                status_code=404,
                detail="Room not found"
            )

    object = Object(
        room_id=object_data.room_id,
        category_id=object_data.category_id,
        name=object_data.name,
        description=object_data.description,
        brand=object_data.brand,
        model=object_data.model
    )

    db.add(object)
    db.commit()
    db.refresh(object)

    return object


@router.get("/{object_id}", response_model=ObjectResponse)
def get_object(
    object_id: UUID,
    db: Session = Depends(get_db)
):
    object = db.get(Object, object_id)

    if object is None:
        raise HTTPException(
            status_code=404,
            detail="Object not found"
        )

    return object


@router.put("/{object_id}", response_model=ObjectResponse)
def update_object(
    object_id: UUID,
    object_data: ObjectUpdate,
    db: Session = Depends(get_db)
):
    object = db.get(Object, object_id)

    if object is None:
        raise HTTPException(
            status_code=404,
            detail="Object not found"
        )

    category = db.get(ObjectCategory, object_data.category_id)

    if category is None:
        raise HTTPException(
            status_code=404,
            detail="Object category not found"
        )

    if object_data.room_id is not None:
        room = db.get(Room, object_data.room_id)

        if room is None:
            raise HTTPException(
                status_code=404,
                detail="Room not found"
            )

    object.room_id = object_data.room_id
    object.category_id = object_data.category_id
    object.name = object_data.name
    object.description = object_data.description
    object.brand = object_data.brand
    object.model = object_data.model

    db.commit()
    db.refresh(object)

    return object


@router.delete("/{object_id}", status_code=204)
def delete_object(
    object_id: UUID,
    db: Session = Depends(get_db)
):
    object = db.get(Object, object_id)

    if object is None:
        raise HTTPException(
            status_code=404,
            detail="Object not found"
        )

    db.delete(object)
    db.commit()
