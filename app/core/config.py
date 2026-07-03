from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    GROQ_API_KEY: str
    MISTRAL_API_KEY: str
    GEMINI_API_KEY:str

    POSTGRES_USER: str
    POSTGRES_PASSWORD: str
    POSTGRES_DB: str
    POSTGRES_HOST: str
    POSTGRES_PORT: int

    MONGO_URI: str

    CHROMA_PATH: str

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore"
    )

    GOOGLE_CLIENT_ID:str

    GOOGLE_CLIENT_SECRET:str

    GOOGLE_REDIRECT_URI:str

settings = Settings()