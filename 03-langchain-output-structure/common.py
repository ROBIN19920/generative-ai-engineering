"""Shared Groq configuration for module examples."""
import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

def get_llm():
    load_dotenv()
    model = os.getenv("GROQ_MODEL")
    if not os.getenv("GROQ_API_KEY") or not model:
        raise RuntimeError("Set GROQ_API_KEY and GROQ_MODEL in .env")
    return ChatGroq(model=model, temperature=0)
