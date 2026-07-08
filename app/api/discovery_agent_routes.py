from fastapi import APIRouter
from pydantic import BaseModel
from pprint import pprint
from langchain_core.messages import HumanMessage
from langchain_core.runnables import RunnableConfig
from app.agents.candidate_discovery.candidate_discovery_graph import (
    candidate_discovery_graph,
)


router = APIRouter(
    prefix="/agents/discovery",
    tags=["Candidate Discovery Agent"],
)


class DiscoveryRequest(BaseModel):
    message: str


class DiscoveryResponse(BaseModel):
    session_id: int | None = None
    response: str


@router.post(
    "/chat",
    response_model=DiscoveryResponse,
)
def discovery_chat(
    request: DiscoveryRequest,
):
    
    result = candidate_discovery_graph.invoke(
        {
            "messages": [
                HumanMessage(content=request.message)
            ]
        },
        config=RunnableConfig(
            run_name="Candidate Discovery Agent"
        )
    )

    message = result["messages"][-1]

    if isinstance(message.content, str):
        response = message.content

    elif isinstance(message.content, list):

        response = "\n".join(
            block["text"]
            for block in message.content
            if block.get("type") == "text"
        )

    else:
        response = str(message.content)

    return DiscoveryResponse(
        response=response
    )