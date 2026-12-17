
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


def create_object_category(client):
    response = client.post(
        "/object-categories/",
        json={
            "name": "Wasmachine",
            "description": "Apparaten voor het wassen van kleding."
        }
    )

    return response.json()["id"]


def create_object(client):
    category_id = create_object_category(client)

    response = client.post(
        "/objects/",
        json={
            "category_id": category_id,
            "name": "Wasmachine",
            "brand": "Bosch",
            "model": "WAN2827FNL"
        }
    )

    return response.json()["id"]


def create_instruction(client):
    object_id = create_object(client)

    response = client.post(
        "/instructions/",
        json={
            "object_id": object_id,
            "title": "Filter reinigen",
            "description": "Instructie voor het reinigen van het wasmachinefilter."
        }
    )

    return response.json()["id"]


def test_create_instruction(client):
    object_id = create_object(client)

    response = client.post(
        "/instructions/",
        json={
            "object_id": object_id,
            "title": "Filter reinigen",
            "description": "Instructie voor het reinigen van het wasmachinefilter."
        }
    )

    assert response.status_code == 201
    assert response.json()["title"] == "Filter reinigen"
    assert response.json()["object_id"] == object_id
    assert response.json()["description"] == "Instructie voor het reinigen van het wasmachinefilter."


def test_create_instruction_without_description(client):
    object_id = create_object(client)

    response = client.post(
        "/instructions/",
        json={
            "object_id": object_id,
            "title": "Filter reinigen"
        }
    )

    assert response.status_code == 201
    assert response.json()["description"] is None


def test_create_instruction_nonexistent_object(client):
    response = client.post(
        "/instructions/",
        json={
            "object_id": "00000000-0000-0000-0000-000000000000",
            "title": "Filter reinigen"
        }
    )

    assert response.status_code == 404


def test_get_instructions(client):
    create_instruction(client)
    create_instruction(client)

    response = client.get("/instructions/")

    assert response.status_code == 200
    assert len(response.json()) == 2


def test_get_instruction(client):
    instruction_id = create_instruction(client)

    response = client.get(f"/instructions/{instruction_id}")

    assert response.status_code == 200
    assert response.json()["id"] == instruction_id


def test_get_nonexistent_instruction(client):
    response = client.get(
        "/instructions/00000000-0000-0000-0000-000000000000"
    )

    assert response.status_code == 404


def test_get_instruction_invalid_uuid(client):
    response = client.get("/instructions/invalid-uuid")

    assert response.status_code == 422


def test_update_instruction(client):
    instruction_id = create_instruction(client)
    object_id = create_object(client)

    response = client.put(
        f"/instructions/{instruction_id}",
        json={
            "object_id": object_id,
            "title": "Filter vervangen",
            "description": "Instructie voor het vervangen van het filter."
        }
    )

    assert response.status_code == 200
    assert response.json()["title"] == "Filter vervangen"
    assert response.json()["object_id"] == object_id


def test_update_instruction_nonexistent_object(client):
    instruction_id = create_instruction(client)

    response = client.put(
        f"/instructions/{instruction_id}",
        json={
            "object_id": "00000000-0000-0000-0000-000000000000",
            "title": "Filter vervangen"
        }
    )

    assert response.status_code == 404


def test_update_nonexistent_instruction(client):
    object_id = create_object(client)

    response = client.put(
        "/instructions/00000000-0000-0000-0000-000000000000",
        json={
            "object_id": object_id,
            "title": "Filter vervangen"
        }
    )

    assert response.status_code == 404


def test_delete_instruction(client):
    instruction_id = create_instruction(client)

    response = client.delete(f"/instructions/{instruction_id}")

    assert response.status_code == 204

    get_response = client.get(f"/instructions/{instruction_id}")

    assert get_response.status_code == 404


def test_delete_nonexistent_instruction(client):
    response = client.delete(
        "/instructions/00000000-0000-0000-0000-000000000000"
    )

    assert response.status_code == 404
