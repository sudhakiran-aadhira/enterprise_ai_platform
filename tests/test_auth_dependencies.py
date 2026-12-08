

import asyncio

import pytest
from jose import jwt
from fastapi import HTTPException
from fastapi.security import HTTPAuthorizationCredentials

from src.auth.dependencies import get_current_user
from src.config.settings import settings


class FakeResult:
    def __init__(self, user):
        self.user = user

    def scalar_one_or_none(self):
        return self.user


class FakeDatabase:
    def __init__(self, user):
        self.user = user
        self.execute_calls = []

    async def execute(self, query, params=None):
        self.execute_calls.append((query, params))

        if params is None:
            return FakeResult(self.user)

        return None


def create_token(username="testuser", tenant_id=1):
    payload = {
        "sub": username,
        "tenant_id": tenant_id
    }

    return jwt.encode(
        payload,
        settings.SECRET_KEY,
        algorithm="HS256"
    )


def create_credentials(token):
    return HTTPAuthorizationCredentials(
        scheme="Bearer",
        credentials=token
    )


def test_valid_token_returns_user():
    user = type(
        "User",
        (),
        {"username": "testuser", "tenant_id": 1}
    )()

    db = FakeDatabase(user)
    token = create_token()

    result = asyncio.run(
        get_current_user(
            credentials=create_credentials(token),
            db=db
        )
    )

    assert result.username == "testuser"
    assert result.tenant_id == 1
    assert len(db.execute_calls) == 2


def test_invalid_token():
    db = FakeDatabase(None)

    with pytest.raises(HTTPException) as exc:
        asyncio.run(
            get_current_user(
                credentials=create_credentials("invalid-token"),
                db=db
            )
        )

    assert exc.value.status_code == 401
    assert exc.value.detail == "Invalid or expired token"


def test_token_missing_username():
    token = jwt.encode(
        {"tenant_id": 1},
        settings.SECRET_KEY,
        algorithm="HS256"
    )

    db = FakeDatabase(None)

    with pytest.raises(HTTPException) as exc:
        asyncio.run(
            get_current_user(
                credentials=create_credentials(token),
                db=db
            )
        )

    assert exc.value.status_code == 401
    assert exc.value.detail == "Invalid token"


def test_user_not_found():
    db = FakeDatabase(None)
    token = create_token()

    with pytest.raises(HTTPException) as exc:
        asyncio.run(
            get_current_user(
                credentials=create_credentials(token),
                db=db
            )
        )

    assert exc.value.status_code == 401
    assert exc.value.detail == "User authentication failed"


def test_tenant_mismatch():
    user = type(
        "User",
        (),
        {"username": "testuser", "tenant_id": 2}
    )()

    db = FakeDatabase(user)
    token = create_token(tenant_id=1)

    with pytest.raises(HTTPException) as exc:
        asyncio.run(
            get_current_user(
                credentials=create_credentials(token),
                db=db
            )
        )

    assert exc.value.status_code == 401
    assert exc.value.detail == "User authentication failed"


def test_invalid_tenant_id_in_token():
    token = jwt.encode(
        {"sub": "testuser", "tenant_id": "invalid"},
        settings.SECRET_KEY,
        algorithm="HS256"
    )

    db = FakeDatabase(None)

    with pytest.raises(HTTPException) as exc:
        asyncio.run(
            get_current_user(
                credentials=create_credentials(token),
                db=db
            )
        )

    assert exc.value.status_code == 401
    assert exc.value.detail == "Invalid or expired token"


