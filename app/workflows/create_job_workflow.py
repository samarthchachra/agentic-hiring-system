from langgraph.graph import START,END,StateGraph

from app.workflows.nodes.job_node import job_node,embedding_node,persistance_node
from app.workflows.state import HiringState

build = StateGraph(HiringState)

build.add_node(
    "job_generation",
    job_node
)

build.add_node(
    "embedding",
    embedding_node
)

build.add_node(
    "persist_job",
    persistance_node
)

build.add_edge(
    START,
    "job_generation"
)

build.add_edge(
    "job_generation",
    "embedding"
)

build.add_edge(
    "embedding",
    "persist_job"
)

build.add_edge(
    "persist_job",
    END
)

job_workflow = build.compile()