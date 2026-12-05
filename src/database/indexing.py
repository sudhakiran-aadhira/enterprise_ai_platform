
import asyncio

from sqlalchemy import text
from src.database.connection import engine


async def create_indexes():

    async with engine.begin() as connection:

        await connection.execute(text("""
            CREATE INDEX IF NOT EXISTS
            idx_users_tenant_id
            ON users(tenant_id)
        """))

        await connection.execute(text("""
            CREATE INDEX IF NOT EXISTS
            idx_tenant_records_tenant_id
            ON tenant_records(tenant_id)
        """))

        print("Database indexes created successfully!")

    await engine.dispose()


if __name__ == "__main__":
    asyncio.run(create_indexes())