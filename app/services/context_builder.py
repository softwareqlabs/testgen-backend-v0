from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.db.models.site_profile_model import SiteProfile
from app.db.models.document_context import DocumentContext

class ContextBuilder:

    @staticmethod
    async def build(db: AsyncSession, url: str):
        profile = await db.execute(
            select(SiteProfile).where(SiteProfile.url == url)
        )
        profile = profile.scalars().first()

        docs = await db.execute(select(DocumentContext))
        docs = docs.scalars().all()

        return {
            "website_profile": profile.profile if profile else {},
            "documents": [{"summary": d.summary} for d in docs]
        }
