
import pytest

from fastapi.testclient import TestClient

from api.main import app
from database.dependencies import get_db


@pytest.fixture
def client(session):
    # Use the test database instead of the development database.
    def override_get_db():
        yield session

    app.dependency_overrides[get_db] = override_get_db

    with TestClient(app) as test_client:
        yield test_client

    # Restore the original database dependency.
    app.dependency_overrides.clear()


def test_create_room(client):
    household_response = client.post(
        "/households/",
        json={"name": "Test Household"}
    )

    household_id = household_response.json()["id"]

    response = client.post(
        "/rooms/",
        json={
            "household_id": household_id,
            "name": "Living Room",
            "description": "Main living area."
        }
    )

    assert response.status_code == 201
    assert response.json()["name"] == "Living Room"
    assert response.json()["household_id"] == household_id


def test_create_room_nonexistent_household(client):
    response = client.post(
        "/rooms/",
        json={
            "household_id": "00000000-0000-0000-0000-000000000000",
            "name": "Living Room"
        }
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Household not found"


def test_get_rooms(client):
    household_response = client.post(
        "/households/",
        json={"name": "Test Household"}
    )

    household_id = household_response.json()["id"]

    client.post(
        "/rooms/",
        json={
            "household_id": household_id,
            "name": "Living Room"
        }
    )

    response = client.get("/rooms/")

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["name"] == "Living Room"


def test_get_room(client):
    household_response = client.post(
        "/households/",
        json={"name": "Test Household"}
    )

    household_id = household_response.json()["id"]

    create_response = client.post(
        "/rooms/",
        json={
            "household_id": household_id,
            "name": "Living Room"
        }
    )

    room_id = create_response.json()["id"]

    response = client.get(f"/rooms/{room_id}")

    assert response.status_code == 200
    assert response.json()["id"] == room_id
    assert response.json()["name"] == "Living Room"


def test_get_nonexistent_room(client):
    response = client.get(
        "/rooms/00000000-0000-0000-0000-000000000000"
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Room not found"


def test_get_room_invalid_uuid(client):
    response = client.get("/rooms/not-a-uuid")

    assert response.status_code == 422


def test_update_room(client):
    household_response = client.post(
        "/households/",
        json={"name": "Test Household"}
    )

    household_id = household_response.json()["id"]

    create_response = client.post(
        "/rooms/",
        json={
            "household_id": household_id,
            "name": "Old Name"
        }
    )

    room_id = create_response.json()["id"]

    response = client.put(
        f"/rooms/{room_id}",
        json={
            "name": "New Name",
            "description": "Updated description."
        }
    )

    assert response.status_code == 200
    assert response.json()["name"] == "New Name"
    assert response.json()["description"] == "Updated description."


def test_delete_room(client):
    household_response = client.post(
        "/households/",
        json={"name": "Test Household"}
    )

    household_id = household_response.json()["id"]

    create_response = client.post(
        "/rooms/",
        json={
            "household_id": household_id,
            "name": "Living Room"
        }
    )

    room_id = create_response.json()["id"]

    response = client.delete(f"/rooms/{room_id}")

    assert response.status_code == 204

    get_response = client.get(f"/rooms/{room_id}")

    assert get_response.status_code == 404
