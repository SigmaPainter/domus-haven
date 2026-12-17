
import uuid

import pytest
from fastapi.testclient import TestClient

from api.main import app
from database.dependencies import get_db


@pytest.fixture
def client(session):
    def override_get_db():
        yield session

    app.dependency_overrides[get_db] = override_get_db

    with TestClient(app) as test_client:
        yield test_client

    app.dependency_overrides.clear()


def create_object(client):
    household = client.post(
        "/households/",
        json={"name": "Test household"}
    ).json()

    room = client.post(
        "/rooms/",
        json={
            "household_id": household["id"],
            "name": "Living room"
        }
    ).json()

    category = client.post(
        "/object-categories/",
        json={"name": "Appliances"}
    ).json()

    object_data = client.post(
        "/objects/",
        json={
            "room_id": room["id"],
            "category_id": category["id"],
            "name": "Washing machine"
        }
    ).json()

    return object_data


def create_object_document(client):
    object_data = create_object(client)

    response = client.post(
        "/object-documents/",
        json={
            "object_id": object_data["id"],
            "title": "Washing machine manual",
            "file_path": "documents/washing-machine.pdf",
            "file_type": "pdf",
            "description": "Original user manual"
        }
    )

    return response


def test_create_object_document(client):
    response = create_object_document(client)

    assert response.status_code == 201
    assert response.json()["title"] == "Washing machine manual"
    assert response.json()["processing_status"] == "pending"


def test_create_object_document_with_missing_object(client):
    response = client.post(
        "/object-documents/",
        json={
            "object_id": str(uuid.uuid4()),
            "title": "Test manual",
            "file_path": "documents/test.pdf",
            "file_type": "pdf"
        }
    )

    assert response.status_code == 404


def test_create_object_document_without_description(client):
    object_data = create_object(client)

    response = client.post(
        "/object-documents/",
        json={
            "object_id": object_data["id"],
            "title": "Test manual",
            "file_path": "documents/test.pdf",
            "file_type": "pdf"
        }
    )

    assert response.status_code == 201
    assert response.json()["description"] is None


def test_get_object_documents(client):
    create_object_document(client)

    response = client.get("/object-documents/")

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_get_object_document(client):
    document = create_object_document(client).json()

    response = client.get(
        f"/object-documents/{document['id']}"
    )

    assert response.status_code == 200
    assert response.json()["id"] == document["id"]


def test_get_object_document_not_found(client):
    response = client.get(
        f"/object-documents/{uuid.uuid4()}"
    )

    assert response.status_code == 404


def test_get_object_document_invalid_uuid(client):
    response = client.get("/object-documents/not-a-uuid")

    assert response.status_code == 422


def test_update_object_document(client):
    document = create_object_document(client).json()

    response = client.put(
        f"/object-documents/{document['id']}",
        json={
            "object_id": document["object_id"],
            "title": "Updated washing machine manual",
            "file_path": "documents/updated-manual.pdf",
            "file_type": "pdf",
            "description": "Updated manual",
            "processing_status": "completed"
        }
    )

    assert response.status_code == 200
    assert response.json()["title"] == "Updated washing machine manual"
    assert response.json()["processing_status"] == "completed"


def test_update_object_document_processing_statuses(client):
    document = create_object_document(client).json()

    for status in ["pending", "processing", "completed", "failed"]:
        response = client.put(
            f"/object-documents/{document['id']}",
            json={
                "object_id": document["object_id"],
                "title": document["title"],
                "file_path": document["file_path"],
                "file_type": document["file_type"],
                "processing_status": status
            }
        )

        assert response.status_code == 200
        assert response.json()["processing_status"] == status


def test_update_object_document_invalid_processing_status(client):
    document = create_object_document(client).json()

    response = client.put(
        f"/object-documents/{document['id']}",
        json={
            "object_id": document["object_id"],
            "title": document["title"],
            "file_path": document["file_path"],
            "file_type": document["file_type"],
            "processing_status": "invalid"
        }
    )

    assert response.status_code == 422


def test_update_object_document_with_missing_object(client):
    document = create_object_document(client).json()

    response = client.put(
        f"/object-documents/{document['id']}",
        json={
            "object_id": str(uuid.uuid4()),
            "title": "Updated manual",
            "file_path": "documents/updated.pdf",
            "file_type": "pdf",
            "processing_status": "pending"
        }
    )

    assert response.status_code == 404


def test_update_object_document_not_found(client):
    object_data = create_object(client)

    response = client.put(
        f"/object-documents/{uuid.uuid4()}",
        json={
            "object_id": object_data["id"],
            "title": "Updated manual",
            "file_path": "documents/updated.pdf",
            "file_type": "pdf",
            "processing_status": "pending"
        }
    )

    assert response.status_code == 404


def test_delete_object_document(client):
    document = create_object_document(client).json()

    response = client.delete(
        f"/object-documents/{document['id']}"
    )

    assert response.status_code == 204

    get_response = client.get(
        f"/object-documents/{document['id']}"
    )

    assert get_response.status_code == 404


def test_delete_object_document_not_found(client):
    response = client.delete(
        f"/object-documents/{uuid.uuid4()}"
    )

    assert response.status_code == 404
