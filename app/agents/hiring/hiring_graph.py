from langgraph.graph import (
    StateGraph,
    START,
    END,
)

from app.agents.hiring.hiring_state import HiringState

from app.agents.hiring.hiring_nodes import (
    router_node,route
)


from app.agents.candidate_discovery.candidate_discovery_graph import (
    candidate_discovery_graph,
)

from app.agents.candidate_shortlisting.candidate_shortlisting_graph import (
    candidate_shortlisting_graph,
)


builder = StateGraph(HiringState)

builder.add_node(
    "router",
    router_node,
)

builder.add_node(
    "discovery",
    candidate_discovery_graph,
)

builder.add_node(
    "shortlisting",
    candidate_shortlisting_graph,
)

builder.add_edge(
    START,
    "router",
)

builder.add_conditional_edges(
    "router",
    route,
    {
        "discovery": "discovery",
        "shortlisting": "shortlisting",
        "__end__": END,
    },
)

builder.add_edge(
    "discovery",
    "router",
)

builder.add_edge(
    "shortlisting",
    "router",
)

hiring_graph = builder.compile()