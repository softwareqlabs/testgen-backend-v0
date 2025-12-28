from fastapi import APIRouter
from app.core.config import settings
from openai import OpenAI
import asyncpg

router = APIRouter()

@router.get("/health")
async def health_check():
    return await get_health_status()

async def get_health_status():
    ai_status = "unknown"
    db_status = "unknown"

    # OpenAI check
    try:
        client = OpenAI(api_key=settings.OPENAI_API_KEY)
        ai_status = "ok"
    except Exception:
        ai_status = "error"

    # DB check (strip SQLAlchemy '+asyncpg' if present)
    try:
        db_url = settings.DATABASE_URL
        if "+asyncpg" in db_url:
            db_url = db_url.replace("+asyncpg", "")
        conn = await asyncpg.connect(dsn=db_url)
        await conn.close()
        db_status = "ok"
    except Exception:
        db_status = "error"

    return {
        "status": "ok",
        "openai_api": ai_status,
        "db_status": db_status
    }
