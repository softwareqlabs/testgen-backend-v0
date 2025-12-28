# app/db/repositories/document_repository.py
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.models.document_model import Document
from sqlalchemy import select

class DocumentRepository:

    @staticmethod
    async def save(db: AsyncSession, payload: dict) -> Document:
        doc = Document(**payload)
        db.add(doc)
        await db.commit()
        await db.refresh(doc)
        return doc

    @staticmethod
    async def get(db: AsyncSession, doc_id: int):
        q = await db.execute(select(Document).where(Document.id == doc_id))
        return q.scalar_one_or_none()
