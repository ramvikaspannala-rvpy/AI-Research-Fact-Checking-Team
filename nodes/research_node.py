from graph.state import ResearchState
from agents.research_agent import research_agent

def research_node(state: ResearchState):

    result = research_agent(state["question"])

    return {
        "research_report": result["research_report"],
        "web_evidence": result["web_evidence"],
        "retry_count": state["retry_count"] + 1,
        "error": ""
    }