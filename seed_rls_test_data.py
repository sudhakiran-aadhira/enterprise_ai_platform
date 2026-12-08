

import asyncio
from sqlalchemy import text
from src.database.connection import engine

async def main():
    async with engine.begin() as connection:

        # Create a second test tenant
        await connection.execute(text("""
            INSERT INTO tenants (tenant_name, tenant_code)
            VALUES ('RLS Test Organization', 'RLS_TEST')
            ON CONFLICT DO NOTHING
        """))

        # Add one record for each tenant
        await connection.execute(text("""
            INSERT INTO tenant_records
                (tenant_id, record_name, description)
            SELECT id, 'Tenant One Record', 'Private record for tenant one'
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
            SELECT id, 'Tenant Two Record', 'Private record for tenant two'
            FROM tenants
            WHERE tenant_code = 'RLS_TEST'
            AND NOT EXISTS (
                SELECT 1 FROM tenant_records
                WHERE tenant_id = tenants.id
            )
        """))

    print("Test data created successfully.")
    await engine.dispose()

if __name__ == "__main__":
    asyncio.run(main())