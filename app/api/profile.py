from fastapi import APIRouter, Depends, Request
from pydantic import BaseModel
from sqlalchemy.ext.asyncio import AsyncSession
from app.services.website_profiler import WebsiteProfiler
from app.db.session import get_db
from app.db.models.site_profile_model import SiteProfile
from app.core.auth import verify_api_key
from app.core.rate_limiting import limiter

router = APIRouter()

class ProfileRequest(BaseModel):
    url: str

@router.post("/profile")
async def profile_website(
    request: Request,
    payload: ProfileRequest, 
    db: AsyncSession = Depends(get_db),
    _: bool = Depends(verify_api_key)
):
    profile_data = await WebsiteProfiler.profile(payload.url)

    site_profile = SiteProfile(
        url=payload.url,
        profile=profile_data
    )

    db.add(site_profile)
    await db.commit()
    await db.refresh(site_profile)

    return {
        "id": site_profile.id,
        "url": site_profile.url,
        "profile": site_profile.profile,
        "created_at": site_profile.created_at
    }
