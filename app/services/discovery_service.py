from sqlalchemy.orm import Session

from app.repositories.job_repository import JobRepository
from app.repositories.application_repository import ApplicationRepository
from app.services.vector.vector_service import (
    VectorService,
)


class DiscoveryService:

    def __init__(self):

        self.job_repo = JobRepository()
        self.application_repo = ApplicationRepository()

    def discover_candidates(
        self,
        db: Session,
        job_id: int,
        top_k: int,
    ):
        job = self.job_repo.get_job(
            db,
            job_id,
        )
    
        applications = (
            self.application_repo.get_applications_by_job(
                db,
                job_id,
            )
        )
    
        candidate_ids = [
            application.candidate_id
            for application in applications
        ]
    
        if not candidate_ids:
            return {
                "recommended_candidates": [],
                "candidates": [],
            }
    
        candidates = (
            VectorService.semantic_candidate_search(
                query=job.job_description,
                candidate_ids=candidate_ids,
                top_k=top_k,
            )
        )
    
        recommended_candidates = [
            candidate["metadata"]["candidate_id"]
            for candidate in candidates
        ]
    
        return {
            "recommended_candidates": recommended_candidates,
            "candidates": candidates,
        }