

from fastapi import APIRouter, Depends
from sqlalchemy import select, text
from sqlalchemy.ext.asyncio import AsyncSession

from src.database.connection import get_db
from src.auth.dependencies import get_current_user
from src.auth.models import User
from src.tenants.record_model import TenantRecord
from src.tenants.record_schemas import RecordCreate


router = APIRouter(
    prefix="/records",
    tags=["Tenant Records"]
)


async def set_tenant_context(db: AsyncSession, tenant_id: int):
    await db.execute(
        text("SELECT set_config('app.tenant_id', :tenant_id, true)"),
        {"tenant_id": str(tenant_id)}
    )


@router.post("/")
async def create_record(
    data: RecordCreate,
    db: AsyncSession = Depends(get_db),
    user: User = Depends(get_current_user)
):
    await set_tenant_context(db, user.tenant_id)

    record = TenantRecord(
        tenant_id=user.tenant_id,
        record_name=data.record_name,
        description=data.description
    )

    try:
        db.add(record)
        await db.flush()
        await db.refresh(record)
        await db.commit()
    except Exception:
        await db.rollback()
        raise

    return record


@router.get("/")
async def get_records(
    db: AsyncSession = Depends(get_db),
    user: User = Depends(get_current_user)
):
    await set_tenant_context(db, user.tenant_id)

    result = await db.execute(
        select(TenantRecord).where(
            TenantRecord.tenant_id == user.tenant_id
        )
    )

    return result.scalars().all()