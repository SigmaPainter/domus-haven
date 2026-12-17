
import pytest

from sqlalchemy.exc import IntegrityError

from database.models import ObjectCategory, Object, Instruction, InstructionStep


def test_instruction_step_can_be_created(session):
    category = ObjectCategory(name="Appliances")
    object = Object(name="Coffee Machine", category=category)
    instruction = Instruction(title="Make coffee")

    object.instructions.append(instruction)

    step = InstructionStep(
        step_number=1,
        content="Fill the water tank"
    )

    instruction.steps.append(step)

    session.add(object)
    session.commit()

    assert step.id is not None
    assert step.instruction_id == instruction.id


def test_instruction_steps_must_have_unique_step_numbers(session):
    category = ObjectCategory(name="Appliances")
    object = Object(name="Coffee Machine", category=category)
    instruction = Instruction(title="Make coffee")

    object.instructions.append(instruction)

    instruction.steps.extend([
        InstructionStep(step_number=1, content="First step"),
        InstructionStep(step_number=1, content="Duplicate step")
    ])

    session.add(object)

    with pytest.raises(IntegrityError):
        session.flush()

    session.rollback()
