import asyncio
from sqlalchemy import text
from src.database.connection import engine

async def main():
    try:
        async with engine.connect() as conn:
            result = await conn.scalar(text("SELECT version()"))
            print("Database connection successful!")
            print("PostgreSQL version:", result)
    except Exception as e:
        print("Database connection failed:", e)
    finally:
        await engine.dispose()

asyncio.run(main())