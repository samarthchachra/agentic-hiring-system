from pydantic import BaseModel
from typing import List


class PersonalInfo(BaseModel):
    name: str
    email: str
    phone: str | None = None
    linkedin_url: str | None = None
    github_url: str | None = None

class WorkExperience(BaseModel):
    role: str
    description: str
    technologies: List[str]

class Project(BaseModel):
    name: str
    description: str
    technologies: List[str]

class CandidateKnowledge(BaseModel):

    personal_info: PersonalInfo

    skills: List[str]

    expertise_areas: List[str]

    total_years_experience: float

    work_experience: List[WorkExperience]

    projects: List[Project]

    education: List[str]

    certifications: List[str]

    candidate_summary: str