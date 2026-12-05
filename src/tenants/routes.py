from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from src.database.connection import get_db
from src.tenants.schemas import TenantCreate
from src.tenants.service import create_tenant, get_tenants

router = APIRouter(
    prefix="/tenants",
    tags=["Tenants"]
)


@router.post("/")
async def register_tenant(
    data: TenantCreate,
    db: AsyncSession = Depends(get_db)
):
    return await create_tenant(data, db)


@router.get("/")
async def list_tenants(
    db: AsyncSession = Depends(get_db)
):
    return await get_tenants(db)