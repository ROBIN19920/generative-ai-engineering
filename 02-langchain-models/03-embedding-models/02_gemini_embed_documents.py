"""Embed a small collection of documents using Gemini."""
import os
from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAIEmbeddings

load_dotenv()
if not os.getenv("GOOGLE_API_KEY"):
    raise RuntimeError("Missing GOOGLE_API_KEY. Add it to 02-langchain-models/.env.")
documents = ["Plants use sunlight in photosynthesis.", "The Moon orbits Earth.", "Python is a programming language."]
embeddings = GoogleGenerativeAIEmbeddings(model="gemini-embedding-001")
vectors = embeddings.embed_documents(documents)
print(f"Documents: {len(documents)}; vectors: {len(vectors)}; dimensions: {len(vectors[0])}")
