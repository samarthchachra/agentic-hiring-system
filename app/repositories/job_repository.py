from sqlalchemy.orm import Session

from app.models.job import Job


class JobRepository:

    def create_job(
        self,
        db: Session,
        job_data: dict
    ):

        job = Job(**job_data)

        db.add(job)

        db.commit()

        db.refresh(job)

        return job

    def get_job(
        self,
        db: Session,
        job_id: int
    ):

        return (
            db.query(Job)
            .filter(Job.id == job_id)
            .first()
        )