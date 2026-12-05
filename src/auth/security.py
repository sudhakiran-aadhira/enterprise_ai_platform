from datetime import datetime, timedelta, timezone
from jose import jwt
from passlib.context import CryptContext

from src.config.settings import settings

pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)

ALGORITHM = "HS256"


def hash_password(password: str):
    return pwd_context.hash(password)


def verify_password(password: str, hashed_password: str):
    return pwd_context.verify(password, hashed_password)


def create_access_token(username: str, tenant_id: int):

    expire = datetime.now(timezone.utc) + timedelta(hours=1)

    payload = {
        "sub": username,
        "tenant_id": tenant_id,
        "exp": expire
    }

    return jwt.encode(
        payload,
        settings.SECRET_KEY,
        algorithm=ALGORITHM
    )