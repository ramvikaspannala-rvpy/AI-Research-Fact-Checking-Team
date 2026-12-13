from config.settings import get_llm

llm = get_llm()

def decision_agent(question: str, research_report: str):

    prompt = f"""
    You are a business decision analyst.

    Original question:
    {question}

    Verified research:
    {research_report}

    Prepare a final report containing:
    1. Executive summary
    2. Key findings
    3. Opportunities
    4. Risks
    5. Final recommendation

    Do not introduce unsupported claims.
    """

    response = llm.invoke(prompt)

    return response.content