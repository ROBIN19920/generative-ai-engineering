# Embedding models

An embedding model converts text into a numeric vector. The vector captures patterns of meaning learned by the model, allowing similar text to be located even when it uses different words. A vector's dimension is the number of numeric coordinates it contains; compare vectors only when they come from the same compatible model and configuration.

`embed_query()` creates a vector for a search query. `embed_documents()` creates vectors for a sequence of texts, typically when indexing a collection. The Gemini examples use the same `gemini-embedding-001` model for both. The local example uses `sentence-transformers/all-MiniLM-L6-v2` and may download model weights on first execution; it requires no API key for the public model.

Cosine similarity compares vector direction: values nearer 1 indicate more similar directions, while values near 0 indicate less alignment. The document-ranking example embeds the query and documents with Gemini, calculates cosine scores, and sorts the documents. Scores are useful for ranking, not calibrated probabilities. Embeddings power semantic search and RAG by retrieving relevant passages before a language model drafts an answer.

Gemini examples need `GOOGLE_API_KEY` and network access. The Hugging Face example runs inference locally after weights are available.
