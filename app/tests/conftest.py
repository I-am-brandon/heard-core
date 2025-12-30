import os
import tempfile
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.main import app
from app.db.session import Base

# IMPORTANT:
# We need to override the SAME get_db function your routes use.
# Adjust these imports to match your actual files.
from app.api.routes.lists import get_db as lists_get_db
from app.api.routes.items import get_db as items_get_db  # if items has its own get_db


@pytest.fixture(scope="session")
def test_engine():
    # Create a temp sqlite file for tests
    fd, path = tempfile.mkstemp(suffix=".db")
    os.close(fd)

    engine = create_engine(
        f"sqlite:///{path}",
        connect_args={"check_same_thread": False},
    )

    # Create tables
    Base.metadata.create_all(bind=engine)

    yield engine

    # Cleanup
    engine.dispose()
    os.remove(path)


@pytest.fixture()
def db_session(test_engine):
    TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=test_engine)
    session = TestingSessionLocal()

    try:
        yield session
    finally:
        session.close()


@pytest.fixture(autouse=True)
def override_db(db_session):
    # Override get_db dependency for ALL routes that use it
    def _override_get_db():
        try:
            yield db_session
        finally:
            pass

    app.dependency_overrides[lists_get_db] = _override_get_db
    app.dependency_overrides[items_get_db] = _override_get_db

    yield

    app.dependency_overrides.clear()


@pytest.fixture()
def client():
    return TestClient(app)
