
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


def create_household(client):
    response = client.post(
        "/households/",
        json={"name": "Test Household"}
    )

    return response.json()["id"]


def test_create_user(client):
    household_id = create_household(client)

    response = client.post(
        "/users/",
        json={
            "household_id": household_id,
            "name": "Test User",
            "email": "test@example.com"
        }
    )

    assert response.status_code == 201
    assert response.json()["name"] == "Test User"
    assert response.json()["email"] == "test@example.com"
    assert response.json()["household_id"] == household_id
    assert "id" in response.json()
    assert "created_at" in response.json()


def test_create_user_nonexistent_household(client):
    response = client.post(
        "/users/",
        json={
            "household_id": "00000000-0000-0000-0000-000000000000",
            "name": "Test User",
            "email": "test@example.com"
        }
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Household not found"


def test_get_users(client):
    household_id = create_household(client)

    client.post(
        "/users/",
        json={
            "household_id": household_id,
            "name": "Test User",
            "email": "test@example.com"
        }
    )

    response = client.get("/users/")

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["name"] == "Test User"


def test_get_user(client):
    household_id = create_household(client)

    create_response = client.post(
        "/users/",
        json={
            "household_id": household_id,
            "name": "Test User",
            "email": "test@example.com"
        }
    )

    user_id = create_response.json()["id"]

    response = client.get(f"/users/{user_id}")

    assert response.status_code == 200
    assert response.json()["id"] == user_id
    assert response.json()["name"] == "Test User"


def test_get_nonexistent_user(client):
    response = client.get(
        "/users/00000000-0000-0000-0000-000000000000"
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "User not found"


def test_get_user_invalid_uuid(client):
    response = client.get("/users/not-a-uuid")

    assert response.status_code == 422


def test_update_user(client):
    household_id = create_household(client)

    create_response = client.post(
        "/users/",
        json={
            "household_id": household_id,
            "name": "Old Name",
            "email": "old@example.com"
        }
    )

    user_id = create_response.json()["id"]

    response = client.put(
        f"/users/{user_id}",
        json={
            "household_id": household_id,
            "name": "New Name",
            "email": "new@example.com"
        }
    )

    assert response.status_code == 200
    assert response.json()["name"] == "New Name"
    assert response.json()["email"] == "new@example.com"


def test_update_user_nonexistent_household(client):
    household_id = create_household(client)

    create_response = client.post(
        "/users/",
        json={
            "household_id": household_id,
            "name": "Test User",
            "email": "test@example.com"
        }
    )

    user_id = create_response.json()["id"]

    response = client.put(
        f"/users/{user_id}",
        json={
            "household_id": "00000000-0000-0000-0000-000000000000",
            "name": "Updated User",
            "email": "updated@example.com"
        }
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Household not found"


def test_delete_user(client):
    household_id = create_household(client)

    create_response = client.post(
        "/users/",
        json={
            "household_id": household_id,
            "name": "Test User",
            "email": "test@example.com"
        }
    )

    user_id = create_response.json()["id"]

    response = client.delete(f"/users/{user_id}")

    assert response.status_code == 204

    get_response = client.get(f"/users/{user_id}")

    assert get_response.status_code == 404
