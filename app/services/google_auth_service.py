from google_auth_oauthlib.flow import Flow
from googleapiclient.discovery import build

from app.core.config import settings


SCOPES = [
    "openid",
    "https://www.googleapis.com/auth/calendar",
    "https://www.googleapis.com/auth/gmail.send",
    "https://www.googleapis.com/auth/userinfo.email",
]

class GoogleAuthService:

    def create_flow(self):

        return Flow.from_client_config(
            {
                "web": {
                    "client_id": settings.GOOGLE_CLIENT_ID,
                    "client_secret": settings.GOOGLE_CLIENT_SECRET,
                    "auth_uri": "https://accounts.google.com/o/oauth2/auth",
                    "token_uri": "https://oauth2.googleapis.com/token",
                }
            },
            scopes=SCOPES,
            redirect_uri=settings.GOOGLE_REDIRECT_URI,
        )
    
    def get_authorization_url(self):

        flow = self.create_flow()

        authorization_url, state = flow.authorization_url(

            access_type="offline",

            include_granted_scopes="true",

            prompt="consent",
        )

        return authorization_url, state
    
    def fetch_tokens(
        self,
        code: str,
    ):

        flow = self.create_flow()

        flow.fetch_token(
            code=code
        )

        credentials = flow.credentials

        return credentials
    
    def get_google_email(
        self,
        credentials,
    ):

        oauth2 = build(
            "oauth2",
            "v2",
            credentials=credentials,
        )

        profile = (
            oauth2.userinfo()
            .get()
            .execute()
        )

        return profile["email"]