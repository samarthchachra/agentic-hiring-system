from sqlalchemy import (
    Column,
    Integer,
    String,
    DateTime,
)

from sqlalchemy.sql import func

from app.database.base import Base


class GoogleAccount(Base):

    __tablename__ = "google_accounts"

    id = Column(
        Integer,
        primary_key=True,
    )

    recruiter_id = Column(
        Integer,
        nullable=False,
        unique=True,
    )

    google_email = Column(
        String,
        nullable=False,
    )

    access_token = Column(
        String,
        nullable=False,
    )

    refresh_token = Column(
        String,
        nullable=False,
    )

    token_expiry = Column(
        DateTime(timezone=True),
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