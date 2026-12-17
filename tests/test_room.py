
from database.models import Household, Room


def test_room_can_be_created(session):
    household = Household(name="Test Household")
    room = Room(name="Kitchen")

    household.rooms.append(room)

    session.add(household)
    session.commit()

    assert room.id is not None
    assert room.household_id == household.id


def test_room_belongs_to_household(session):
    household = Household(name="Test Household")
    room = Room(name="Kitchen")

    household.rooms.append(room)

    session.add(household)
    session.commit()

    retrieved = session.get(Room, room.id)

    assert retrieved.household.id == household.id
    assert room in household.rooms


def test_room_can_exist_without_description(session):
    household = Household(name="Test Household")
    room = Room(name="Kitchen")

    household.rooms.append(room)

    session.add(household)
    session.commit()

    assert room.description is None
