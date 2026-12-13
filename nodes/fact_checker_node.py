from graph.state import ResearchState
from agents.fact_checker_agent import fact_checker_agent

def fact_checker_node(state: ResearchState):

    if not state["web_evidence"].strip():
        return {
            "verification_result": (
                "STATUS: FAIL\n"
                "REASON: No original web evidence is available."
            ),
            "verified": False
        }

    result = fact_checker_agent(
        state["research_report"],
        state["web_evidence"]
    )

    status_line = next(
        (
            line.strip()
            for line in result.splitlines()
            if line.strip().upper().startswith("STATUS:")
        ),
        ""
    )

    is_verified = status_line.upper() == "STATUS: PASS"

    return {
        "verification_result": result,
        "verified": is_verified
    }
