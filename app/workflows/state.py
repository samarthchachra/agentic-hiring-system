from typing import Any, Dict, List, Optional, TypedDict

class HiringState(TypedDict):
    job_id: Optional[int]

    candidate_id: Optional[int]

    job_data: Dict[str, Any]

    generated_job:Dict[str,Any]

    candidate_data: Dict[str, Any]

    job_requirements: Dict[str, Any]

    candidate_profile: Dict[str, Any]

    embedding_id: Optional[str]

    match_score: float

    shortlisted: bool

    interview_questions: List[str]

    interview_feedback: Dict[str, Any]

    hiring_recommendation: Dict[str, Any]
