from fastapi import APIRouter, UploadFile, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.services.document_service import DocumentService
from app.db.session import get_db
from app.db.models.document_context import DocumentContext

router = APIRouter()

@router.post("/upload")
async def upload_file(file: UploadFile, db: AsyncSession = Depends(get_db)):
    raw = DocumentService.extract_text(file)
    summary = DocumentService.summarize(raw)

    doc_ctx = DocumentContext(
        filename=file.filename,
        summary=summary,
        raw_text=raw
    )

    db.add(doc_ctx)
    await db.commit()
    await db.refresh(doc_ctx)

    return {
        "status": "uploaded",
        "document_id": doc_ctx.id,
        "summary": summary
    }
