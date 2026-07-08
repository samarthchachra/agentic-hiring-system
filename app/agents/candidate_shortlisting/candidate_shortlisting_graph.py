from langgraph.graph import StateGraph
from langgraph.graph import START, END
from langgraph.prebuilt import ToolNode
from langgraph.prebuilt import tools_condition

from .candidate_shortlisting_state import (
    CandidateShortlistingState,
)
from app.agents.hiring.hiring_state import HiringState

from .candidate_shortlisting_nodes import (
    chatbot,
    tools,
)

builder = StateGraph(
    HiringState
)

builder.add_node(
    "chatbot",
    chatbot,
)

builder.add_node(
    "tools",
    ToolNode(tools),
)

builder.add_edge(
    START,
    "chatbot",
)

builder.add_conditional_edges(
    "chatbot",
    tools_condition,
)

builder.add_edge(
    "tools",
    "chatbot",
)

builder.add_edge(
    "chatbot",
    END,
)

candidate_shortlisting_graph = (
    builder.compile()
)