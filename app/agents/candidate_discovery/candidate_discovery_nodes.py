from langchain_core.messages import SystemMessage

from app.agents.candidate_discovery.candidate_discovery_state import DiscoveryState
from app.services.mistral_service import llm

from app.agents.candidate_discovery.candidate_discovery_tools import semantic_candidate_search,get_applications,get_candidate,get_job

SYSTEM_PROMPT = """
You are the Candidate Discovery Agent of an Autonomous Hiring Operating System.

Your responsibility is to help recruiters discover relevant candidates.

You have access to tools that allow you to:

- Retrieve job details.
- Retrieve applications for a job.
- Retrieve complete candidate profiles.
- Perform semantic candidate retrieval.

Guidelines:

1. Understand the recruiter's request before taking action.

2. If the recruiter asks to list all applicants, retrieve all applications.

3. If the recruiter asks for the best, top, or most relevant candidates, use semantic retrieval.

4. Use as many tools as required.

5. Never invent candidate information.

6. Base every answer only on retrieved data.
"""

tools = [
    get_job,
    get_applications,
    get_candidate,
    semantic_candidate_search,
]

llm_with_tools = llm.bind_tools(tools)


def discovery_node(
    state: DiscoveryState,
):

    messages = [
        SystemMessage(
            content=SYSTEM_PROMPT
        )
    ] + state["messages"]

    response = llm_with_tools.invoke(
        messages
    )

    return {
        "messages": [response]
    }

tools = [get_job,
        get_applications,
        get_candidate,
        semantic_candidate_search,
    ]
