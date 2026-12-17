
from database.models import Household, User


def test_user_can_be_created(session):
    household = Household(name="Test Household")

    user = User(
        name="Test User",
        email="test@domushaven.nl"
    )

    household.users.append(user)

    session.add(household)
    session.commit()

    assert user.id is not None
    assert user.household_id == household.id
    assert user.created_at is not None


def test_user_belongs_to_household(session):
    household = Household(name="Test Household")

    user = User(
        name="Test User",
        email="test@domushaven.nl"
    )

    household.users.append(user)

    session.add(household)
    session.commit()

    retrieved = session.get(User, user.id)

    assert retrieved.household.id == household.id
    assert user in household.users
