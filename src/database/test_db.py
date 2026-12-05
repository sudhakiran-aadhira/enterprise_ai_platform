
import asyncio
import pytest

from src.database.connection import engine, Base
from src.database import models
from src.auth import models as auth_models
from src.tenants import record_model


@pytest.fixture
def anyio_backend():
    return "asyncio"


@pytest.mark.anyio
async def test_database():

    async with engine.begin() as connection:
        await connection.run_sync(Base.metadata.create_all)

    print("Database connected successfully!")
    print("All tables created successfully!")

    await engine.dispose()


if __name__ == "__main__":
    asyncio.run(test_database())