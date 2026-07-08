from app.database.base import Base
from app.database.postgres import engine

# Import models
from app.models.job import Job
from app.models.candidate import Candidate
from app.models.application import Application
from app.models.google_account import GoogleAccount
from app.models.hiring_session_model import HiringSession


def init_db():
    Base.metadata.create_all(bind=engine)