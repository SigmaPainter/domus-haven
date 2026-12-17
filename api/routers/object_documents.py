
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from database.dependencies import get_db
from database.models import Object, ObjectDocument

from api.schemas.object_document import (
    ObjectDocumentCreate,
    ObjectDocumentResponse,
    ObjectDocumentUpdate
)


router = APIRouter(
    prefix="/object-documents",
    tags=["Object Documents"]
)

VALID_PROCESSING_STATUSES = {
    "pending",
    "processing",
    "completed",
    "failed"
}


def validate_processing_status(status: str):
    if status not in VALID_PROCESSING_STATUSES:
        raise HTTPException(
            status_code=422,
            detail="Invalid processing status"
        )


@router.get("/", response_model=list[ObjectDocumentResponse])
def get_object_documents(db: Session = Depends(get_db)):
    statement = select(ObjectDocument)
    documents = db.scalars(statement).all()
    return documents


@router.post("/", response_model=ObjectDocumentResponse, status_code=201)
def create_object_document(
    document_data: ObjectDocumentCreate,
    db: Session = Depends(get_db)
):
    object_item = db.get(Object, document_data.object_id)

    if object_item is None:
        raise HTTPException(
            status_code=404,
            detail="Object not found"
        )

    document = ObjectDocument(
        object_id=document_data.object_id,
        title=document_data.title,
        file_path=document_data.file_path,
        file_type=document_data.file_type,
        description=document_data.description
    )

    db.add(document)
    db.commit()
    db.refresh(document)

    return document


@router.get("/{document_id}", response_model=ObjectDocumentResponse)
def get_object_document(
    document_id: UUID,
    db: Session = Depends(get_db)
):
    document = db.get(ObjectDocument, document_id)

    if document is None:
        raise HTTPException(
            status_code=404,
            detail="Object document not found"
        )

    return document


@router.put("/{document_id}", response_model=ObjectDocumentResponse)
def update_object_document(
    document_id: UUID,
    document_data: ObjectDocumentUpdate,
    db: Session = Depends(get_db)
):
    document = db.get(ObjectDocument, document_id)

    if document is None:
        raise HTTPException(
            status_code=404,
            detail="Object document not found"
        )

    object_item = db.get(Object, document_data.object_id)

    if object_item is None:
        raise HTTPException(
            status_code=404,
            detail="Object not found"
        )

    validate_processing_status(document_data.processing_status)

    document.object_id = document_data.object_id
    document.title = document_data.title
    document.file_path = document_data.file_path
    document.file_type = document_data.file_type
    document.description = document_data.description
    document.processing_status = document_data.processing_status

    db.commit()
    db.refresh(document)

    return document


@router.delete("/{document_id}", status_code=204)
def delete_object_document(
    document_id: UUID,
    db: Session = Depends(get_db)
):
    document = db.get(ObjectDocument, document_id)

    if document is None:
        raise HTTPException(
            status_code=404,
            detail="Object document not found"
        )

    db.delete(document)
    db.commit()
