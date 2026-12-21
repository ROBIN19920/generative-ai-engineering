# What is LangChain?

LangChain is a framework for building applications that use large language models. It supplies reusable interfaces and components that connect a model to prompts, data, other processing steps, conversation history, and tools.

## Why it exists

A model API by itself accepts an input and returns an output. Useful applications commonly need additional work around that call: preparing documents, finding relevant information, formatting instructions, combining outputs, or retaining context. Implementing and coordinating each step independently makes applications harder to build and adapt.

LangChain provides orchestration building blocks and integrations to help compose these steps. Its model interfaces reduce the need for application logic to depend on one provider's API or response format. This supports switching providers when requirements change, though provider-specific capabilities may still differ.

## Application architecture

A typical LLM-powered application receives a user request, prepares model input, optionally retrieves information or invokes other components, and returns a generated response. In a knowledge-grounded application, documents are loaded and split into chunks, embedded, and stored. At query time, semantically relevant chunks are retrieved and included as context for the language model.

See [LLM application architecture](../diagrams/llm-application-architecture.md) and [RAG pipeline](../diagrams/rag-pipeline.md) for the distinct ingestion and query-time paths.

## Use cases and alternatives

LangChain can support conversational applications, question answering over documents, and workflows that combine model calls and tools. LlamaIndex and Haystack are alternatives for building LLM applications, including applications centered on connecting models to data. Framework choice depends on the application's needs and the integrations and workflow patterns it requires.
