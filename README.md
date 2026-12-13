
# AI Research & Fact-Checking Team

An intelligent multi-agent research system built using LangGraph and Groq. The system researches user questions, independently verifies research findings, and generates a final decision-oriented report.

## Key Features

- Multi-agent architecture using LangGraph.
- Automated web-based research.
- Independent fact-checking of research findings.
- Conditional retry mechanism when verification fails.
- Decision-making agent.
- Structured outputs using Pydantic.
- State-based workflow orchestration.
- Final research report generation.

## Architecture

User Research Question
        |
        v
Research Agent
        |
        v
Fact-Checker Agent
        |
        v
Verification Decision
        |
   +----+----+
   |         |
  Retry    Verified
   |         |
Research  Decision Agent
             |
             v
        Final Report

## Technology Stack

- Python
- LangGraph
- LangChain
- Groq LLM
- Pydantic
- Python-dotenv

## Project Structure

AI Research & Fact-Checking Team/
|
├── agents/
├── nodes/
├── config/
├── graph/
├── main.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md

## Workflow

1. User submits a research question.
2. Research Agent gathers relevant information.
3. Fact-Checker Agent evaluates the research findings.
4. LangGraph determines whether another research attempt is required.
5. Decision Agent processes verified findings.
6. The system generates a final research report.

## Installation

1. Clone the repository.
2. Create a Python virtual environment.
3. Install dependencies:

   pip install -r requirements.txt

4. Create a `.env` file using `.env.example`.
5. Add your Groq API key.

## Run

python main.py

## Environment Variables

GROQ_API_KEY

## Future Improvements

- Source credibility scoring.
- Citation-level verification.
- Improved claim extraction.
- Research report export to PDF.
- Human-in-the-loop verification.
