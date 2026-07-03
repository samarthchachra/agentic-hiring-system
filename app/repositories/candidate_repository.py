from sqlalchemy.orm import Session

from app.models.candidate import Candidate


class CandidateRepository:

    def create_candidate(
        self,
        db: Session,
        candidate_data: dict,
    ) -> Candidate:

        candidate = Candidate(**candidate_data)

        db.add(candidate)

        db.commit()

        db.refresh(candidate)

        return candidate


    def get_candidate_by_id(
        self,
        db: Session,
        candidate_id: int,
    ) -> Candidate | None:

        return (
            db.query(Candidate)
            .filter(Candidate.id == candidate_id)
            .first()
        )