


import asyncio
from unittest.mock import AsyncMock, MagicMock

from src.tenants.service import create_tenant, get_tenants
from src.tenants.schemas import TenantCreate


def test_create_new_tenant():
    db = MagicMock()
    db.execute = AsyncMock()
    db.commit = AsyncMock()
    db.refresh = AsyncMock()

    result = MagicMock()
    result.scalar_one_or_none.return_value = None
    db.execute.return_value = result

    data = TenantCreate(
        tenant_name="Test Company",
        tenant_code="TEST001"
    )

    tenant = asyncio.run(create_tenant(data, db))

    assert tenant.tenant_name == "Test Company"
    assert tenant.tenant_code == "TEST001"
    db.add.assert_called_once()
    db.commit.assert_awaited_once()
    db.refresh.assert_awaited_once()


def test_create_existing_tenant():
    db = MagicMock()
    db.execute = AsyncMock()
    db.commit = AsyncMock()

    existing_tenant = MagicMock()
    existing_tenant.tenant_name = "Existing Company"
    existing_tenant.tenant_code = "EXIST001"

    result = MagicMock()
    result.scalar_one_or_none.return_value = existing_tenant
    db.execute.return_value = result

    data = TenantCreate(
        tenant_name="Existing Company",
        tenant_code="EXIST001"
    )

    tenant = asyncio.run(create_tenant(data, db))

    assert tenant is existing_tenant
    db.add.assert_not_called()
    db.commit.assert_not_awaited()


def test_get_all_tenants():
    db = MagicMock()
    db.execute = AsyncMock()

    tenants = [
        MagicMock(tenant_name="Company One"),
        MagicMock(tenant_name="Company Two")
    ]

    result = MagicMock()
    result.scalars.return_value.all.return_value = tenants
    db.execute.return_value = result

    response = asyncio.run(get_tenants(db))

    assert len(response) == 2
    assert response == tenants


def test_get_empty_tenants():
    db = MagicMock()
    db.execute = AsyncMock()

    result = MagicMock()
    result.scalars.return_value.all.return_value = []
    db.execute.return_value = result

    response = asyncio.run(get_tenants(db))

    assert response == []

