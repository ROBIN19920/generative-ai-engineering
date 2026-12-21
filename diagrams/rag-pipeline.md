# Retrieval-augmented generation pipeline

```mermaid
flowchart LR
  subgraph Ingestion[Knowledge ingestion]
    D[Knowledge documents] --> L[Load and split]
    L --> E[Create embeddings]
    E --> V[(Vector store)]
  end
  Q[User question] --> QE[Embed query]
  QE --> R[Retrieve relevant chunks]
  V --> R
  R --> C[Assemble question and context]
  Q --> C
  C --> M[Language model]
  M --> A[Generated response]
```
