from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import sessionmaker
from app.db.config import settings
from typing import AsyncGenerator

DATABASE_URL = settings.DATABASE_URL

# Async engine
async_engine = create_async_engine(
    DATABASE_URL,
    echo=False,          # set True for debugging SQL
    future=True
)

# Async session factory
AsyncSessionLocal = sessionmaker(
    bind=async_engine,
    expire_on_commit=False,
    autocommit=False,
    autoflush=False,
    class_=AsyncSession,
)

# Dependency for FastAPI
async def get_session():
    async with AsyncSessionLocal() as session:
        yield session

async def get_db() -> AsyncGenerator[AsyncSession, None]:
    async with AsyncSessionLocal() as session:
        yield session