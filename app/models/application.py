from sqlalchemy import Column, Float, ForeignKey, Integer, String, DateTime
from sqlalchemy.sql import func
from app.database.base import Base


class Application(Base):
    __tablename__ = "applications"

    id = Column(Integer, primary_key=True)

    candidate_id = Column(
        Integer,
        ForeignKey("candidates.id")
    )

    job_id = Column(
        Integer,
        ForeignKey("jobs.id")
    )

    status = Column(
        String,
        default="Applied"
    )
    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )

    match_score = Column(Float)