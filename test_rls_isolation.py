

import asyncio
from sqlalchemy import text
from src.database.connection import engine

async def main():
    async with engine.connect() as connection:

        async with connection.begin():

            user = await connection.execute(
                text("SELECT current_user")
            )
            print("Database user:", user.scalar())

            result = await connection.execute(text("""
                SELECT tenant_id, record_name
                FROM tenant_records
            """))
            print("Without tenant context:", result.fetchall())

            await connection.execute(
                text("SELECT set_config('app.tenant_id', '1', true)")
            )
            result = await connection.execute(text("""
                SELECT tenant_id, record_name
                FROM tenant_records
            """))
            print("Tenant 1 records:", result.fetchall())

            await connection.execute(
                text("SELECT set_config('app.tenant_id', '2', true)")
            )
            result = await connection.execute(text("""
                SELECT tenant_id, record_name
                FROM tenant_records
            """))
            print("Tenant 2 records:", result.fetchall())

    await engine.dispose()

if __name__ == "__main__":
    asyncio.run(main())

