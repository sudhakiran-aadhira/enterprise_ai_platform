
from sqlalchemy import Column, Integer, String, ForeignKey
from src.database.connection import Base


class TenantRecord(Base):
    __tablename__ = "tenant_records"

    id = Column(Integer, primary_key=True, index=True)

    tenant_id = Column(
        Integer,
        ForeignKey("tenants.id"),
        nullable=False,
        index=True
    )

    record_name = Column(String(200), nullable=False)
    description = Column(String(500))