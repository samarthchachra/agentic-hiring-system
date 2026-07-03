from langchain_core.messages import HumanMessage

from app.agents.candidate_shortlisting.candidate_shortlisting_graph import (
    candidate_shortlisting_graph,
)

result = candidate_shortlisting_graph.invoke(
    {
        "messages": [
            HumanMessage(
                content="Shortlist candidates 71, 72 and 75 for job 3."
            )
        ]
    }
)

print(result["messages"][-1].content)