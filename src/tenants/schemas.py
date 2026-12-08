
from pydantic import BaseModel, ConfigDict


class TenantCreate(BaseModel):
    tenant_name: str
    tenant_code: str


class TenantResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    tenant_name: str
    tenant_code: str