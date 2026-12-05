from pydantic import BaseModel


class RecordCreate(BaseModel):
    record_name: str
    description: str


class RecordResponse(BaseModel):
    id: int
    tenant_id: int
    record_name: str
    description: str

    class Config:
        from_attributes = True