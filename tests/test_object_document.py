
import pytest

from sqlalchemy.exc import IntegrityError

from database.models import ObjectCategory, Object, ObjectDocument


def test_object_document_can_be_created(session):
    category = ObjectCategory(name="Appliances")
    object = Object(name="Coffee Machine", category=category)

    document = ObjectDocument(
        title="Philips Manual",
        file_path="manuals/philips-3200.pdf",
        file_type="pdf"
    )

    object.documents.append(document)

    session.add(object)
    session.commit()

    assert document.id is not None
    assert document.object_id == object.id
    assert document.processing_status == "pending"


def test_object_document_can_have_completed_status(session):
    category = ObjectCategory(name="Appliances")
    object = Object(name="Coffee Machine", category=category)

    document = ObjectDocument(
        title="Philips Manual",
        file_path="manuals/philips-3200.pdf",
        file_type="pdf",
        processing_status="completed"
    )

    object.documents.append(document)

    session.add(object)
    session.commit()

    assert document.processing_status == "completed"


def test_object_document_rejects_invalid_processing_status(session):
    category = ObjectCategory(name="Appliances")
    object = Object(name="Coffee Machine", category=category)

    document = ObjectDocument(
        title="Philips Manual",
        file_path="manuals/philips-3200.pdf",
        file_type="pdf",
        processing_status="invalid"
    )

    object.documents.append(document)

    session.add(object)

    with pytest.raises(IntegrityError):
        session.flush()

    session.rollback()
