from sqlalchemy.orm import Session

from app.repositories.application_repository import (
    ApplicationRepository,
)

from app.repositories.candidate_repository import (
    CandidateRepository,
)

from app.repositories.job_repository import (
    JobRepository,
)


class ApplicationService:

    def __init__(self):

        self.application_repo = (
            ApplicationRepository()
        )

        self.candidate_repo = (
            CandidateRepository()
        )

        self.job_repo = (
            JobRepository()
        )

    def apply_to_job(
        self,
        db: Session,
        candidate_id: int,
        job_id: int,
    ) -> dict:


        candidate = (
            self.candidate_repo
            .get_candidate_by_id(
                db,
                candidate_id,
            )
        )

        if not candidate:

            raise ValueError(
                "Candidate not found"
            )


        job = (
            self.job_repo
            .get_job(
                db,
                job_id,
            )
        )

        if not job:

            raise ValueError(
                "Job not found"
            )


        existing_application = (
            self.application_repo
            .get_by_candidate_and_job(
                db,
                candidate_id,
                job_id,
            )
        )

        if existing_application:

            return {
                "success": False,
                "message": (
                    "Candidate already applied "
                    "to this job"
                ),
                "application_id":
                    existing_application.id,
            }


        application = (
            self.application_repo
            .create_application(
                db,
                {
                    "candidate_id":
                        candidate_id,

                    "job_id":
                        job_id,

                    "status":
                        "applied",
                }
            )
        )

        return {
            "success": True,
            "application_id":
                application.id,

            "candidate_id":
                candidate_id,

            "job_id":
                job_id,

            "status":
                application.status,
        }
    
    def get_job_applications(
    self,
    db,
    job_id: int,
    ):

        applications = (
            self.application_repo
            .get_applications_by_job(
                db,
                job_id
            )
        )
    
        result = []
    
        for application in applications:
        
            candidate = (
                self.candidate_repo
                .get_candidate_by_id(
                    db,
                    application.candidate_id
                )
            )
    
            result.append(
                {
                    "application_id":
                        application.id,
    
                    "candidate_id":
                        candidate.id,
    
                    "candidate_name":
                        candidate.name,
    
                    "status":
                        application.status,
                }
            )
    
        return result