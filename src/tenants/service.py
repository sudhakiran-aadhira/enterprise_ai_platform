from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.database.models import Tenant
from src.tenants.schemas import TenantCreate


async def create_tenant(
    data: TenantCreate,
    db: AsyncSession
):
    result = await db.execute(
        select(Tenant).where(
            Tenant.tenant_code == data.tenant_code
        )
    )

    existing = result.scalar_one_or_none()

    if existing:
        return existing

    tenant = Tenant(
        tenant_name=data.tenant_name,
        tenant_code=data.tenant_code
    )

    db.add(tenant)

    await db.commit()
    await db.refresh(tenant)

    return tenant


async def get_tenants(db: AsyncSession):
    result = await db.execute(
        select(Tenant)
    )

    return result.scalars().all()