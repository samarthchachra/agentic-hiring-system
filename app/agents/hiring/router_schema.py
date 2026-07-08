from typing import Literal

from pydantic import BaseModel


class RouterDecision(BaseModel):

    next_agent: Literal[
        "discovery",
        "shortlisting",
        "interview",
        "hiring_decision",
        "end",
    ]

    reasoning: str