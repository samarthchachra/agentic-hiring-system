from typing import Any, Dict, Optional, TypedDict


class JobState(TypedDict):

    job_id: Optional[int]

    job_data: Dict[str, Any]

    generated_job: Dict[str, Any]

    job_requirements: Dict[str, Any]

    embedding_id: Optional[str]