from fastapi import APIRouter
from pydantic import BaseModel

from langchain_core.messages import HumanMessage
from langchain_core.runnables import RunnableConfig

from app.agents.candidate_shortlisting.candidate_shortlisting_graph import (
    candidate_shortlisting_graph,
)


router = APIRouter(
    prefix="/agents/shortlisting",
    tags=["Candidate Shortlisting Agent"],
)


class ShortlistingRequest(BaseModel):
    message: str


class ShortlistingResponse(BaseModel):
    response: str


def extract_message_content(message) -> str:

    if isinstance(message.content, str):
        return message.content

    if isinstance(message.content, list):
        return "\n".join(
            block["text"]
            for block in message.content
            if block.get("type") == "text"
        )

    return str(message.content)


@router.post(
    "/chat",
    response_model=ShortlistingResponse,
)
def shortlisting_chat(
    request: ShortlistingRequest,
):

    result = candidate_shortlisting_graph.invoke(
        {
            "messages": [
                HumanMessage(
                    content=request.message,
                )
            ]
        },
        config=RunnableConfig(
            run_name="Candidate Shortlisting Agent",
            tags=[
                "candidate-shortlisting",
            ],
        ),
    )

    return ShortlistingResponse(
        response=extract_message_content(
            result["messages"][-1]
        )
    )