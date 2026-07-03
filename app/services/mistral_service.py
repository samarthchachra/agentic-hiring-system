from langchain_mistralai import ChatMistralAI
from app.core.config import settings


llm = ChatMistralAI(
    model="mistral-large-latest",
    temperature=0,
    api_key = settings.MISTRAL_API_KEY
)

