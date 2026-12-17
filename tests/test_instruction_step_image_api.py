
import uuid
import pytest

from fastapi.testclient import TestClient

from api.main import app
from database.dependencies import get_db

from database.models import (
    Household,
    Room,
    ObjectCategory,
    Object,
    Instruction,
    InstructionStep
)
from tests.conftest import session
from fastapi.testclient import TestClient

@pytest.fixture
def client(session):
    def override_get_db():
        yield session

    app.dependency_overrides[get_db] = override_get_db

    with TestClient(app) as test_client:
        yield test_client

    app.dependency_overrides.clear()

def create_instruction_step(client):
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

    instruction = client.post(
        "/instructions/",
        json={
            "object_id": object_data["id"],
            "title": "Start washing machine"
        }
    ).json()

    step = client.post(
        "/instruction-steps/",
        json={
            "instruction_id": instruction["id"],
            "step_number": 1,
            "content": "Press the power button"
        }
    ).json()

    return step


def create_instruction_step_image(client):
    step = create_instruction_step(client)

    response = client.post(
        "/instruction-step-images/",
        json={
            "instruction_step_id": step["id"],
            "file_path": "images/power-button.jpg",
            "description": "Power button"
        }
    )

    return response


def test_create_instruction_step_image(client):
    response = create_instruction_step_image(client)

    assert response.status_code == 201
    assert response.json()["file_path"] == "images/power-button.jpg"


def test_create_instruction_step_image_without_description(client):
    step = create_instruction_step(client)

    response = client.post(
        "/instruction-step-images/",
        json={
            "instruction_step_id": step["id"],
            "file_path": "images/power-button.jpg"
        }
    )

    assert response.status_code == 201
    assert response.json()["description"] is None


def test_create_instruction_step_image_with_missing_step(client):
    response = client.post(
        "/instruction-step-images/",
        json={
            "instruction_step_id": str(uuid.uuid4()),
            "file_path": "images/power-button.jpg"
        }
    )

    assert response.status_code == 404


def test_get_instruction_step_images(client):
    create_instruction_step_image(client)

    response = client.get("/instruction-step-images/")

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_get_instruction_step_image(client):
    image = create_instruction_step_image(client).json()

    response = client.get(
        f"/instruction-step-images/{image['id']}"
    )

    assert response.status_code == 200
    assert response.json()["id"] == image["id"]


def test_get_instruction_step_image_not_found(client):
    response = client.get(
        f"/instruction-step-images/{uuid.uuid4()}"
    )

    assert response.status_code == 404


def test_get_instruction_step_image_invalid_uuid(client):
    response = client.get("/instruction-step-images/not-a-uuid")

    assert response.status_code == 422


def test_update_instruction_step_image(client):
    image = create_instruction_step_image(client).json()

    response = client.put(
        f"/instruction-step-images/{image['id']}",
        json={
            "instruction_step_id": image["instruction_step_id"],
            "file_path": "images/new-power-button.jpg",
            "description": "Updated power button"
        }
    )

    assert response.status_code == 200
    assert response.json()["file_path"] == "images/new-power-button.jpg"
    assert response.json()["description"] == "Updated power button"


def test_update_instruction_step_image_with_missing_step(client):
    image = create_instruction_step_image(client).json()

    response = client.put(
        f"/instruction-step-images/{image['id']}",
        json={
            "instruction_step_id": str(uuid.uuid4()),
            "file_path": "images/new-power-button.jpg"
        }
    )

    assert response.status_code == 404


def test_update_instruction_step_image_not_found(client):
    step = create_instruction_step(client)

    response = client.put(
        f"/instruction-step-images/{uuid.uuid4()}",
        json={
            "instruction_step_id": step["id"],
            "file_path": "images/new-power-button.jpg"
        }
    )

    assert response.status_code == 404


def test_delete_instruction_step_image(client):
    image = create_instruction_step_image(client).json()

    response = client.delete(
        f"/instruction-step-images/{image['id']}"
    )

    assert response.status_code == 204

    get_response = client.get(
        f"/instruction-step-images/{image['id']}"
    )

    assert get_response.status_code == 404


def test_delete_instruction_step_image_not_found(client):
    response = client.delete(
        f"/instruction-step-images/{uuid.uuid4()}"
    )

    assert response.status_code == 404
