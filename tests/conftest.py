
import pytest

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from database import models
from database.base import Base
from database.connection import DATABASE_URL


@pytest.fixture
def session():
    # Connect to the dedicated test database.
    test_engine = create_engine(
        DATABASE_URL.set(database="domushaven_test")
    )

    # Create all database tables.
    Base.metadata.create_all(test_engine)

    TestingSessionLocal = sessionmaker(
        bind=test_engine,
        autoflush=False,
        autocommit=False
    )

    # Start a transaction for the test.
    connection = test_engine.connect()
    transaction = connection.begin()

    test_session = TestingSessionLocal(
        bind=connection,
        join_transaction_mode="create_savepoint"
    )

    yield test_session

    # Roll back all changes made during the test.
    test_session.close()
    transaction.rollback()
    connection.close()

    test_engine.dispose()
