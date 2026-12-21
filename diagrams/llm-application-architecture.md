# LLM application architecture

Document ingestion prepares a searchable knowledge store. At query time, the application embeds the question, retrieves relevant chunks, and supplies context to the language model.

```mermaid
flowchart LR
  U[User input] --> O[Application orchestration]
  D[Document storage] --> L[Document loader]
  L --> S[Text splitter]
  S --> E[Embedding model]
  E --> V[(Vector store)]
  O --> QE[Query embedding]
  QE --> R[Semantic retrieval]
  V --> R
  R --> C[Retrieved context]
  C --> O
  O --> M[Language model]
  M --> A[Generated response]
  A --> U
```
