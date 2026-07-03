from sqlalchemy import JSON, Column, DateTime, Integer, String, Text
from sqlalchemy.sql import func

from app.database.base import Base


class Candidate(Base):
    __tablename__ = "candidates"

    id = Column(Integer, primary_key=True)

    name = Column(String)

    email = Column(String)

    phone = Column(String)

    embedding_id = Column(String)

    resume_text = Column(Text)

    resume_search_document = Column(Text)

    candidate_knowledge_json = Column(JSON)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )

