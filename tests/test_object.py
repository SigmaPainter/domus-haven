
from database.models import Household, Room, ObjectCategory, Object


def test_object_can_be_created(session):
    household = Household(name="Test Household")
    room = Room(name="Kitchen")
    category = ObjectCategory(name="Appliances")

    household.rooms.append(room)

    object = Object(
        name="Coffee Machine",
        brand="Philips",
        model="Series 3200"
    )

    room.objects.append(object)
    category.objects.append(object)

    session.add_all([household, category])
    session.commit()

    assert object.id is not None
    assert object.room_id == room.id
    assert object.category_id == category.id


def test_object_can_exist_without_room(session):
    category = ObjectCategory(name="Appliances")

    object = Object(
        name="Vacuum Cleaner",
        category=category
    )

    session.add(object)
    session.commit()

    assert object.room_id is None
    assert object.category_id == category.id


def test_object_belongs_to_category(session):
    category = ObjectCategory(name="Appliances")
    object = Object(
        name="Coffee Machine",
        category=category
    )

    session.add(object)
    session.commit()

    assert object.category.name == "Appliances"
    assert object in category.objects
