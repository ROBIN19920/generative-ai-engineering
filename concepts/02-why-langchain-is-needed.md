# Why LangChain is needed

An LLM-powered application is usually a system of connected steps rather than a single model request. The application must prepare inputs, coordinate model calls, and may need to use external knowledge or tools.

## Beyond a model call

Applications commonly need to:

- Load information from files or other knowledge sources and split it into usable text chunks.
- Find useful passages for a question, even when the wording differs from the source.
- Format model instructions and user input consistently.
- Pass one processing stage's output into the next.
- Preserve conversation context across separate requests.
- Call tools when a task requires an operation or current external information.

Without orchestration, application code must connect these responsibilities and handle each model provider's interface. LangChain offers reusable component interfaces and integrations that help organize this work and make provider changes more manageable.

## Example: answering a policy question

A pretrained model does not automatically know a company's private policy documents. The application can load policy files, split them into chunks, embed those chunks, and save the vectors in a vector store. When an employee asks a question, a retriever finds relevant chunks; the application supplies them to the language model with the question. The model then generates an answer grounded in the supplied material.

This pattern is [retrieval-augmented generation](03-semantic-search-and-rag.md). The relevant architecture and component responsibilities are shown in the [RAG pipeline](../diagrams/rag-pipeline.md) and [component overview](../diagrams/langchain-components-overview.md).
