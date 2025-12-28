import asyncio
from sqlalchemy import text
from app.db.base import Base
from app.db.session import async_engine


async def init_models():
    print("Creating tables...")
    async with async_engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    print("Tables created.")


async def init_db():
    print("Testing DB connection...")
    async with async_engine.connect() as conn:
        await conn.execute(text("SELECT 1"))
    print("DB connection OK.")


async def main():
    await init_models()
    await init_db()
    await async_engine.dispose()
    print("Database initialized successfully.")


if __name__ == "__main__":
    asyncio.run(main())
