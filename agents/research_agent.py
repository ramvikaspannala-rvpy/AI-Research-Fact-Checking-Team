from config.settings import get_llm, get_tavily_client

llm = get_llm()
tavily = get_tavily_client()


def research_agent(question: str):

    search_response = tavily.search(
        query=question,
        search_depth="basic",
        max_results=3,
        include_raw_content=False
    )

    results = search_response.get("results", [])

    if not results:
        return {
            "research_report": "Insufficient web search results.",
            "web_evidence": ""
        }

    research_context = []

    for index, result in enumerate(results, start=1):

        content = result.get("content", "")[:700]

        source = f"""
SOURCE {index}
Title: {result.get("title", "Unknown")}
URL: {result.get("url", "Unavailable")}
Content: {content}
"""

        research_context.append(source)

    context = "\n".join(research_context)

    prompt = f"""
You are a professional research analyst.

Research Question:
{question}

Web Evidence:
{context}

Instructions:
- Use only the provided web evidence.
- Prioritize official and reliable sources.
- Do not invent facts, dates or sources.
- Distinguish confirmed facts from uncertain information.
- Include actual source URLs.
- If evidence is insufficient, say so.
- Keep the report concise.

Prepare a report containing:
1. Important Findings
2. Supporting Evidence
3. Opportunities
4. Risks
5. Sources and References
"""

    response = llm.invoke(prompt)

    return {
        "research_report": response.content,
        "web_evidence": context
    }
