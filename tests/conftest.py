import os
import pytest

os.environ["FRESH_DB"] = "sqlite://"
os.environ["FRESH_ADMIN_KEY"] = "test-only"
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.pool import StaticPool
from sqlalchemy.orm import Session
from main import app, Base
from core.database import get_db
from services.auth_service import admin, current_user


@pytest.fixture
def client():
    engine = create_engine("sqlite://", poolclass=StaticPool,
                           connect_args={"check_same_thread": False})
    Base.metadata.create_all(engine)

    def session():
        with Session(engine) as db:
            yield db

    app.dependency_overrides[get_db] = session
    with TestClient(app) as api:
        yield api
    app.dependency_overrides.clear()
    engine.dispose()


@pytest.fixture
def api(client):
    app.dependency_overrides[admin] = lambda: True
    app.dependency_overrides[current_user] = lambda: True
    return client


@pytest.fixture
def lot():
    return dict(sku="B1", name="Milk", category="Dairy", quantity=10,
                max_temperature=4, expiry_date="2099-01-01T00:00:00Z")
