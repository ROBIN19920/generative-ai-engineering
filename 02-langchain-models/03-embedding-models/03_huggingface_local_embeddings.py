"""Create local sentence embeddings; model weights download on first run."""
from langchain_huggingface import HuggingFaceEmbeddings

embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
documents = ["LangChain connects models and application components.", "Embeddings represent text as numeric vectors."]
document_vectors = embeddings.embed_documents(documents)
query_vector = embeddings.embed_query("How can text be represented numerically?")
print(f"Document vectors: {len(document_vectors)}; dimensions: {len(document_vectors[0])}")
print(f"Query dimensions: {len(query_vector)}; preview: {query_vector[:8]}")
