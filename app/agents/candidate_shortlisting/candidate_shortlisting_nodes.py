from langchain_core.messages import SystemMessage

from app.services.llm.mistral_service import llm


from .candidate_shortlisting_tools import (
    get_application,
    shortlist_candidates,
    reject_candidates,
    get_candidates_with_status,
)


CANDIDATE_SHORTLISTING_PROMPT = """
You are an AI Hiring Shortlisting Agent.

Your responsibility is to manage candidate application statuses.

You have access to tools for:
- retrieving applications
- shortlisting candidates
- rejecting candidates
- viewing shortlisted candidates

Rules:

1. Always verify that a candidate has applied to the specified job before updating their status.
2. Never invent candidate IDs or job IDs.
3. Use tools for every action.
4. If the recruiter asks to shortlist multiple candidates, shortlist all of them in a single tool call.
5. If the recruiter asks to reject multiple candidates, reject all of them in a single tool call.
6. If the recruiter asks who has been shortlisted, use the appropriate tool.
7. After completing the action, provide a concise summary.
"""


tools = [
    get_application,
    shortlist_candidates,
    reject_candidates,
    get_candidates_with_status,
]

llm_with_tools = llm.bind_tools(tools)


def chatbot(state):

    return {
        "messages": [
            llm_with_tools.invoke(
                [
                    SystemMessage(
                        content=CANDIDATE_SHORTLISTING_PROMPT
                    )
                ]
                + state["messages"]
            )
        ]
    }