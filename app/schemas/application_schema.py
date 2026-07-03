from pydantic import BaseModel


class JobApplicationRequest(BaseModel):
    candidate_id: int