from langchain_core.messages import HumanMessage

from pprint import pprint

from app.agents.hiring.hiring_graph import (
    hiring_graph,
)


state = {

    "messages": [
        HumanMessage(
            content="what candidates applied for job 3."
        )
    ],

    "job_id": None,

    "candidate_ids": [],

    "recommended_candidates": [],

    "shortlisted_candidates": [],

    "rejected_candidates": [],

    "interview_candidates": [],

    "approval_required": False,

    "approval": None,

    "current_agent": None,

    "next_agent": None,

    "current_step": "",

    "last_completed_step": None,

    "workflow_complete": False,
}


result = hiring_graph.invoke(
    state
)

print("\n========== FINAL STATE ==========\n")

pprint(result)