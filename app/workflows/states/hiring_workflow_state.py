from typing import TypedDict, Optional

class HiringWorkflowState(TypedDict):
    session_id:str
    job_id: Optional[int]
    recommended_candidates:list[int]
    shortlisted_candidates:list[int]
    rejected_candidates:list[int]
    approval_required:bool