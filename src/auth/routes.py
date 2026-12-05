
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.database.connection import get_db
from src.database.models import Tenant
from src.auth.models import User
from src.auth.schemas import UserCreate, UserLogin
from src.auth.security import (
    hash_password,
    verify_password,
    create_access_token
)

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


@router.post("/register")
async def register_user(
    data: UserCreate,
    db: AsyncSession = Depends(get_db)
):
    try:
        # Check whether username already exists
        existing = await db.execute(
            select(User).where(
                User.username == data.username
            )
        )

        if existing.scalar_one_or_none():
            raise HTTPException(
                status_code=400,
                detail="User already exists"
            )

        # Check whether tenant exists
        tenant_result = await db.execute(
            select(Tenant).where(
                Tenant.id == data.tenant_id
            )
        )

        tenant = tenant_result.scalar_one_or_none()

        if tenant is None:
            raise HTTPException(
                status_code=404,
                detail="Tenant not found. Create tenant first."
            )

        # Register user under existing tenant
        user = User(
            username=data.username,
            password=hash_password(data.password),
            tenant_id=tenant.id
        )

        db.add(user)

        await db.commit()
        await db.refresh(user)

        return {
            "message": "User registered successfully",
            "user_id": user.id,
            "username": user.username,
            "tenant_id": user.tenant_id
        }

    except HTTPException:
        raise

    except Exception:
        await db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Registration failed"
        )


@router.post("/token")
async def login(
    data: UserLogin,
    db: AsyncSession = Depends(get_db)
):
    result = await db.execute(
        select(User).where(
            User.username == data.username
        )
    )

    user = result.scalar_one_or_none()

    if not user or not verify_password(
        data.password,
        user.password
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid credentials"
        )

    token = create_access_token(
        user.username,
        user.tenant_id
    )

    return {
        "access_token": token,
        "token_type": "bearer"
    }
