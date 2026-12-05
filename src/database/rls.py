import asyncio

from sqlalchemy import text
from src.database.connection import engine


async def enable_rls():

    async with engine.begin() as connection:

        await connection.execute(text("""
            ALTER TABLE tenant_records
            ENABLE ROW LEVEL SECURITY
        """))

        await connection.execute(text("""
            ALTER TABLE tenant_records
            FORCE ROW LEVEL SECURITY
        """))

        await connection.execute(text("""
            DROP POLICY IF EXISTS tenant_isolation
            ON tenant_records
        """))

        await connection.execute(text("""
            CREATE POLICY tenant_isolation
            ON tenant_records
            USING (
                tenant_id =
                NULLIF(
                    current_setting('app.tenant_id', true), ''
                )::INTEGER
            )
            WITH CHECK (
                tenant_id =
                NULLIF(
                    current_setting('app.tenant_id', true), ''
                )::INTEGER
            )
        """))

    print("PostgreSQL RLS enabled successfully!")

    await engine.dispose()


if __name__ == "__main__":
    asyncio.run(enable_rls())