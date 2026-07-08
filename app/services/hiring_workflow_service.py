from sqlalchemy.orm import Session

from app.repositories.hiring_repository import (
    HiringSessionRepository,
)

class HiringWorkflowService:

    def __init__(self):
        self.repository = HiringSessionRepository()

    def create_session(
            self,
            db:Session,
            job_id:int,
            recommended_candidates: list[int],
    ):
        workflow_state = {

            "job_id": job_id,

            "recommended_candidates":
                recommended_candidates,

            "shortlisted_candidates": [],

            "rejected_candidates": [],

            "approval_required": False,
        }
        return (
            self.repository.create(
                db=db,
                job_id=job_id,
                workflow_state=workflow_state

            )
        )
    
    def get_state(
        self,
        db:Session,
        session_id:int,
    ):
        session = (
            self.repository.get(
                session_id=session_id,
                db=db
            )
        )

        return session.workflow_state
    
    def update_state(
            self,
            db:Session,
            session_id:int,
            workflow_state:dict,
    ):
        return (
            self.repository.update_state(
                db=db,
                session_id=session_id,
                workflow_state=workflow_state
            )
        )