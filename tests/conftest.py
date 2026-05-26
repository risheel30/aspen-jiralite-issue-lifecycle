import pytest
from fastapi.testclient import TestClient

from jiralite import db
from jiralite.main import app


@pytest.fixture(autouse=True)
def reset_db():
    db.reset()
    yield


@pytest.fixture
def client():
    return TestClient(app)


@pytest.fixture
def auth_risheel():
    return {"Authorization": "Bearer token-risheel-uuid"}


@pytest.fixture
def auth_vaibhav():
    return {"Authorization": "Bearer token-vaibhav-uuid"}


@pytest.fixture
def auth_manthan():
    return {"Authorization": "Bearer token-manthan-uuid"}


@pytest.fixture
def auth_diya():
    return {"Authorization": "Bearer token-diya-uuid"}
