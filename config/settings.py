import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from tavily import TavilyClient

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")

MODEL_NAME = "openai/gpt-oss-20b"


def get_llm():
    if not GROQ_API_KEY:
        raise ValueError("GROQ_API_KEY is missing from .env")

    return ChatGroq(
        model=MODEL_NAME,
        temperature=0,
        max_tokens=1024,
        api_key=GROQ_API_KEY
    )


def get_tavily_client():
    if not TAVILY_API_KEY:
        raise ValueError("TAVILY_API_KEY is missing from .env")

    return TavilyClient(api_key=TAVILY_API_KEY)
