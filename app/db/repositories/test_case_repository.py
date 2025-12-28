# app/db/repositories/test_case_repository.py
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.models.test_case_model import TestCase
from sqlalchemy import select

class TestCaseRepository:

    @staticmethod
    async def save(db: AsyncSession, payload: dict) -> TestCase:
        tc = TestCase(**payload)
        db.add(tc)
        await db.commit()
        await db.refresh(tc)
        return tc

    @staticmethod
    async def list_all(db: AsyncSession):
        q = await db.execute(select(TestCase))
        return q.scalars().all()
