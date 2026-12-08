
from pydantic import BaseModel, ConfigDict


class RecordCreate(BaseModel):
    record_name: str
    description: str


class RecordResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    tenant_id: int
    record_name: str
    description: str