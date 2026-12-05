from fastapi import APIRouter, Depends
from sqlalchemy import select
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


@router.post("/")
async def create_record(
    data: RecordCreate,
    db: AsyncSession = Depends(get_db),
    user: User = Depends(get_current_user)
):

    record = TenantRecord(
        tenant_id=user.tenant_id,
        record_name=data.record_name,
        description=data.description
    )

    db.add(record)
    await db.commit()
    await db.refresh(record)

    return record


@router.get("/")
async def get_records(
    db: AsyncSession = Depends(get_db),
    user: User = Depends(get_current_user)
):

    result = await db.execute(
        select(TenantRecord).where(
            TenantRecord.tenant_id == user.tenant_id
        )
    )

    return result.scalars().all()