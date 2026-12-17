
from database.models import ObjectCategory


def test_object_category_can_be_created(session):
    category = ObjectCategory(
        name="Kitchen Appliances",
        description="Appliances used in the kitchen"
    )

    session.add(category)
    session.commit()

    assert category.id is not None
    assert category.name == "Kitchen Appliances"


def test_object_category_can_exist_without_description(session):
    category = ObjectCategory(name="Appliances")

    session.add(category)
    session.commit()

    assert category.description is None
