from sqlalchemy import Column, Integer, String, JSON, DateTime, func
from app.db.base import Base

class DocumentContext(Base):
    __tablename__ = "document_context"

    id = Column(Integer, primary_key=True, index=True)
    filename = Column(String, nullable=False)
    summary = Column(String, nullable=False)
    raw_text = Column(String, nullable=False)
    created_at = Column(DateTime, server_default=func.now())