from sqlalchemy.orm import Session
from langchain_core.tools import tool
from app.database.postgres import SessionLocal
from app.database.dependencies import get_db


from app.services.discovery_service import (
    DiscoveryService,
)

from app.repositories.application_repository import (
    ApplicationRepository,
)

from app.repositories.candidate_repository import (
    CandidateRepository,
)
from app.repositories.job_repository import (
    JobRepository,
)

application_repo = (
    ApplicationRepository()
)

candidate_repo = (
    CandidateRepository()
)
job_repo = JobRepository()

discovery_service = DiscoveryService()


@tool
def get_applications(job_id: int):
    """
    Retrieve all candidate applications for a job.
    """

    db = SessionLocal()

    try:

        applications = (
            application_repo.get_applications_by_job(
                db,
                job_id,
            )
        )

        return [
            {
                "application_id": app.id,
                "candidate_id": app.candidate_id,
                "status": app.status,
            }
            for app in applications
        ]

    finally:
        db.close()

@tool
def get_candidate(candidate_id: int):
    """
    Retrieve the complete candidate profile for a candidate ID.
    """

    db = SessionLocal()

    try:

        candidate = candidate_repo.get_candidate_by_id(
            db,
            candidate_id,
        )

        if candidate is None:
            return {}

        return {
            "candidate_id": candidate.id,
            "name": candidate.name,
            "resume_search_document": candidate.resume_search_document,
            "candidate_knowledge": candidate.candidate_knowledge_json,
        }

    finally:
        db.close()

@tool
def get_job(job_id: int):
    """
    Retrieve the complete job details for a given job ID.
    """

    db = SessionLocal()

    try:

        job = job_repo.get_job(
            db,
            job_id,
        )

        if job is None:
            return {}

        return {
            "job_id": job.id,
            "title": job.title,
            "department": job.department,
            "job_description": job.job_description,
        }

    finally:
        db.close()


@tool
def discover_candidates(
    job_id: int,
    top_k: int = 20,
):
    """
    Discover the most relevant candidates for a job.
    This performs semantic retrieval.
    """
    db = SessionLocal()

    try:

        return (
            discovery_service.discover_candidates(
                db=db,
                job_id=job_id,
                top_k=top_k,
            )
        )

    finally:
        db.close()

