from langgraph.graph import StateGraph
from langgraph.graph import START, END

from langgraph.prebuilt import (
    ToolNode,
    tools_condition,
)

from app.agents.candidate_discovery.candidate_discovery_state import (
    DiscoveryState,
)
from app.agents.hiring.hiring_state import HiringState

from app.agents.candidate_discovery.candidate_discovery_nodes import (
    discovery_node,
    update_discovery_state_node,
    tools,
)

builder = StateGraph(
    HiringState
)

# Nodes
builder.add_node(
    "agent",
    discovery_node,
)

builder.add_node(
    "tools",
    ToolNode(tools),
)

builder.add_node(
    "update_state",
    update_discovery_state_node,
)

# Edges
builder.add_edge(
    START,
    "agent",
)

builder.add_conditional_edges(
    "agent",
    tools_condition,
    {
        "tools": "tools",
        "__end__": END,
    },
)

builder.add_edge(
    "tools",
    "update_state",
)

builder.add_edge(
    "update_state",
    "agent",
)

candidate_discovery_graph = (
    builder.compile()
)