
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


def test_create_household(client):
    response = client.post(
        "/households/",
        json={"name": "Test Household"}
    )

    assert response.status_code == 201
    assert response.json()["name"] == "Test Household"
    assert "id" in response.json()
    assert "created_at" in response.json()


def test_get_households(client):
    client.post(
        "/households/",
        json={"name": "Test Household"}
    )

    response = client.get("/households/")

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["name"] == "Test Household"


def test_get_household(client):
    create_response = client.post(
        "/households/",
        json={"name": "Test Household"}
    )

    household_id = create_response.json()["id"]

    response = client.get(f"/households/{household_id}")

    assert response.status_code == 200
    assert response.json()["id"] == household_id
    assert response.json()["name"] == "Test Household"

def test_get_nonexistent_household(client):
    response = client.get(
        "/households/00000000-0000-0000-0000-000000000000"
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Household not found"


def test_get_household_invalid_uuid(client):
    response = client.get("/households/not-a-uuid")

    assert response.status_code == 422

def test_update_household(client):
    create_response = client.post(
        "/households/",
        json={"name": "Old Name"}
    )

    household_id = create_response.json()["id"]

    response = client.put(
        f"/households/{household_id}",
        json={"name": "New Name"}
    )

    assert response.status_code == 200
    assert response.json()["name"] == "New Name"


def test_delete_household(client):
    create_response = client.post(
        "/households/",
        json={"name": "Test Household"}
    )

    household_id = create_response.json()["id"]

    response = client.delete(f"/households/{household_id}")

    assert response.status_code == 204

    get_response = client.get(f"/households/{household_id}")

    assert get_response.status_code == 404
