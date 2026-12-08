import asyncio
import getpass

from sqlalchemy import text
from sqlalchemy.ext.asyncio import create_async_engine
from sqlalchemy.engine import make_url

from src.config.settings import settings


async def create_app_user():

    password = getpass.getpass(
        "Enter a NEW strong password for enterprise_app: "
    )

    if not password:
        print("Password cannot be empty.")
        return

    url = make_url(settings.DATABASE_URL)

    engine = create_async_engine(
        settings.DATABASE_URL,
        pool_pre_ping=True
    )

    try:
        async with engine.begin() as connection:

            # Check whether the role already exists
            result = await connection.execute(
                text("""
                    SELECT 1
                    FROM pg_roles
                    WHERE rolname = 'enterprise_app'
                """)
            )

            role_exists = result.scalar() is not None

            if role_exists:
                print("enterprise_app already exists.")
                print("No password changes were made.")
            else:
                # Safely quote the password using PostgreSQL
                quoted_password = await connection.scalar(
                    text("SELECT quote_literal(CAST(:pwd AS text))"),
                    {"pwd": password}
                )

                await connection.exec_driver_sql(
                    f"""
                    CREATE ROLE enterprise_app
                    WITH LOGIN
                    NOSUPERUSER
                    NOCREATEDB
                    NOCREATEROLE
                    NOINHERIT
                    NOBYPASSRLS
                    PASSWORD {quoted_password}
                    """
                )

                print("Application role created.")

            await connection.execute(text("""
                GRANT CONNECT ON DATABASE enterprise_ai
                TO enterprise_app
            """))

            await connection.execute(text("""
                GRANT USAGE ON SCHEMA public
                TO enterprise_app
            """))

            await connection.execute(text("""
                GRANT SELECT, INSERT, UPDATE, DELETE
                ON ALL TABLES IN SCHEMA public
                TO enterprise_app
            """))

            await connection.execute(text("""
                GRANT USAGE, SELECT
                ON ALL SEQUENCES IN SCHEMA public
                TO enterprise_app
            """))

            await connection.execute(text("""
                ALTER DEFAULT PRIVILEGES FOR ROLE postgres
                IN SCHEMA public
                GRANT SELECT, INSERT, UPDATE, DELETE
                ON TABLES TO enterprise_app
            """))

            await connection.execute(text("""
                ALTER DEFAULT PRIVILEGES FOR ROLE postgres
                IN SCHEMA public
                GRANT USAGE, SELECT
                ON SEQUENCES TO enterprise_app
            """))

            result = await connection.execute(text("""
                SELECT rolname, rolsuper, rolbypassrls
                FROM pg_roles
                WHERE rolname = 'enterprise_app'
            """))

            print("Application database user:", result.fetchone())

    finally:
        await engine.dispose()


if __name__ == "__main__":
    asyncio.run(create_app_user())

