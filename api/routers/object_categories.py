
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from database.dependencies import get_db
from database.models import ObjectCategory

from api.schemas.object_category import (
    ObjectCategoryCreate,
    ObjectCategoryResponse,
    ObjectCategoryUpdate
)


router = APIRouter(
    prefix="/object-categories",
    tags=["Object Categories"]
)


@router.get("/", response_model=list[ObjectCategoryResponse])
def get_object_categories(db: Session = Depends(get_db)):
    statement = select(ObjectCategory)
    categories = db.scalars(statement).all()

    return categories


@router.post("/", response_model=ObjectCategoryResponse, status_code=201)
def create_object_category(
    category_data: ObjectCategoryCreate,
    db: Session = Depends(get_db)
):
    category = ObjectCategory(
        name=category_data.name,
        description=category_data.description
    )

    db.add(category)
    db.commit()
    db.refresh(category)

    return category


@router.get("/{category_id}", response_model=ObjectCategoryResponse)
def get_object_category(
    category_id: UUID,
    db: Session = Depends(get_db)
):
    category = db.get(ObjectCategory, category_id)

    if category is None:
        raise HTTPException(
            status_code=404,
            detail="Object category not found"
        )

    return category


@router.put("/{category_id}", response_model=ObjectCategoryResponse)
def update_object_category(
    category_id: UUID,
    category_data: ObjectCategoryUpdate,
    db: Session = Depends(get_db)
):
    category = db.get(ObjectCategory, category_id)

    if category is None:
        raise HTTPException(
            status_code=404,
            detail="Object category not found"
        )

    category.name = category_data.name
    category.description = category_data.description

    db.commit()
    db.refresh(category)

    return category


@router.delete("/{category_id}", status_code=204)
def delete_object_category(
    category_id: UUID,
    db: Session = Depends(get_db)
):
    category = db.get(ObjectCategory, category_id)

    if category is None:
        raise HTTPException(
            status_code=404,
            detail="Object category not found"
        )

    db.delete(category)
    db.commit()
