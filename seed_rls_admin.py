

import asyncio
import getpass
from sqlalchemy import text
from sqlalchemy.ext.asyncio import create_async_engine
from sqlalchemy.engine import URL

async def main():
    password = getpass.getpass("Enter your PostgreSQL admin password: ")

    admin_url = URL.create(
        drivername="postgresql+asyncpg",
        username="postgres",
        password=password,
        host="localhost",
        port=5432,
        database="enterprise_ai"
    )

    engine = create_async_engine(admin_url)

    try:
        async with engine.begin() as connection:

            await connection.execute(text("""
                INSERT INTO tenants (tenant_name, tenant_code)
                VALUES ('RLS Test Organization', 'RLS_TEST')
                ON CONFLICT DO NOTHING
            """))

            await connection.execute(text("""
                INSERT INTO tenant_records
                    (tenant_id, record_name, description)
                SELECT id, 'Tenant One Record',
                       'Private record for tenant one'
                FROM tenants
                WHERE id = 1
                AND NOT EXISTS (
                    SELECT 1 FROM tenant_records
                    WHERE tenant_id = 1
                )
            """))

            await connection.execute(text("""
                INSERT INTO tenant_records
                    (tenant_id, record_name, description)
                SELECT id, 'Tenant Two Record',
                       'Private record for tenant two'
                FROM tenants
                WHERE tenant_code = 'RLS_TEST'
                AND NOT EXISTS (
                    SELECT 1 FROM tenant_records
                    WHERE tenant_id = tenants.id
                )
            """))

        print("Test data created successfully.")

    except Exception as error:
        print("Error:", error)

    finally:
        await engine.dispose()

if __name__ == "__main__":
    asyncio.run(main())

