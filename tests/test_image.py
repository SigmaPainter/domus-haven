
import pytest

from sqlalchemy.exc import IntegrityError

from database.models import (
    ObjectCategory,
    Object,
    Instruction,
    Image
)


def test_image_can_belong_to_object(session):
    category = ObjectCategory(name="Appliances")
    object = Object(name="Coffee Machine", category=category)

    image = Image(
        file_path="objects/coffee-machine.jpg",
        description="Front view"
    )

    object.images.append(image)

    session.add(object)
    session.commit()

    assert image.id is not None
    assert image.object_id == object.id
    assert image.instruction_id is None


def test_image_can_belong_to_instruction(session):
    category = ObjectCategory(name="Appliances")
    object = Object(name="Coffee Machine", category=category)

    instruction = Instruction(title="Make coffee")
    object.instructions.append(instruction)

    image = Image(
        file_path="instructions/coffee-machine.jpg",
        description="Control panel"
    )

    instruction.images.append(image)

    session.add(object)
    session.commit()

    assert image.id is not None
    assert image.object_id is None
    assert image.instruction_id == instruction.id


def test_image_cannot_exist_without_parent(session):
    image = Image(
        file_path="images/orphan.jpg"
    )

    session.add(image)

    with pytest.raises(IntegrityError):
        session.flush()

    session.rollback()


def test_image_cannot_belong_to_both_parents(session):
    category = ObjectCategory(name="Appliances")
    object = Object(name="Coffee Machine", category=category)

    instruction = Instruction(title="Make coffee")
    object.instructions.append(instruction)

    image = Image(
        file_path="images/invalid.jpg",
        object=object,
        instruction=instruction
    )

    session.add(image)

    with pytest.raises(IntegrityError):
        session.flush()

    session.rollback()
