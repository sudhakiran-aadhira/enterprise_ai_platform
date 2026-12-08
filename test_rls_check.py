import asyncio
from sqlalchemy import text
from src.database.connection import engine


async def check_rls():
    async with engine.begin() as connection:

        result = await connection.execute(
            text("""
                SELECT
                    tablename,
                    rowsecurity
                FROM pg_tables
                WHERE tablename = 'tenant_records'
            """)
        )

        print("RLS table status:", result.fetchall())

        result = await connection.execute(
            text("""
                SELECT policyname, cmd
                FROM pg_policies
                WHERE tablename = 'tenant_records'
            """)
        )

        print("RLS policies:", result.fetchall())

    await engine.dispose()


if __name__ == "__main__":
    asyncio.run(check_rls())


