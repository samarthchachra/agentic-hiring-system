from typing import Annotated, Optional
from typing_extensions import TypedDict

from langgraph.graph.message import add_messages


class HiringState(TypedDict):

    # Conversation
    messages: Annotated[list, add_messages]

    # Workflow
    job_id: Optional[int]

    candidate_ids: list[int]

    recommended_candidates: list[int]

    shortlisted_candidates: list[int]

    rejected_candidates: list[int]

    interview_candidates: list[int]

    # Human approval
    approval_required: bool

    approval: Optional[bool]

    # Agent metadata
    current_agent: Optional[str]

    next_agent: Optional[str]

