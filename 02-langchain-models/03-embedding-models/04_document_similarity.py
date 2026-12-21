"""Rank documents by cosine similarity using Gemini embeddings."""
import os
from dotenv import load_dotenv
from sklearn.metrics.pairwise import cosine_similarity
from langchain_google_genai import GoogleGenerativeAIEmbeddings

load_dotenv()
if not os.getenv("GOOGLE_API_KEY"):
    raise RuntimeError("Missing GOOGLE_API_KEY. Add it to 02-langchain-models/.env.")
documents = [
    "Photosynthesis lets plants turn light, water, and carbon dioxide into sugars.",
    "The Pacific Ocean is the largest ocean on Earth.",
    "Chlorophyll is a green pigment that helps plants absorb light for photosynthesis.",
    "Python supports functions, classes, and modules for software development.",
]
query = "How do plants use light to make food?"
embeddings = GoogleGenerativeAIEmbeddings(model="gemini-embedding-001")
document_vectors = embeddings.embed_documents(documents)
query_vector = embeddings.embed_query(query)
scores = cosine_similarity([query_vector], document_vectors)[0]
ranked = sorted(zip(scores, documents), reverse=True)
print(f"Query: {query}\n")
for rank, (score, document) in enumerate(ranked, start=1):
    print(f"{rank}. ({score:.3f}) {document}")
