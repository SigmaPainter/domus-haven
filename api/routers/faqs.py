from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from database.dependencies import get_db
from database.models import FAQ, Object

from api.schemas.faq import (
    FAQCreate,
    FAQResponse,
    FAQUpdate
)


router = APIRouter(
    prefix="/faqs",
    tags=["FAQs"]
)


@router.get("/", response_model=list[FAQResponse])
def get_faqs(db: Session = Depends(get_db)):
    statement = select(FAQ)
    faqs = db.scalars(statement).all()
    return faqs


@router.post("/", response_model=FAQResponse, status_code=201)
def create_faq(faq_data: FAQCreate, db: Session = Depends(get_db)):
    object_item = db.get(Object, faq_data.object_id)

    if object_item is None:
        raise HTTPException(
            status_code=404,
            detail="Object not found"
        )

    faq = FAQ(
        object_id=faq_data.object_id,
        question=faq_data.question,
        answer=faq_data.answer
    )

    db.add(faq)
    db.commit()
    db.refresh(faq)

    return faq


@router.get("/{faq_id}", response_model=FAQResponse)
def get_faq(faq_id: UUID, db: Session = Depends(get_db)):
    faq = db.get(FAQ, faq_id)

    if faq is None:
        raise HTTPException(
            status_code=404,
            detail="FAQ not found"
        )

    return faq


@router.put("/{faq_id}", response_model=FAQResponse)
def update_faq(
    faq_id: UUID,
    faq_data: FAQUpdate,
    db: Session = Depends(get_db)
):
    faq = db.get(FAQ, faq_id)

    if faq is None:
        raise HTTPException(
            status_code=404,
            detail="FAQ not found"
        )

    object_item = db.get(Object, faq_data.object_id)

    if object_item is None:
        raise HTTPException(
            status_code=404,
            detail="Object not found"
        )

    faq.object_id = faq_data.object_id
    faq.question = faq_data.question
    faq.answer = faq_data.answer

    db.commit()
    db.refresh(faq)

    return faq


@router.delete("/{faq_id}", status_code=204)
def delete_faq(faq_id: UUID, db: Session = Depends(get_db)):
    faq = db.get(FAQ, faq_id)

    if faq is None:
        raise HTTPException(
            status_code=404,
            detail="FAQ not found"
        )

    db.delete(faq)
    db.commit()
