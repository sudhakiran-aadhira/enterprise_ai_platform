


import asyncio
from sqlalchemy import text
from src.database.connection import engine

async def main():
    async with engine.connect() as connection:
        tenants = await connection.execute(
            text("SELECT id, tenant_name FROM tenants")
        )
        print("Tenants:", tenants.fetchall())

        records = await connection.execute(
            text("SELECT id, tenant_id, record_name FROM tenant_records")
        )
        print("Records:", records.fetchall())

    await engine.dispose()

if __name__ == "__main__":
    asyncio.run(main())

