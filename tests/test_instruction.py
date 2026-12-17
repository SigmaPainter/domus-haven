
from database.models import Household, ObjectCategory, Object, Instruction


def test_instruction_can_be_created(session):
    category = ObjectCategory(name="Appliances")
    object = Object(
        name="Coffee Machine",
        category=category
    )

    instruction = Instruction(
        title="Make coffee",
        description="How to make a cup of coffee"
    )

    object.instructions.append(instruction)

    session.add(object)
    session.commit()

    assert instruction.id is not None
    assert instruction.object_id == object.id
    assert instruction.created_at is not None
    assert instruction.updated_at is not None


def test_object_can_have_multiple_instructions(session):
    category = ObjectCategory(name="Appliances")
    object = Object(
        name="Coffee Machine",
        category=category
    )

    object.instructions.extend([
        Instruction(title="Make coffee"),
        Instruction(title="Clean machine")
    ])

    session.add(object)
    session.commit()

    assert len(object.instructions) == 2


def test_instruction_can_have_multiple_steps(session):
    category = ObjectCategory(name="Appliances")
    object = Object(
        name="Coffee Machine",
        category=category
    )

    instruction = Instruction(title="Make coffee")
    object.instructions.append(instruction)

    session.add(object)
    session.commit()

    assert instruction.steps == []
