
from sqlalchemy import Column, Integer, String, ForeignKey
from src.database.connection import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(100), unique=True, nullable=False)
    password = Column(String(255), nullable=False)
    tenant_id = Column(
        Integer,
        ForeignKey("tenants.id"),
        nullable=False
    )