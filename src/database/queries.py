
import asyncio

from sqlalchemy import text
from src.database.connection import engine


async def run_queries():

    async with engine.connect() as connection:

        result = await connection.execute(text("""
            SELECT id, tenant_name, tenant_code
            FROM tenants
            ORDER BY id
        """))

        print("\nTENANT DETAILS")

        for row in result:
            print(row)

        result = await connection.execute(text("""
            SELECT tenant_id, COUNT(*) AS total_records
            FROM tenant_records
            GROUP BY tenant_id
        """))

        print("\nTENANT RECORD COUNT")

        for row in result:
            print(row)

    await engine.dispose()


if __name__ == "__main__":
    asyncio.run(run_queries())