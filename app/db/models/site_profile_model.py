# app/db/models/site_profile_model.py
from sqlalchemy import Column, Integer, String, JSON, DateTime, func
from app.db.base import Base

class SiteProfile(Base):
    __tablename__ = "site_profiles"

    id = Column(Integer, primary_key=True, index=True)
    url = Column(String, nullable=False, index=True)
    profile = Column(JSON, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
