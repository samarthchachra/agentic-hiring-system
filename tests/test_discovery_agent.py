from langchain_core.messages import HumanMessage

from app.agents.candidate_discovery.candidate_discovery_graph import (
    candidate_discovery_graph,
)

response = candidate_discovery_graph.invoke(
    {
        "messages": [
            HumanMessage(
                content="Show me the list of candidates who applied for Job 1."
            )
        ]
    }
)

print(response["messages"][-1].content)