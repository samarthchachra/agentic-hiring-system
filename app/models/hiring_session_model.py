from sqlalchemy import (
    Column,
    Integer,
    JSON,
    DateTime,
)
from sqlalchemy.sql import func

from app.database.base import Base

class HiringSession(Base):
    __tablename__ = "hiring_sessions"

    id = Column(
        Integer,
        primary_key=True,
    )
    job_id = Column(
        Integer,
        nullable=False
    )
    workflow_state = Column(
        JSON,
        nullable=False,
    )
    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
    )
    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
    )
