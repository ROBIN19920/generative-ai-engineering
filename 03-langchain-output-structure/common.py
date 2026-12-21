"""Shared Groq configuration and source text for module examples."""
import os
from langchain_groq import ChatGroq
from dotenv import load_dotenv

SMARTPHONE_REVIEW = (
    "Samsung Galaxy S24 Ultra review: The titanium frame feels premium and the "
    "display is bright and smooth. The 200 MP camera captures detailed photos, "
    "and the S Pen is useful for notes. Battery life is strong for a full day, "
    "but the phone is expensive, large, and heavy. Low-light photos can be "
    "inconsistent. Overall, it is a powerful phone for productivity and photography."
)

def get_llm() -> ChatGroq:
    """Create a deterministic Groq chat model from environment configuration."""
    load_dotenv()
    model = os.getenv("GROQ_MODEL")
    if not os.getenv("GROQ_API_KEY") or not model:
        raise RuntimeError("Set GROQ_API_KEY and GROQ_MODEL in .env")
    return ChatGroq(model=model, temperature=0)
