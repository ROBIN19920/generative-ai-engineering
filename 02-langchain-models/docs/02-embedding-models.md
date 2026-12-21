# Embedding models

An embedding is a fixed-length numeric representation of text. An embedding model learns to place texts with related meaning near one another in vector space. This lets retrieval systems find conceptually relevant documents even when query and document wording differs.

Use `embed_documents(texts)` to create vectors for a corpus and `embed_query(text)` to represent the user's query. For a coherent comparison, use one model and compatible settings for both. The vector length is the model's dimensionality; it is not a quality score. Cosine similarity compares the angle between vectors and is often used to rank nearby meanings.

Cloud embeddings such as Gemini require API credentials and a network call. Local models such as `all-MiniLM-L6-v2` run on the machine after weights are downloaded. Both approaches support semantic search: store document vectors, embed each incoming query, and retrieve the closest passages. In RAG, those passages become grounded context supplied to a generative model.
