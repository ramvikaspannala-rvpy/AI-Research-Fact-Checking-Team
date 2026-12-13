from config.settings import get_llm

llm = get_llm()


def fact_checker_agent(
    research_report: str,
    web_evidence: str
):

    prompt = f"""
You are an independent fact-checking analyst.

Research Report:
{research_report}

Original Web Evidence:
{web_evidence}

Your responsibilities:
1. Identify the important factual claims.
2. Compare each claim against the original web evidence.
3. Check whether the sources actually support the claims.
4. Identify unsupported, contradictory or fabricated information.
5. Do not trust the research report blindly.

Verification rules:
- PASS only if the important claims are supported.
- FAIL if important claims are unsupported or contradicted.
- FAIL if the original evidence is missing or insufficient.
- Do not invent supporting evidence.

Return exactly this format:

STATUS: PASS
REASON: Explain why the important claims are supported.

OR

STATUS: FAIL
REASON: Explain what evidence is missing or incorrect.
"""

    response = llm.invoke(prompt)

    return response.content
