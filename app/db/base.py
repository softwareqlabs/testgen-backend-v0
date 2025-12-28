from sqlalchemy.orm import declarative_base

Base = declarative_base()

from app.db.models.site_profile_model import SiteProfile
from app.db.models.document_model import Document
from app.db.models.test_case_model import TestCase
from app.db.models.document_context import DocumentContext