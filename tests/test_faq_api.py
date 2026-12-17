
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


def create_faq(client):
    object_data = create_object(client)

    response = client.post(
        "/faqs/",
        json={
            "object_id": object_data["id"],
            "question": "How do I start the washing machine?",
            "answer": "Press the power button."
        }
    )

    return response


def test_create_faq(client):
    response = create_faq(client)

    assert response.status_code == 201
    assert response.json()["question"] == "How do I start the washing machine?"
    assert response.json()["answer"] == "Press the power button."


def test_create_faq_with_missing_object(client):
    response = client.post(
        "/faqs/",
        json={
            "object_id": str(uuid.uuid4()),
            "question": "Test question",
            "answer": "Test answer"
        }
    )

    assert response.status_code == 404


def test_get_faqs(client):
    create_faq(client)

    response = client.get("/faqs/")

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_get_faq(client):
    faq = create_faq(client).json()

    response = client.get(f"/faqs/{faq['id']}")

    assert response.status_code == 200
    assert response.json()["id"] == faq["id"]


def test_get_faq_not_found(client):
    response = client.get(f"/faqs/{uuid.uuid4()}")

    assert response.status_code == 404


def test_get_faq_invalid_uuid(client):
    response = client.get("/faqs/not-a-uuid")

    assert response.status_code == 422


def test_update_faq(client):
    faq = create_faq(client).json()

    response = client.put(
        f"/faqs/{faq['id']}",
        json={
            "object_id": faq["object_id"],
            "question": "How do I stop the washing machine?",
            "answer": "Press the power button again."
        }
    )

    assert response.status_code == 200
    assert response.json()["question"] == "How do I stop the washing machine?"
    assert response.json()["answer"] == "Press the power button again."


def test_update_faq_with_missing_object(client):
    faq = create_faq(client).json()

    response = client.put(
        f"/faqs/{faq['id']}",
        json={
            "object_id": str(uuid.uuid4()),
            "question": "Updated question",
            "answer": "Updated answer"
        }
    )

    assert response.status_code == 404


def test_update_faq_not_found(client):
    object_data = create_object(client)

    response = client.put(
        f"/faqs/{uuid.uuid4()}",
        json={
            "object_id": object_data["id"],
            "question": "Updated question",
            "answer": "Updated answer"
        }
    )

    assert response.status_code == 404


def test_delete_faq(client):
    faq = create_faq(client).json()

    response = client.delete(f"/faqs/{faq['id']}")

    assert response.status_code == 204

    get_response = client.get(f"/faqs/{faq['id']}")

    assert get_response.status_code == 404


def test_delete_faq_not_found(client):
    response = client.delete(f"/faqs/{uuid.uuid4()}")

    assert response.status_code == 404


def test_multiple_faqs_for_same_object(client):
    object_data = create_object(client)

    first_response = client.post(
        "/faqs/",
        json={
            "object_id": object_data["id"],
            "question": "How do I start it?",
            "answer": "Press the power button."
        }
    )

    second_response = client.post(
        "/faqs/",
        json={
            "object_id": object_data["id"],
            "question": "How do I stop it?",
            "answer": "Press the power button again."
        }
    )

    assert first_response.status_code == 201
    assert second_response.status_code == 201

    response = client.get("/faqs/")

    assert response.status_code == 200
    assert len(response.json()) == 2
