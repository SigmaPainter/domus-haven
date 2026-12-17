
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
        json={"name": "Wasmachine"}
    )

    return response.json()["id"]


def create_object(client):
    category_id = create_object_category(client)

    response = client.post(
        "/objects/",
        json={
            "category_id": category_id,
            "name": "Wasmachine"
        }
    )

    return response.json()["id"]


def create_instruction(client):
    object_id = create_object(client)

    response = client.post(
        "/instructions/",
        json={
            "object_id": object_id,
            "title": "Filter reinigen"
        }
    )

    return response.json()["id"]


def create_image(client, object_id=None, instruction_id=None):
    if object_id is None and instruction_id is None:
        object_id = create_object(client)

    response = client.post(
        "/images/",
        json={
            "object_id": object_id,
            "instruction_id": instruction_id,
            "file_path": "images/wasmachine.jpg",
            "description": "Afbeelding van de wasmachine."
        }
    )

    return response.json()["id"]


def test_create_image_for_object(client):
    object_id = create_object(client)

    response = client.post(
        "/images/",
        json={
            "object_id": object_id,
            "file_path": "images/wasmachine.jpg",
            "description": "Afbeelding van de wasmachine."
        }
    )

    assert response.status_code == 201
    assert response.json()["object_id"] == object_id
    assert response.json()["instruction_id"] is None
    assert response.json()["file_path"] == "images/wasmachine.jpg"


def test_create_image_for_instruction(client):
    instruction_id = create_instruction(client)

    response = client.post(
        "/images/",
        json={
            "instruction_id": instruction_id,
            "file_path": "images/filter.jpg",
            "description": "Afbeelding van het filter."
        }
    )

    assert response.status_code == 201
    assert response.json()["instruction_id"] == instruction_id
    assert response.json()["object_id"] is None


def test_create_image_without_parent(client):
    response = client.post(
        "/images/",
        json={
            "file_path": "images/wasmachine.jpg"
        }
    )

    assert response.status_code == 422


def test_create_image_with_both_parents(client):
    object_id = create_object(client)
    instruction_id = create_instruction(client)

    response = client.post(
        "/images/",
        json={
            "object_id": object_id,
            "instruction_id": instruction_id,
            "file_path": "images/wasmachine.jpg"
        }
    )

    assert response.status_code == 422


def test_create_image_nonexistent_object(client):
    response = client.post(
        "/images/",
        json={
            "object_id": "00000000-0000-0000-0000-000000000000",
            "file_path": "images/wasmachine.jpg"
        }
    )

    assert response.status_code == 404


def test_create_image_nonexistent_instruction(client):
    response = client.post(
        "/images/",
        json={
            "instruction_id": "00000000-0000-0000-0000-000000000000",
            "file_path": "images/filter.jpg"
        }
    )

    assert response.status_code == 404


def test_get_images(client):
    create_image(client)
    create_image(client)

    response = client.get("/images/")

    assert response.status_code == 200
    assert len(response.json()) == 2


def test_get_image(client):
    image_id = create_image(client)

    response = client.get(f"/images/{image_id}")

    assert response.status_code == 200
    assert response.json()["id"] == image_id


def test_get_nonexistent_image(client):
    response = client.get(
        "/images/00000000-0000-0000-0000-000000000000"
    )

    assert response.status_code == 404


def test_get_image_invalid_uuid(client):
    response = client.get("/images/invalid-uuid")

    assert response.status_code == 422


def test_update_image(client):
    image_id = create_image(client)
    instruction_id = create_instruction(client)

    response = client.put(
        f"/images/{image_id}",
        json={
            "instruction_id": instruction_id,
            "file_path": "images/nieuw-filter.jpg",
            "description": "Nieuwe afbeelding van het filter."
        }
    )

    assert response.status_code == 200
    assert response.json()["instruction_id"] == instruction_id
    assert response.json()["object_id"] is None
    assert response.json()["file_path"] == "images/nieuw-filter.jpg"


def test_update_image_without_parent(client):
    image_id = create_image(client)

    response = client.put(
        f"/images/{image_id}",
        json={
            "file_path": "images/nieuw.jpg"
        }
    )

    assert response.status_code == 422


def test_update_image_with_both_parents(client):
    image_id = create_image(client)
    object_id = create_object(client)
    instruction_id = create_instruction(client)

    response = client.put(
        f"/images/{image_id}",
        json={
            "object_id": object_id,
            "instruction_id": instruction_id,
            "file_path": "images/nieuw.jpg"
        }
    )

    assert response.status_code == 422


def test_update_image_nonexistent_object(client):
    image_id = create_image(client)

    response = client.put(
        f"/images/{image_id}",
        json={
            "object_id": "00000000-0000-0000-0000-000000000000",
            "file_path": "images/nieuw.jpg"
        }
    )

    assert response.status_code == 404


def test_update_nonexistent_image(client):
    object_id = create_object(client)

    response = client.put(
        "/images/00000000-0000-0000-0000-000000000000",
        json={
            "object_id": object_id,
            "file_path": "images/nieuw.jpg"
        }
    )

    assert response.status_code == 404


def test_delete_image(client):
    image_id = create_image(client)

    response = client.delete(f"/images/{image_id}")

    assert response.status_code == 204

    get_response = client.get(f"/images/{image_id}")

    assert get_response.status_code == 404


def test_delete_nonexistent_image(client):
    response = client.delete(
        "/images/00000000-0000-0000-0000-000000000000"
    )

    assert response.status_code == 404
