from sqlalchemy.orm import Session

from app.models.google_account import GoogleAccount


class GoogleAccountRepository:

    def get_by_recruiter(
        self,
        db: Session,
        recruiter_id: int,
    ):
        return (
            db.query(GoogleAccount)
            .filter(
                GoogleAccount.recruiter_id == recruiter_id
            )
            .first()
        )

    def save_tokens(
        self,
        db: Session,
        recruiter_id: int,
        google_email: str,
        access_token: str,
        refresh_token: str,
        expiry,
    ):

        account = self.get_by_recruiter(
            db,
            recruiter_id,
        )

        if account:

            account.google_email = google_email
            account.access_token = access_token
            account.refresh_token = refresh_token
            account.expiry = expiry

        else:

            account = GoogleAccount(
                recruiter_id=recruiter_id,
                google_email=google_email,
                access_token=access_token,
                refresh_token=refresh_token,
                expiry=expiry,
            )

            db.add(account)

        db.commit()

        db.refresh(account)

        return account