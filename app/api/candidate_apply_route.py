from fastapi import (
    APIRouter,
    UploadFile,
    File,
    Depends,
)

from sqlalchemy.orm import Session

from app.database.dependencies import (
    get_db,
)

from app.services.candidate_service import (
    CandidateService,
)

from app.utils.pdf_parser import (
    extract_pdf_text,
)

router = APIRouter(
    prefix="/candidates",
    tags=["Candidates"]
)

candidate_service = CandidateService()
db = next(get_db())

@router.post("/upload")
async def upload_resume(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
):

    resume_text = await extract_pdf_text(
        file
    )

    return candidate_service.process_resume(
        db=db,
        resume_text=resume_text,
    )