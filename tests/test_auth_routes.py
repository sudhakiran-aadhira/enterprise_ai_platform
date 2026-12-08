


from types import SimpleNamespace

import pytest
from fastapi.testclient import TestClient

from src.main import app
from src.database.connection import get_db
from src.auth import routes


class FakeResult:
    def __init__(self, value):
        self.value = value

    def scalar_one_or_none(self):
        return self.value


class FakeDatabase:
    def __init__(self, results=None, error=None):
        self.results = list(results or [])
        self.error = error
        self.added_user = None
        self.committed = False
        self.rolled_back = False

    async def execute(self, query):
        if self.error:
            raise self.error
        return FakeResult(self.results.pop(0))

    def add(self, user):
        self.added_user = user
        user.id = 101

    async def commit(self):
        self.committed = True

    async def refresh(self, user):
        pass

    async def rollback(self):
        self.rolled_back = True


@pytest.fixture
def client():
    database = FakeDatabase()

    async def override_get_db():
        yield database

    app.dependency_overrides[get_db] = override_get_db

    with TestClient(app) as test_client:
        yield test_client, database

    app.dependency_overrides.clear()


def test_register_user_success(client, monkeypatch):
    test_client, db = client

    monkeypatch.setattr(routes, "hash_password", lambda password: "hashed_password")

    db.results = [
        None,
        SimpleNamespace(id=1)
    ]

    response = test_client.post(
        "/auth/register",
        json={
            "username": "testuser",
            "password": "testpassword",
            "tenant_id": 1
        }
    )

    assert response.status_code == 200
    assert response.json()["message"] == "User registered successfully"
    assert response.json()["username"] == "testuser"
    assert response.json()["tenant_id"] == 1
    assert db.committed is True


def test_register_duplicate_user(client):
    test_client, db = client
    db.results = [SimpleNamespace(id=10)]

    response = test_client.post(
        "/auth/register",
        json={
            "username": "existinguser",
            "password": "testpassword",
            "tenant_id": 1
        }
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "User already exists"


def test_register_missing_tenant(client):
    test_client, db = client
    db.results = [None, None]

    response = test_client.post(
        "/auth/register",
        json={
            "username": "newuser",
            "password": "testpassword",
            "tenant_id": 999
        }
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Tenant not found. Create tenant first."


def test_register_database_error(client):
    test_client, db = client
    db.error = RuntimeError("Database unavailable")

    response = test_client.post(
        "/auth/register",
        json={
            "username": "newuser",
            "password": "testpassword",
            "tenant_id": 1
        }
    )

    assert response.status_code == 500
    assert response.json()["detail"] == "Registration failed"
    assert db.rolled_back is True


def test_login_success(client, monkeypatch):
    test_client, db = client

    user = SimpleNamespace(
        id=1,
        username="testuser",
        password="hashed_password",
        tenant_id=1
    )
    db.results = [user]

    monkeypatch.setattr(routes, "verify_password", lambda password, hashed: True)
    monkeypatch.setattr(routes, "create_access_token", lambda username, tenant_id: "test-token")

    response = test_client.post(
        "/auth/token",
        json={
            "username": "testuser",
            "password": "testpassword"
        }
    )

    assert response.status_code == 200
    assert response.json()["access_token"] == "test-token"
    assert response.json()["token_type"] == "bearer"


def test_login_invalid_credentials(client, monkeypatch):
    test_client, db = client

    user = SimpleNamespace(
        username="testuser",
        password="hashed_password",
        tenant_id=1
    )
    db.results = [user]

    monkeypatch.setattr(routes, "verify_password", lambda password, hashed: False)

    response = test_client.post(
        "/auth/token",
        json={
            "username": "testuser",
            "password": "wrongpassword"
        }
    )

    assert response.status_code == 401
    assert response.json()["detail"] == "Invalid credentials"