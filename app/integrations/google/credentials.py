from google.oauth2.credentials import Credentials
from google.auth.transport.requests import Request

from app.core.config import settings


def get_google_credentials():

    credentials = Credentials(
        token=settings.GOOGLE_ACCESS_TOKEN,
        refresh_token=settings.GOOGLE_REFRESH_TOKEN,
        token_uri="https://oauth2.googleapis.com/token",
        client_id=settings.GOOGLE_CLIENT_ID,
        client_secret=settings.GOOGLE_CLIENT_SECRET,
    )

    if credentials.expired and credentials.refresh_token:
        credentials.refresh(Request())

    return credentials