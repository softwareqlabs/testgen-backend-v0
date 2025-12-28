from fastapi import APIRouter, Depends
from app.models.test_case_model import TestGenRequest
from app.services.test_case_generator import TestCaseGenerator
from app.services.context_builder import ContextBuilder
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import get_db

router = APIRouter()


@router.post("/generate")
async def generate_testcases(payload: TestGenRequest,
    db: AsyncSession = Depends(get_db)):
    context = await ContextBuilder.build(db, payload.url)
    # enrich payload
    payload.website_profile = context.get("website_profile", {})
    payload.documents = context.get("documents", [])


    testcases = await TestCaseGenerator.generate(payload)
    return {"count": len(testcases), "testcases": testcases}
