from graph.state import ResearchState
from agents.decision_agent import decision_agent


def decision_node(state: ResearchState):

    if not state["verified"]:

        return {
            "final_report": (
                "Research could not be verified.\n\n"
                "No final recommendation has been generated.\n\n"
                f"Verification result: {state['verification_result']}"
            ),
            "error": "Research failed verification."
        }

    result = decision_agent(
        state["question"],
        state["research_report"]
    )

    return {
        "final_report": result,
        "error": ""
    }
