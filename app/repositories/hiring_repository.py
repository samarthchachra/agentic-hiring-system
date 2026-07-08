from sqlalchemy.orm import Session

from app.models.hiring_session_model import (
    HiringSession,
)


class HiringSessionRepository:

    def create(
        self,
        db: Session,
        job_id: int,
        workflow_state: dict,
    ):

        session = HiringSession(
            job_id=job_id,
            workflow_state=workflow_state,
        )

        db.add(session)

        db.commit()

        db.refresh(session)

        return session


    def get(
        self,
        db: Session,
        session_id: int,
    ):

        return (
            db.query(HiringSession)
            .filter(
                HiringSession.id == session_id
            )
            .first()
        )


    def update_state(
        self,
        db: Session,
        session_id: int,
        workflow_state: dict,
    ):

        session = self.get(
            db,
            session_id,
        )

        session.workflow_state = workflow_state

        db.commit()

        db.refresh(session)

        return session