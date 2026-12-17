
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


def test_create_object_category(client):
    response = client.post(
        "/object-categories/",
        json={
            "name": "Wasmachine",
            "description": "Apparaten voor het wassen van kleding."
        }
    )

    assert response.status_code == 201
    assert response.json()["name"] == "Wasmachine"
    assert response.json()["description"] == "Apparaten voor het wassen van kleding."


def test_create_object_category_without_description(client):
    response = client.post(
        "/object-categories/",
        json={
            "name": "Koelkast"
        }
    )

    assert response.status_code == 201
    assert response.json()["description"] is None


def test_get_object_categories(client):
    create_object_category(client)
    create_object_category(client)

    response = client.get("/object-categories/")

    assert response.status_code == 200
    assert len(response.json()) == 2


def test_get_object_category(client):
    category_id = create_object_category(client)

    response = client.get(f"/object-categories/{category_id}")

    assert response.status_code == 200
    assert response.json()["id"] == category_id


def test_get_nonexistent_object_category(client):
    response = client.get(
        "/object-categories/00000000-0000-0000-0000-000000000000"
    )

    assert response.status_code == 404


def test_get_object_category_invalid_uuid(client):
    response = client.get("/object-categories/invalid-uuid")

    assert response.status_code == 422


def test_update_object_category(client):
    category_id = create_object_category(client)

    response = client.put(
        f"/object-categories/{category_id}",
        json={
            "name": "Koelkast",
            "description": "Apparaten voor het koelen van voedsel."
        }
    )

    assert response.status_code == 200
    assert response.json()["name"] == "Koelkast"
    assert response.json()["description"] == "Apparaten voor het koelen van voedsel."


def test_update_nonexistent_object_category(client):
    response = client.put(
        "/object-categories/00000000-0000-0000-0000-000000000000",
        json={
            "name": "Koelkast",
            "description": None
        }
    )

    assert response.status_code == 404


def test_delete_object_category(client):
    category_id = create_object_category(client)

    response = client.delete(f"/object-categories/{category_id}")

    assert response.status_code == 204

    get_response = client.get(f"/object-categories/{category_id}")

    assert get_response.status_code == 404


def test_delete_nonexistent_object_category(client):
    response = client.delete(
        "/object-categories/00000000-0000-0000-0000-000000000000"
    )

    assert response.status_code == 404
