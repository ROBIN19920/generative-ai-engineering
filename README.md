# Introduction to LangChain

LangChain is a framework for composing applications that use large language models (LLMs). It provides common interfaces and orchestration building blocks for connecting models with prompts, data sources, conversation context, and tools.

An LLM application often needs more than a model call: it may need to load private documents, retrieve relevant passages, format a prompt, preserve conversation context, or call an external tool. LangChain helps coordinate those steps and offers integrations across model providers, making application logic easier to assemble and adapt.

## Core components

| Component | Responsibility |
| --- | --- |
| Models | Provide standardized interaction with language and embedding models. |
| Prompts | Structure instructions and inputs, including reusable placeholders and examples. |
| Chains | Connect processing steps so outputs feed later steps. |
| Indexes | Load, prepare, store, and retrieve information from external knowledge sources. |
| Memory | Make prior conversation context available to later interactions. |
| Agents | Select tools and perform multi-step work in response to a request. |

These are distinct capabilities. An application combines the components it needs; it does not have to use all six.

## High-level architecture

```mermaid
flowchart LR
  U[User question] --> P[Prompt and application orchestration]
  D[Knowledge documents] --> L[Document loader]
  L --> S[Text splitter]
  S --> E[Embedding model]
  E --> V[(Vector store)]
  P --> QE[Query embedding]
  QE --> R[Semantic retrieval]
  V --> R
  R --> C[Relevant context]
  C --> P
  P --> M[Language model]
  M --> A[Generated response]
  A --> U
```

The diagram shows a common retrieval-augmented pattern. Some applications use a simpler direct model call, and the indexing path can happen before a user query.

## Documentation navigation

- [What is LangChain?](concepts/01-what-is-langchain.md)
- [Why LangChain is needed](concepts/02-why-langchain-is-needed.md)
- [Semantic search and RAG](concepts/03-semantic-search-and-rag.md)
- [The six core components](concepts/04-six-core-components.md)

## Diagrams

- [LLM application architecture](diagrams/llm-application-architecture.md)
- [Semantic search flow](diagrams/semantic-search-flow.md)
- [RAG pipeline](diagrams/rag-pipeline.md)
- [LangChain components overview](diagrams/langchain-components-overview.md)
- [Chains workflow](diagrams/chains-workflow.md)
- [Memory workflow](diagrams/memory-workflow.md)
- [Agent and tool interaction](diagrams/agent-tool-interaction.md)

## Concepts covered

This section introduces LangChain's purpose, model-independent orchestration, LLM application architecture, document ingestion, embeddings, keyword and semantic search, retrieval-augmented generation, and the responsibilities of models, prompts, chains, indexes, memory, and agents. Examples include private company policy retrieval, customer support classification, translation and summarization, feedback routing, travel planning, and calculator or weather tools.
