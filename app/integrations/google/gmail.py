from googleapiclient.discovery import build

from app.integrations.google.credentials import (
    get_google_credentials,
)


def get_gmail_service():

    credentials = get_google_credentials()

    return build(
        "gmail",
        "v1",
        credentials=credentials,
    )