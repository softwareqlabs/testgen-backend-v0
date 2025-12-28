from pydantic import BaseModel
from typing import List, Dict, Any
from sqlalchemy import Column, Integer, String, JSON, DateTime, func
from app.db.base import Base

class TestGenRequest(BaseModel):
    requirements: str | None = None
    personas: str | None = None
    business_process: str | None = None
    customer_journey: str | None = None
    site_content: str | None = None
    url: str
    website_profile: Dict[str, Any] = {}
    documents: List[Dict[str, Any]] = []

class TestCase(BaseModel):
    test_name: str
    description: str
    steps: List[str]
    expected: str
    actual: str
    status: str