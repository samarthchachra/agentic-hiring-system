from sqlalchemy.orm import Session

from app.repositories.candidate_repository import (
    CandidateRepository,
)

from app.services.resume_extractor_service import (
    ResumeExtractor,
)

from app.services.resume_document_create_service import (
    resumeDocumentCreator,
)

from app.services.vector.vector_service import (
    VectorService,
)


class CandidateService:

    def __init__(self):

        self.extractor = ResumeExtractor()

        self.repository = CandidateRepository()

    def process_resume(
        self,
        db: Session,
        resume_text: str,
    ) -> dict:

        # ---------------------------------
        # Extract Candidate Knowledge
        # ---------------------------------

        candidate_knowledge = (
            self.extractor.extract(
                resume_text
            )
        )

        # ---------------------------------
        # Build Search Document
        # ---------------------------------

        search_document = (
            resumeDocumentCreator
            .create_resume_document(
                candidate_knowledge
            )
        )

        # ---------------------------------
        # Create Candidate First
        # ---------------------------------

        candidate = (
            self.repository.create_candidate(
                db,
                {
                    "name":
                        candidate_knowledge.personal_info.name,

                    "email":
                        candidate_knowledge.personal_info.email,

                    "phone":
                        candidate_knowledge.personal_info.phone,

                    "resume_text":
                        resume_text,

                    "resume_search_document":
                        search_document,

                    "candidate_knowledge_json":
                        candidate_knowledge.model_dump(),

                    "embedding_id":
                        None,
                }
            )
        )

        # ---------------------------------
        # Store Candidate Embedding
        # ---------------------------------

        embedding_id = (
            VectorService.store_resume_vector(
                resume_text=search_document,
                metadata={
                    "candidate_id": candidate.id,
                    "candidate_name": candidate.name,
                },
            )
        )

        # ---------------------------------
        # Update Candidate
        # ---------------------------------

        candidate.embedding_id = embedding_id

        db.commit()

        db.refresh(candidate)

        # ---------------------------------
        # Response
        # ---------------------------------

        return {
            "candidate_id": candidate.id,
            "candidate_name": candidate.name,
            "embedding_id": embedding_id,
        }