from sqlalchemy import JSON, Column, DateTime, Integer, String
from sqlalchemy.sql import func

from app.database.base import Base


class Job(Base):
    __tablename__ = "jobs"

    id = Column(Integer, primary_key=True)

    title = Column(String, nullable=False)

    department = Column(String)

    location = Column(String)

    employment_type = Column(String)

    job_description = Column(String)

    requirements_json = Column(JSON)

    evaluation_criteria_json = Column(JSON)

    embedding_id = Column(String)

    status = Column(String, default="active")

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )