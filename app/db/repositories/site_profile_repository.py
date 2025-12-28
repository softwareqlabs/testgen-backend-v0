# app/db/repositories/site_profile_repository.py
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.models.site_profile_model import SiteProfile
from sqlalchemy import select

class SiteProfileRepository:

    @staticmethod
    async def save(db: AsyncSession, payload: dict) -> SiteProfile:
        sp = SiteProfile(**payload)
        db.add(sp)
        await db.commit()
        await db.refresh(sp)
        return sp

    @staticmethod
    async def find_by_url(db: AsyncSession, url: str):
        q = await db.execute(select(SiteProfile).where(SiteProfile.url == url))
        return q.scalars().first()
