from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
)

from sqlalchemy.orm import Session

from app.database.dependencies import get_db

from app.schemas.application_schema import (
    JobApplicationRequest,
)

from app.services.application_service import (
    ApplicationService,
)

router = APIRouter(
    prefix="/jobs",
    tags=["Applications"],
)

application_service = (
    ApplicationService()
)

db = next(get_db())


@router.post("/{job_id}/apply")
def apply_to_job(
    job_id: int,
    request: JobApplicationRequest,
    db: Session = Depends(get_db),
):

    try:

        result = (
            application_service.apply_to_job(
                db=db,
                candidate_id=request.candidate_id,
                job_id=job_id,
            )
        )

        return result

    except ValueError as e:

        raise HTTPException(
            status_code=404,
            detail=str(e),
        )
    
@router.get(
    "/{job_id}/applications"
)
def get_job_applications(
    job_id: int,
    db: Session = Depends(get_db),
):

    return (
        application_service
        .get_job_applications(
            db,
            job_id
        )
    )