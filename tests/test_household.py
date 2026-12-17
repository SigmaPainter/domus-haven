
from database.models import Household


def test_household_can_be_created(session):
    household = Household(name="Test Household")

    session.add(household)
    session.commit()

    assert household.id is not None
    assert household.name == "Test Household"
    assert household.created_at is not None


def test_household_can_be_retrieved(session):
    household = Household(name="Test Household")

    session.add(household)
    session.commit()

    retrieved = session.get(Household, household.id)

    assert retrieved is not None
    assert retrieved.name == "Test Household"


def test_household_can_be_updated(session):
    household = Household(name="Test Household")

    session.add(household)
    session.commit()

    household.name = "Updated Household"
    session.commit()

    retrieved = session.get(Household, household.id)

    assert retrieved.name == "Updated Household"


def test_household_can_be_deleted(session):
    household = Household(name="Test Household")

    session.add(household)
    session.commit()

    household_id = household.id

    session.delete(household)
    session.commit()

    assert session.get(Household, household_id) is None
