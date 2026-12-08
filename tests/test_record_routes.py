

import asyncio
from unittest.mock import AsyncMock, MagicMock

from src.tenants.record_routes import (
    set_tenant_context,
    create_record,
    get_records
)
from src.tenants.record_schemas import RecordCreate


def test_set_tenant_context():
    db = MagicMock()
    db.execute = AsyncMock()

    asyncio.run(set_tenant_context(db, 1))

    db.execute.assert_awaited_once()


def test_create_record_success():
    db = MagicMock()

    db.execute = AsyncMock()
    db.flush = AsyncMock()
    db.refresh = AsyncMock()
    db.commit = AsyncMock()
    db.rollback = AsyncMock()

    user = MagicMock()
    user.tenant_id = 1

    data = RecordCreate(
        record_name="Test Record",
        description="Testing record creation"
    )

    result = asyncio.run(create_record(data, db, user))

    assert result.record_name == "Test Record"
    assert result.description == "Testing record creation"
    assert result.tenant_id == 1

    db.add.assert_called_once()
    db.flush.assert_awaited_once()
    db.refresh.assert_awaited_once()
    db.commit.assert_awaited_once()


def test_create_record_rollback_on_error():
    db = MagicMock()

    db.execute = AsyncMock()
    db.flush = AsyncMock(
        side_effect=Exception("Database error")
    )
    db.refresh = AsyncMock()
    db.commit = AsyncMock()
    db.rollback = AsyncMock()

    user = MagicMock()
    user.tenant_id = 1

    data = RecordCreate(
        record_name="Test Record",
        description="Testing rollback"
    )

    try:
        asyncio.run(create_record(data, db, user))
        assert False, "Expected database exception"
    except Exception as error:
        assert str(error) == "Database error"

    db.rollback.assert_awaited_once()
    db.commit.assert_not_awaited()


def test_get_records():
    db = MagicMock()

    db.execute = AsyncMock()

    mock_records = [
        MagicMock(
            tenant_id=1,
            record_name="Record One",
            description="First record"
        ),
        MagicMock(
            tenant_id=1,
            record_name="Record Two",
            description="Second record"
        )
    ]

    mock_result = MagicMock()
    mock_result.scalars.return_value.all.return_value = mock_records

    db.execute.side_effect = [
        None,
        mock_result
    ]

    user = MagicMock()
    user.tenant_id = 1

    result = asyncio.run(get_records(db, user))

    assert len(result) == 2
    assert result[0].record_name == "Record One"
    assert result[1].record_name == "Record Two"

    assert db.execute.await_count == 2


