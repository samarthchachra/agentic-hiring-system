from fastapi import APIRouter,Depends
from app.schemas.job_schema import CreateJobRequest

from app.workflows.create_job_workflow import job_workflow

router = APIRouter(
    prefix="/jobs",
    tags=["Jobs"]
)

@router.post("/create")
def create_job(
    payload: CreateJobRequest
):
    initial_state = {
        "job_data":payload.model_dump()
    }
    result = job_workflow.invoke(
        initial_state
    )

    return {
        "job_id":result['job_id'],
        "status":"created",
        "job_description":result['generated_job']['job_description']
    }