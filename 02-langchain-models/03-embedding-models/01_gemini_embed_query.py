"""Embed one search query using Gemini."""
import os
from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAIEmbeddings

load_dotenv()
if not os.getenv("GOOGLE_API_KEY"):
    raise RuntimeError("Missing GOOGLE_API_KEY. Add it to 02-langchain-models/.env.")
embeddings = GoogleGenerativeAIEmbeddings(model="gemini-embedding-001")
vector = embeddings.embed_query("How do plants convert sunlight into energy?")
print(f"Dimensions: {len(vector)}")
print(f"Preview: {vector[:8]}")
