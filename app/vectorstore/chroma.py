import chromadb
from app.core.config import settings

chroma_client = chromadb.PersistentClient(
    path=settings.CHROMA_PATH
)

jobs_collection = chroma_client.get_or_create_collection(
    name = "jobs_embeddings"
)

candidate_collection = chroma_client.get_or_create_collection(
    name="candidate_embeddings"
)