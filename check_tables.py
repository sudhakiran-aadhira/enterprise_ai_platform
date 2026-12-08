
import asyncio
from sqlalchemy import text
from src.database.connection import engine

async def main():
    try:
        async with engine.connect() as conn:
            result = await conn.execute(text("""
                SELECT table_name
                FROM information_schema.tables
                WHERE table_schema = 'public'
                ORDER BY table_name;
            """))

            tables = result.fetchall()

            print("\nDATABASE TABLES")
            print("-------------------------")

            if tables:
                for table in tables:
                    print(f"[OK] {table[0]}")
            else:
                print("No tables found.")

            print(f"\nTotal tables: {len(tables)}")

    except Exception as e:
        print("Error:", e)

    finally:
        await engine.dispose()

asyncio.run(main())
