from typing import TypedDict


class ResearchState(TypedDict):
    question: str
    web_evidence: str
    research_report: str
    verification_result: str
    verified: bool
    retry_count: int
    final_report: str
    error: str
