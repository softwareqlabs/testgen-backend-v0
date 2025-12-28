# app/db/models/test_case_model.py
from sqlalchemy import Column, Integer, String, JSON, DateTime, func
from app.db.base import Base

class TestCase(Base):
    __tablename__ = "test_cases"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    description = Column(String, nullable=True)
    steps = Column(JSON, nullable=False)         # stores List[str] as JSON
    expected = Column(String, nullable=True)
    actual = Column(String, nullable=True, default="")
    result = Column(String, nullable=True)
    context = Column(JSON, nullable=True)        # website_profile + documents
    created_at = Column(DateTime(timezone=True), server_default=func.now())
