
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


def create_household(client):
    response = client.post(
        "/households/",
        json={
            "name": "Test Household"
        }
    )

    return response.json()["id"]


def create_room(client):
    household_id = create_household(client)

    response = client.post(
        "/rooms/",
        json={
            "household_id": household_id,
            "name": "Bijkeuken",
            "description": "Ruimte voor huishoudelijke apparaten."
        }
    )

    return response.json()["id"]


def create_object(client, room_id=None):
    category_id = create_object_category(client)

    response = client.post(
        "/objects/",
        json={
            "room_id": room_id,
            "category_id": category_id,
            "name": "Wasmachine",
            "description": "Wasmachine in de bijkeuken.",
            "brand": "Bosch",
            "model": "WAN2827FNL"
        }
    )

    return response.json()["id"]


def test_create_object(client):
    category_id = create_object_category(client)

    response = client.post(
        "/objects/",
        json={
            "category_id": category_id,
            "name": "Wasmachine",
            "description": "Wasmachine in de bijkeuken.",
            "brand": "Bosch",
            "model": "WAN2827FNL"
        }
    )

    assert response.status_code == 201
    assert response.json()["name"] == "Wasmachine"
    assert response.json()["room_id"] is None
    assert response.json()["category_id"] == category_id


def test_create_object_with_room(client):
    category_id = create_object_category(client)
    room_id = create_room(client)

    response = client.post(
        "/objects/",
        json={
            "room_id": room_id,
            "category_id": category_id,
            "name": "Wasmachine",
            "description": "Wasmachine in de bijkeuken.",
            "brand": "Bosch",
            "model": "WAN2827FNL"
        }
    )

    assert response.status_code == 201
    assert response.json()["room_id"] == room_id


def test_create_object_nonexistent_category(client):
    response = client.post(
        "/objects/",
        json={
            "category_id": "00000000-0000-0000-0000-000000000000",
            "name": "Wasmachine"
        }
    )

    assert response.status_code == 404


def test_create_object_nonexistent_room(client):
    category_id = create_object_category(client)

    response = client.post(
        "/objects/",
        json={
            "room_id": "00000000-0000-0000-0000-000000000000",
            "category_id": category_id,
            "name": "Wasmachine"
        }
    )

    assert response.status_code == 404


def test_get_objects(client):
    create_object(client)
    create_object(client)

    response = client.get("/objects/")

    assert response.status_code == 200
    assert len(response.json()) == 2


def test_get_object(client):
    object_id = create_object(client)

    response = client.get(f"/objects/{object_id}")

    assert response.status_code == 200
    assert response.json()["id"] == object_id


def test_get_nonexistent_object(client):
    response = client.get(
        "/objects/00000000-0000-0000-0000-000000000000"
    )

    assert response.status_code == 404


def test_get_object_invalid_uuid(client):
    response = client.get("/objects/invalid-uuid")

    assert response.status_code == 422


def test_update_object(client):
    object_id = create_object(client)
    category_id = create_object_category(client)

    response = client.put(
        f"/objects/{object_id}",
        json={
            "room_id": None,
            "category_id": category_id,
            "name": "Koelkast",
            "description": "Koelkast in de keuken.",
            "brand": "Samsung",
            "model": "RB34C600ESA"
        }
    )

    assert response.status_code == 200
    assert response.json()["name"] == "Koelkast"
    assert response.json()["brand"] == "Samsung"


def test_update_object_nonexistent_category(client):
    object_id = create_object(client)

    response = client.put(
        f"/objects/{object_id}",
        json={
            "room_id": None,
            "category_id": "00000000-0000-0000-0000-000000000000",
            "name": "Koelkast"
        }
    )

    assert response.status_code == 404


def test_update_object_nonexistent_room(client):
    object_id = create_object(client)
    category_id = create_object_category(client)

    response = client.put(
        f"/objects/{object_id}",
        json={
            "room_id": "00000000-0000-0000-0000-000000000000",
            "category_id": category_id,
            "name": "Koelkast"
        }
    )

    assert response.status_code == 404


def test_delete_object(client):
    object_id = create_object(client)

    response = client.delete(f"/objects/{object_id}")

    assert response.status_code == 204

    get_response = client.get(f"/objects/{object_id}")

    assert get_response.status_code == 404


def test_delete_nonexistent_object(client):
    response = client.delete(
        "/objects/00000000-0000-0000-0000-000000000000"
    )

    assert response.status_code == 404
