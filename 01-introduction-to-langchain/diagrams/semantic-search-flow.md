# Semantic search flow

```mermaid
flowchart TB
  subgraph Indexing
    D[Documents] --> C[Document chunks]
    C --> E[Embedding generation]
    E --> V[(Vector storage)]
  end
  Q[User query] --> QE[Query embedding]
  QE --> S[Similarity-based retrieval]
  V --> S
  S --> R[Relevant document chunks]
```
