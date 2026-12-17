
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


def create_instruction_step(client, instruction_id=None, step_number=1):
    if instruction_id is None:
        instruction_id = create_instruction(client)

    response = client.post(
        "/instruction-steps/",
        json={
            "instruction_id": instruction_id,
            "step_number": step_number,
            "content": "Open het klepje."
        }
    )

    return response.json()["id"]


def test_create_instruction_step(client):
    instruction_id = create_instruction(client)

    response = client.post(
        "/instruction-steps/",
        json={
            "instruction_id": instruction_id,
            "step_number": 1,
            "content": "Open het klepje.",
            "warning": "Zorg voor een opvangbak."
        }
    )

    assert response.status_code == 201
    assert response.json()["step_number"] == 1
    assert response.json()["content"] == "Open het klepje."
    assert response.json()["warning"] == "Zorg voor een opvangbak."


def test_create_instruction_step_without_warning(client):
    instruction_id = create_instruction(client)

    response = client.post(
        "/instruction-steps/",
        json={
            "instruction_id": instruction_id,
            "step_number": 1,
            "content": "Open het klepje."
        }
    )

    assert response.status_code == 201
    assert response.json()["warning"] is None


def test_create_instruction_step_nonexistent_instruction(client):
    response = client.post(
        "/instruction-steps/",
        json={
            "instruction_id": "00000000-0000-0000-0000-000000000000",
            "step_number": 1,
            "content": "Open het klepje."
        }
    )

    assert response.status_code == 404


def test_create_instruction_step_duplicate_number(client):
    instruction_id = create_instruction(client)

    create_instruction_step(
        client,
        instruction_id=instruction_id,
        step_number=1
    )

    response = client.post(
        "/instruction-steps/",
        json={
            "instruction_id": instruction_id,
            "step_number": 1,
            "content": "Tweede stap."
        }
    )

    assert response.status_code == 409


def test_create_instruction_step_same_number_different_instruction(client):
    first_instruction_id = create_instruction(client)
    second_instruction_id = create_instruction(client)

    create_instruction_step(
        client,
        instruction_id=first_instruction_id,
        step_number=1
    )

    response = client.post(
        "/instruction-steps/",
        json={
            "instruction_id": second_instruction_id,
            "step_number": 1,
            "content": "Eerste stap."
        }
    )

    assert response.status_code == 201


def test_get_instruction_steps(client):
    instruction_id = create_instruction(client)

    create_instruction_step(client, instruction_id, 1)
    create_instruction_step(client, instruction_id, 2)

    response = client.get("/instruction-steps/")

    assert response.status_code == 200
    assert len(response.json()) == 2


def test_get_instruction_step(client):
    step_id = create_instruction_step(client)

    response = client.get(f"/instruction-steps/{step_id}")

    assert response.status_code == 200
    assert response.json()["id"] == step_id


def test_get_nonexistent_instruction_step(client):
    response = client.get(
        "/instruction-steps/00000000-0000-0000-0000-000000000000"
    )

    assert response.status_code == 404


def test_get_instruction_step_invalid_uuid(client):
    response = client.get("/instruction-steps/invalid-uuid")

    assert response.status_code == 422


def test_update_instruction_step(client):
    step_id = create_instruction_step(client)
    instruction_id = create_instruction(client)

    response = client.put(
        f"/instruction-steps/{step_id}",
        json={
            "instruction_id": instruction_id,
            "step_number": 2,
            "content": "Verwijder het filter.",
            "warning": "Let op: er kan water uitlopen."
        }
    )

    assert response.status_code == 200
    assert response.json()["step_number"] == 2
    assert response.json()["content"] == "Verwijder het filter."
    assert response.json()["instruction_id"] == instruction_id


def test_update_instruction_step_duplicate_number(client):
    instruction_id = create_instruction(client)

    first_step_id = create_instruction_step(
        client,
        instruction_id,
        1
    )

    create_instruction_step(
        client,
        instruction_id,
        2
    )

    response = client.put(
        f"/instruction-steps/{first_step_id}",
        json={
            "instruction_id": instruction_id,
            "step_number": 2,
            "content": "Aangepaste stap."
        }
    )

    assert response.status_code == 409


def test_update_instruction_step_nonexistent_instruction(client):
    step_id = create_instruction_step(client)

    response = client.put(
        f"/instruction-steps/{step_id}",
        json={
            "instruction_id": "00000000-0000-0000-0000-000000000000",
            "step_number": 2,
            "content": "Aangepaste stap."
        }
    )

    assert response.status_code == 404


def test_update_nonexistent_instruction_step(client):
    instruction_id = create_instruction(client)

    response = client.put(
        "/instruction-steps/00000000-0000-0000-0000-000000000000",
        json={
            "instruction_id": instruction_id,
            "step_number": 1,
            "content": "Aangepaste stap."
        }
    )

    assert response.status_code == 404


def test_delete_instruction_step(client):
    step_id = create_instruction_step(client)

    response = client.delete(f"/instruction-steps/{step_id}")

    assert response.status_code == 204

    get_response = client.get(f"/instruction-steps/{step_id}")

    assert get_response.status_code == 404


def test_delete_nonexistent_instruction_step(client):
    response = client.delete(
        "/instruction-steps/00000000-0000-0000-0000-000000000000"
    )

    assert response.status_code == 404
