
from database.connection import SessionLocal
from database.models import Household, User, Room


with SessionLocal() as session:

    # Create a household.
    household = Household(
        name="DomusHaven Test"
    )

    # Add users to the household.
    household.users.append(
        User(
            name="Test User",
            email="test@domushaven.nl"
        )
    )

    # Add rooms to the household.
    household.rooms.append(
        Room(
            name="Kitchen",
            description="The kitchen"
        )
    )

    # Save the household and its related records.
    session.add(household)
    session.commit()

    # Retrieve the household with its relationships.
    print(f"Household: {household.name}")

    for user in household.users:
        print(f"User: {user.name} ({user.email})")

    for room in household.rooms:
        print(f"Room: {room.name}")
