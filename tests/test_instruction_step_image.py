
from database.models import (
    ObjectCategory,
    Object,
    Instruction,
    InstructionStep,
    InstructionStepImage
)


def test_instruction_step_image_can_be_created(session):
    category = ObjectCategory(name="Appliances")
    object = Object(name="Coffee Machine", category=category)
    instruction = Instruction(title="Make coffee")

    object.instructions.append(instruction)

    step = InstructionStep(
        step_number=1,
        content="Fill the water tank"
    )

    instruction.steps.append(step)

    image = InstructionStepImage(
        file_path="instructions/water-tank.jpg",
        description="Water tank location"
    )

    step.images.append(image)

    session.add(object)
    session.commit()

    assert image.id is not None
    assert image.instruction_step_id == step.id
