from langgraph.graph import StateGraph, START, END
from graph.state import ResearchState
from nodes.research_node import research_node
from nodes.fact_checker_node import fact_checker_node
from nodes.decision_node import decision_node


MAX_RESEARCH_ATTEMPTS = 2


def verification_router(state: ResearchState):

    if state["verified"]:
        return "decision"

    if state["retry_count"] < MAX_RESEARCH_ATTEMPTS:
        return "research"

    return "decision"


def build_graph():

    workflow = StateGraph(ResearchState)

    workflow.add_node("research", research_node)
    workflow.add_node("fact_checker", fact_checker_node)
    workflow.add_node("decision", decision_node)

    workflow.add_edge(START, "research")

    workflow.add_edge("research", "fact_checker")

    workflow.add_conditional_edges(
        "fact_checker",
        verification_router,
        {
            "research": "research",
            "decision": "decision"
        }
    )

    workflow.add_edge("decision", END)

    return workflow.compile()
