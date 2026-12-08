
from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jose import jwt, JWTError
from sqlalchemy import select, text
from sqlalchemy.ext.asyncio import AsyncSession

from src.config.settings import settings
from src.database.connection import get_db
from src.auth.models import User

bearer_scheme = HTTPBearer()


async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(bearer_scheme),
    db: AsyncSession = Depends(get_db)
):
    try:
        payload = jwt.decode(
            credentials.credentials,
            settings.SECRET_KEY,
            algorithms=["HS256"]
        )

        username = payload.get("sub")
        tenant_id = payload.get("tenant_id")

        if not username or tenant_id is None:
            raise HTTPException(
                status_code=401,
                detail="Invalid token"
            )

        tenant_id = int(tenant_id)

    except (JWTError, ValueError, TypeError):
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired token"
        )

    result = await db.execute(
        select(User).where(User.username == username)
    )

    user = result.scalar_one_or_none()

    if user is None or user.tenant_id != tenant_id:
        raise HTTPException(
            status_code=401,
            detail="User authentication failed"
        )

    # Set tenant ID for the current database transaction.
    await db.execute(
        text(
            "SELECT set_config('app.tenant_id', :tenant_id, true)"
        ),
        {"tenant_id": str(user.tenant_id)}
    )

    return user