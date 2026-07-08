from sqlalchemy.orm import Session
from langchain_core.tools import tool
from typing import Literal
from app.database.postgres import SessionLocal
from app.repositories.application_repository import ApplicationRepository
from app.services.hiring_workflow_service import HiringWorkflowService
application_repo = ApplicationRepository()
workflow_service = HiringWorkflowService()

@tool
def get_application(
    job_id: int,
    candidate_id: int,
):
    """
    Retrieve a candidate's application for a specific job.
    """

    db: Session = SessionLocal()

    try:

        application = application_repo.get_by_candidate_and_job(
            db=db,
            job_id=job_id,
            candidate_id=candidate_id,
        )

        if not application:
            return "Application not found."

        return application

    finally:
        db.close()



@tool
def shortlist_candidates(
    job_id: int,
    candidate_ids: list[int],
):
    """
    Shortlist one or more candidates for a job.
    """
    

    db: Session = SessionLocal()

    try:

        applications = (
            application_repo.update_status(
                db=db,
                job_id=job_id,
                candidate_ids=candidate_ids,
                status="Shortlisted",
            )
        )

        return {
                "status": "success",
                "updated_candidates": candidate_ids,
                "count": len(applications),
            }

    finally:
        db.close()

@tool
def reject_candidates(
    job_id: int,
    candidate_ids: list[int],
):
    """
    Reject one or more candidates for a job.
    """

    db: Session = SessionLocal()

    try:

        applications = (
            application_repo.update_status(
                db=db,
                job_id=job_id,
                candidate_ids=candidate_ids,
                status="Rejected",
            )
        )

        return f"{len(applications)} candidates rejected."

    finally:
        db.close()


@tool
def get_candidates_with_status(
    job_id: int,
    status: Literal[
        "Applied",
        "Shortlisted",
        "Rejected",
        "Interview Scheduled",
        "Interview Completed",
        "Offered",
        "Hired",
    ],
):
    """
    Retrieve all candidates with status for a job.
    """

    db: Session = SessionLocal()

    try:

        return (
            application_repo.get_candidates_by_status(
                db=db,
                job_id=job_id,
                status=status,
            )
        )

    finally:
        db.close()


# @tool
# def get_hiring_session(
#     session_id:int,
# ):
#     """
#     Retrieve the current hiring workflow session.
#     """
#     db=SessionLocal()
#     try:
#         return(
#             workflow_service.get_state(
#                 db=db,
#                 session_id=session_id
#             )
#         )
#     finally:
#         db.close()

    