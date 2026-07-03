from fastapi import APIRouter
from fastapi.responses import RedirectResponse

from sqlalchemy.orm import Session
from fastapi import Depends

from app.database.dependencies import get_db

from app.services.google_auth_service import (
    GoogleAuthService,
)

from app.repositories.google_account_repository import (
    GoogleAccountRepository,
)

router = APIRouter(
    prefix="/auth/google",
    tags=["Google OAuth"],
)

service = GoogleAuthService()
repo = GoogleAccountRepository()

@router.get("/login")
def login():

    url, _ = service.get_authorization_url()

    return RedirectResponse(url)


@router.get("/callback")
def callback(
    code: str,
    db: Session = Depends(get_db),
):

    recruiter_id = 1

    credentials = service.fetch_tokens(
        code
    )

    email = service.get_google_email(
        credentials
    )

    repo.save_tokens(
        db=db,
        recruiter_id=recruiter_id,
        google_email=email,
        access_token=credentials.token,
        refresh_token=credentials.refresh_token,
        expiry=credentials.expiry,
    )

    return {
        "message": "Google account connected successfully."
    }