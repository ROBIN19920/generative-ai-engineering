"""Shared configuration helpers for the LangChain Chains examples."""
import os
from langchain_groq import ChatGroq
from dotenv import load_dotenv


def get_llm() -> ChatGroq:
    """Create a Groq chat model using the module environment configuration."""
    load_dotenv()
    api_key = os.getenv("GROQ_API_KEY")
    model = os.getenv("GROQ_MODEL")
    if not api_key:
        raise RuntimeError("GROQ_API_KEY is not set. Configure it in .env.")
    if not model:
        raise RuntimeError("GROQ_MODEL is not set. Configure it in .env.")
    return ChatGroq(model=model, temperature=0)
