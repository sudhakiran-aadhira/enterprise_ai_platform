from pydantic import BaseModel


class UserCreate(BaseModel):
    username: str
    password: str
    tenant_id: int


class UserLogin(BaseModel):
    username: str
    password: str