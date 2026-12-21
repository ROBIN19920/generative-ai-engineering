# Semantic search and retrieval-augmented generation

## From documents to embeddings

Document loaders bring source content into an application. Text splitters divide long documents into smaller chunks so relevant passages can be represented and retrieved. An embedding model converts each text chunk into a numeric vector. The vectors and associated text are stored in a vector store.

At query time, the user's question is also converted into a vector. Semantic retrieval compares that query vector with stored vectors and returns chunks that are similar in meaning. This can find relevant content even when the query and document use different words.

| Search approach | What it matches | Example limitation |
| --- | --- | --- |
| Keyword search | Terms or tokens appearing in the query and text | May miss a relevant passage that uses different wording. |
| Semantic search | Similarity in represented meaning | Depends on the embedding representation and stored content. |

Embedding models take text as input and produce vectors; language models take text as input and generate text. Embeddings support semantic retrieval, while language models compose responses.

See the [semantic search flow](../diagrams/semantic-search-flow.md) for the indexing and query paths.

## Retrieval-augmented generation (RAG)

RAG combines retrieval from an external knowledge source with language-model generation. It is useful when answers need information that is not available in the model's pretrained knowledge, such as private company policies.

1. **Ingest knowledge:** load documents, split them into chunks, create embeddings, and store the vectors.
2. **Retrieve at query time:** embed the user's question and find relevant chunks.
3. **Assemble context:** provide the retrieved text and question to the language model.
4. **Generate a response:** the model uses the supplied context to formulate an answer.

The retrieved passages give the model relevant source material; the model generates the response. RAG therefore connects a language model to external information without treating the vector store as the response generator.

See the [RAG pipeline](../diagrams/rag-pipeline.md) and the [indexes component](04-six-core-components.md#indexes).
