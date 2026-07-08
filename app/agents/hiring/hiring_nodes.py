from langchain_core.messages import SystemMessage,AIMessage
from langchain_core.prompts import ChatPromptTemplate

from app.agents.hiring.hiring_state import HiringState
from app.agents.hiring.router_schema import RouterDecision
from app.prompts.router_prompt import ROUTER_PROMPT
from app.services.llm.mistral_service import llm


structured_llm = llm.with_structured_output(
    RouterDecision
)


prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            ROUTER_PROMPT + """

Current Workflow Context

Last Executed Agent:
{last_agent}

Last Agent Response:
{last_response}

Current Workflow State

Recommended Candidates:
{recommended_candidates}

Shortlisted Candidates:
{shortlisted_candidates}
"""
        ),
        (
            "human",
            """
Recruiter Request:

{message}
"""
        ),
    ]
)


chain = prompt | structured_llm


def router_node(
    state: HiringState,
):
    print("=" * 80)

    print(type(state["messages"][-1]))

    print(state["messages"][-1].content)

    print("=" * 80)
    
    result = chain.invoke(
        {
            "message":
            state["messages"][0].content,
            "last_agent": state["current_agent"],
            "last_response": (
                state["messages"][-1].content
                if isinstance(state["messages"][-1], AIMessage)
                else ""
            ),
            "recommended_candidates": state["recommended_candidates"],
            "shortlisted_candidates": state["shortlisted_candidates"],
        }
    )

    return {
        "next_agent":
            result.next_agent
    }

def route(
    state: HiringState,
):
    print("=" * 50)
    print("Routing to:", state["next_agent"])
    print("=" * 50)
    return state["next_agent"]