import uuid
from app.services.vector.embedding_service import embedding_model
from app.vectorstore.chroma import jobs_collection,candidate_collection

class VectorService:


    @staticmethod
    def store_job_vector(
        job_desc: str,
        metadata: dict
    ) -> str:
        embedding = list(
        embedding_model.embed([job_desc])
        )[0]
        embedding_id = str(uuid.uuid4())

        jobs_collection.add(
            ids=[embedding_id],
            embeddings=[embedding],
            documents=[job_desc],
            metadatas=[metadata]
        )
        return embedding_id
    

    @staticmethod
    def store_resume_vector(
        resume_text: str,
        metadata: dict
    ) -> str:
        embedding = list(
        embedding_model.embed([resume_text])
        )[0]
        embedding_id = str(uuid.uuid4())

        candidate_collection.add(
            ids=[embedding_id],
            embeddings=[embedding],
            documents=[resume_text],
            metadatas=[metadata]
        )
        return embedding_id
    

    @staticmethod
    def semantic_candidate_search(
        query: str,
        top_k: int ,
        candidate_ids: list[int],
    ) -> list[dict]:

        query_embedding = next(
        embedding_model.embed([query])
        )

        results = candidate_collection.query(
            query_embeddings=[query_embedding],
            n_results=top_k,
            where={
            "candidate_id": {
                "$in": candidate_ids
            }
        }
        )

        candidates = []

        ids = results.get("ids", [[]])[0]
        distances = results.get("distances", [[]])[0]
        metadatas = results.get("metadatas", [[]])[0]

        for candidate_id, distance, metadata in zip(
            ids,
            distances,
            metadatas,
        ):

            candidates.append(
                {
                    "embedding_id": candidate_id,
                    "similarity_score": 1 - distance,
                    "metadata": metadata,
                }
            )

        return candidates


        
