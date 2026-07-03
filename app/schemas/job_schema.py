from pydantic import BaseModel,Field

class CreateJobRequest(BaseModel):
    title: str = Field(..., min_length=3)
    department: str
    location: str
    employment_type: str = "Full-time"
    seniority_level:str

class JobRequirements(BaseModel):
    required_skills: list[str]
    preferred_skills: list[str]
    years_of_experience: int

class EvaluationCriteria(BaseModel):
    technical_skills: int
    communication: int
    problem_solving: int

class GeneratedJob(BaseModel):
    title: str
    job_description: str

    requirements: JobRequirements

    evaluation_criteria: EvaluationCriteria