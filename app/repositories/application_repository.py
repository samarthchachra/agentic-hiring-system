from sqlalchemy.orm import Session

from app.models.application import Application
from app.models.job import Job
from app.models.candidate import Candidate

class ApplicationRepository:

    def create_application(
        self,
        db: Session,
        application_data: dict,
    ) -> Application:

        application = Application(
            **application_data
        )

        db.add(application)

        db.commit()

        db.refresh(application)

        return application

    def get_application(
        self,
        db: Session,
        application_id: int,
    ) -> Application | None:

        return (
            db.query(Application)
            .filter(
                Application.id == application_id
            )
            .first()
        )
    
    def get_by_candidate_and_job(
    self,
    db,
    candidate_id,
    job_id
    ):
        return (
        db.query(Application)
        .filter(
            Application.candidate_id == candidate_id,
            Application.job_id == job_id
        )
        .first()
        )
    
    def get_applications_by_job(
    self,
    db,
    job_id: int,
    ):

        return (
            db.query(Application)
            .filter(
                Application.job_id == job_id
            )
            .all()
        )
    
    def update_status(
        self,
        db: Session,
        job_id: int,
        candidate_ids: list[int],
        status: str,
    ):
        applications = (
            db.query(Application)
            .filter(
                Application.job_id == job_id,
                Application.candidate_id.in_(candidate_ids),
            )
            .all()
        )
    
        for application in applications:
            application.status = status
    
        db.commit()
    
        return applications
    
    def get_candidates_by_status(
        self,
        db: Session,
        job_id: int,
        status: str,
    ):
    
        applications = (
            db.query(Application, Candidate)
            .join(
                Candidate,
                Candidate.id == Application.candidate_id
            )
            .filter(
                Application.job_id == job_id,
                Application.status == status,
            )
            .all()
        )
    
        return [
            {
                "candidate_id": candidate.id,
                "candidate_name": candidate.name,
                "email": candidate.email,
                "status": application.status,
                "match_score": application.match_score,
            }
            for application, candidate in applications
        ]       