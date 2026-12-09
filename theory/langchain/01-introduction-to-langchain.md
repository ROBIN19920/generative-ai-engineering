# Lecture 01 — Introduction to LangChain

> **Scope:** These notes capture concepts introduced in the CampusX lecture and add engineering interpretation where marked. The PDF workflow is described as a RAG-style design for clarity; the lecture introduces the workflow before formally developing the RAG terminology. This is conceptual documentation, not a working implementation.

## A. Learning objectives

After studying this note, you should be able to:

- Explain the difference between a language model and the framework used to assemble an application around it.
- Identify the components in a PDF question-answering workflow and describe what each one owns.
- Distinguish keyword matching, embedding-based semantic retrieval, and answer generation.
- Explain why document and query embeddings must be compatible for vector search.
- Describe how orchestration reduces integration and pipeline boilerplate without replacing the underlying services.
- Recognize common application patterns and name alternatives that may fit different requirements.

## B. What is LangChain?

LangChain is an open-source framework for composing applications that use large language models (LLMs). It provides building blocks and integrations for connecting model calls with prompts, data sources, retrievers, tools, and other application logic.

An **LLM** is a model that processes input tokens and generates output tokens. It provides capabilities such as language understanding and text generation, but it does not by itself define an application's data ingestion, retrieval policy, tool execution, persistence, user interface, or failure handling.

An **LLM application framework** helps engineers connect those parts into a repeatable application workflow. LangChain coordinates components; it does not itself replace the generative LLM, embedding model, or vector database. Those remain separate systems selected and operated according to application requirements.

## C. Why LangChain is needed

A useful LLM product commonly needs more than a model call. A PDF assistant, for example, has ingestion, parsing, chunking, indexing, retrieval, prompt construction, model invocation, and response delivery. Implementing every integration and hand-off directly can create repeated adapter code and tightly coupled logic.

The engineering challenges include:

- **Multiple interacting components:** each component has its own inputs, outputs, configuration, and failure modes.
- **Integration complexity:** file parsers, embedding services, databases, model APIs, and application code may expose different interfaces.
- **Pipeline orchestration:** ordering steps, passing data, handling branches, and propagating errors must be explicit.
- **Provider and model changes:** a provider, model, or database change can force edits across application code if assumptions are spread throughout it.
- **Boilerplate:** request formatting, response normalization, and repeated glue code distract from application-specific behavior.
- **Scale and maintainability:** an initially linear script can become difficult to test, observe, change, or extend as use cases and traffic grow.

An orchestration framework supplies reusable interfaces and composition patterns. It can reduce this glue work, but it does not eliminate design decisions: teams still choose components, validate their behavior, manage credentials and data, and address latency, cost, security, and reliability.

## D. PDF question-answering system — architecture

The diagram separates **indexing** (prepare a PDF collection) from **query-time answering**. In this RAG-style application, retrieval supplies relevant source passages to the generative model; retrieval and generation are distinct stages. A vector database stores and searches vector records, while an embedding model creates those vectors.

```mermaid
flowchart LR
    subgraph Indexing[Document indexing — usually performed when a PDF is added]
        U[PDF upload] --> S[Document storage]
        U --> L[PDF loader / text extraction]
        L --> C[Split text into chunks]
        C --> E[Embedding model]
        E --> V[(Vector database<br/>chunk vectors + metadata)]
        C -. chunk text and source metadata .-> V
    end

    subgraph Query[Question answering — performed for each question]
        Q[User question] --> QE[Embed question]
        QE --> R[Semantic retrieval]
        V --> R
        R --> X[Selected chunks]
        X --> P[Build prompt with context]
        Q --> P
        P --> G[Generative LLM]
        G --> A[Answer returned to user]
    end
```

1. **Upload and store:** accept a PDF and retain the original file or a durable reference to it. Storage preserves the source independently from the searchable index.
2. **Load:** a document loader extracts text and useful metadata such as page number and source filename. Scanned pages may require OCR; extraction quality affects every later step.
3. **Split:** divide extracted text into chunks sized for retrieval and model context. Chunk boundaries and overlap influence whether an answer-bearing passage stays coherent.
4. **Embed:** send each chunk to an embedding model, which returns a fixed-length numeric vector.
5. **Index:** store each vector with its chunk text or a retrievable reference and metadata in a vector database. The database's index and similarity behavior depend on the chosen implementation and configuration.
6. **Process a question:** receive the user's query and embed it with a compatible embedding model.
7. **Retrieve:** search the indexed vectors for candidates close to the query vector under the configured metric or retrieval strategy. A production design may also filter by metadata or combine semantic and lexical search.
8. **Construct context:** select and arrange retrieved passages, usually preserving source information, into the context sent to the model. Context limits may require ranking or trimming.
9. **Generate:** call a generative LLM with the question and selected context, often with instructions to ground its answer in the provided sources.
10. **Return:** deliver the answer, and where appropriate its source references, to the user.

**Engineering interpretation:** this architecture makes component ownership visible. Ingestion failures, poor chunking, retrieval misses, prompt limits, and unsupported model claims need different diagnostics; treating the entire workflow as a single “LLM response” hides those failure points.

## E. Keyword search vs. semantic search

**Keyword retrieval** looks for literal terms or lexical matches. If a PDF says “the device enters low-power mode after ten minutes,” a search for “low-power mode” may find it. A query such as “when does the gadget conserve battery?” may miss it if the exact terms are absent.

**Semantic retrieval** represents text as vectors and compares a query vector with document or chunk vectors. It can retrieve the low-power passage for the battery question because the wording differs while the underlying idea is related. It does not guarantee correctness: embeddings can miss nuance, and nearby vectors are not proof that a passage answers the question.

An **embedding** is a numeric representation produced from text by an embedding model. A vector search system compares representations using a configured similarity or distance measure, such as cosine similarity, dot product, or Euclidean distance. These measures and their indexing approximations are not interchangeable in every system; model choice, normalization, index configuration, and data quality all matter.

Semantic search is useful when users ask natural-language questions that paraphrase the source. Lexical search can still be better for exact identifiers, names, quoted phrases, or rare terms. Hybrid retrieval can combine both when the application needs semantic recall and exact-term matching.

## F. Understanding embeddings

An embedding model maps an input text to a vector with a fixed number of coordinates. For illustration only, a toy model might map “reset the router” to `[0.2, 0.7, -0.1]`; real embedding dimensions are larger and the coordinates are not human-readable labels. The vector is useful because a model trained for embeddings tends to place texts with related meanings near each other in its learned space.

If an embedding model outputs vectors in $d$ dimensions, each text is represented as a point in $\mathbb{R}^d$. A document chunk becomes a **document embedding**; the user's question becomes a **query embedding**. To compare them meaningfully, the query and indexed chunks should be embedded using compatible model behavior and dimensionality.

One common comparison is cosine similarity:

\[
\operatorname{cosine}(q, x) = \frac{q \cdot x}{\|q\|\,\|x\|}
\]

Here $q$ is the query vector and $x$ is a chunk vector. A larger cosine score often means a smaller angle between the vectors, but score ranges and ranking behavior depend on the metric and system. Other stores may use dot product or a distance such as Euclidean distance, with different conventions. The vector database performs or accelerates the configured comparison; it does not create semantic meaning independently of the embedding model.

The generative LLM has a different responsibility: it consumes a prompt and generates text. An embedding model encodes text for comparison; it does not write the final answer. They may be provided by the same vendor, but they are separate model capabilities and calls.

## G. Challenges in building LLM applications

The lecture highlights three broad challenges:

1. **Natural-language understanding and contextual generation.** Historically, making software interpret varied human language and produce useful contextual text was difficult. LLMs provide a powerful general-purpose capability, but application behavior still depends on prompt quality, relevant context, model limits, and evaluation.
2. **Computational infrastructure.** Hosting and serving capable models can require substantial compute, memory, deployment, and operations work. A hosted LLM API lets an application call a provider-managed model over a network, reducing the need to operate model-serving infrastructure. It introduces provider dependency, cost, latency, availability, data handling, and rate-limit considerations.
3. **Orchestrating components and tasks.** Applications must connect model calls to data, retrieval, tools, and state. An orchestration framework can provide reusable composition and integration patterns for this glue layer. It does not automatically make a workflow correct, secure, or scalable.

In this framing, an LLM API addresses access to model capability and serving infrastructure, while LangChain addresses parts of application composition. They solve different layers of the problem.

## H. Core LangChain capabilities

At a conceptual level, LangChain helps connect these concerns:

- **Chains and pipelines:** compose steps so the output of one operation can feed another, such as formatting a prompt, calling a model, and transforming its response.
- **Model/provider abstraction:** use common interfaces around supported model integrations, which can reduce provider-specific coupling. Abstraction does not make every provider's features, limits, output quality, or behavior identical.
- **Integrations and ecosystem:** connect models and other systems through packages and interfaces, including retrievers and vector stores.
- **Memory and conversation state:** make relevant prior interaction available to later turns. State has to be selected, stored, and managed; a framework does not imply that every conversation is automatically remembered forever.

These are capabilities, not a promise that every application needs every feature. Later lectures can study concrete APIs and implementations. This introduction intentionally avoids treating any specific class, package, or chain API as a permanent design contract.

## I. Applications of LangChain

- **Conversational chatbot:** route a customer question to a model, include recent turns, and call an order lookup tool when needed.
- **Knowledge assistant:** retrieve policy or product-document passages and provide a grounded answer with source references.
- **AI agent:** let a model choose among bounded tools, such as searching internal docs or creating a draft support ticket, with permissions and review suited to the action.
- **Workflow automation:** combine classification, extraction, validation, and an API call to triage incoming requests.
- **Summarization and research assistant:** collect selected source material, synthesize a concise summary, and retain links or citations for verification.

The framework is useful when the application benefits from explicit component composition. The appropriate architecture may be a fixed pipeline, a model with a small number of tools, or ordinary application code around a direct model API call.

## J. Alternatives to LangChain

- **LlamaIndex** provides building blocks for connecting data to LLM applications, including indexing and retrieval-oriented workflows. It can be considered when data ingestion and knowledge retrieval are central to the problem.
- **Haystack** provides components and pipelines for building search, retrieval, RAG, and agent applications. Its pipeline model supports composing steps and integrations.

These descriptions are introductory, not a ranking. Selection should follow the use case, integrations, deployment constraints, team familiarity, observability, and the framework's current capabilities. Frameworks also evolve, so verify current documentation before committing to an implementation.

## K. Engineering takeaways

- A model is one component in an LLM application; ingestion, retrieval, prompt construction, state, and delivery remain application responsibilities.
- Separate the indexing path from the query path. Embeddings are generally created for source chunks during indexing and for queries when searching.
- Retrieval finds candidate evidence; generation uses supplied context to produce an answer. Better generation cannot reliably repair missing or irrelevant evidence.
- Keep the embedding model, generative model, and vector database distinct in the architecture and operational plan.
- Orchestration can reduce glue code and make workflows easier to compose, but correctness, evaluation, security, cost, and reliability still require engineering work.
- Prefer the simplest workflow that meets the product's needs, and preserve enough source metadata to inspect retrieval and support grounded answers.

## L. Questions for self-assessment

1. What problem does LangChain address, and which application components does it not replace?
2. How can semantic retrieval find a useful passage when the query and passage use different words?
3. What does an embedding model return, and how does that output differ from a generated answer?
4. What role does a vector database play in a PDF question-answering system?
5. Describe the difference between retrieval and generation in the query path.
6. Which infrastructure problem can a hosted LLM API reduce, and what operational tradeoffs remain?
7. Why is orchestration useful when an application connects loaders, embeddings, retrieval, and an LLM?
8. What does a chain or pipeline represent conceptually?
9. What does conversation memory or state make possible, and what should an engineer decide about it?
10. Name two alternatives to LangChain and describe their broad application focus without ranking them.

### Answer key

1. LangChain helps compose and integrate LLM application components. It does not itself supply or replace the underlying generative model, embedding model, vector database, or complete product infrastructure.
2. The embedding model maps text to vectors so related meanings can be close under the configured comparison even when the words differ. This improves matching opportunities but does not ensure relevance or correctness.
3. It returns a fixed-length numeric vector representing text for comparison. A generative LLM instead produces output text from an input prompt.
4. It stores vector records (often with chunk text or references and metadata) and supports similarity-based candidate search under a chosen metric and index configuration.
5. Retrieval selects candidate source material relevant to the query. Generation sends the query and selected context to a generative model to produce a response.
6. A hosted API can reduce the need to provision and operate model-serving compute. The application still must handle provider dependency, latency, cost, availability, rate limits, and data handling.
7. It provides reusable interfaces and workflow composition that can reduce repeated integration and hand-off code. It does not remove the need to choose components or validate the workflow.
8. An ordered or otherwise composed set of operations where data flows between steps, such as prompt preparation, model invocation, and output handling.
9. State makes selected prior interaction available to later turns. Engineers must decide what to retain, where and for how long to store it, how to scope it, and how to respect privacy and context limits.
10. LlamaIndex focuses on connecting data to LLM applications, especially indexing and retrieval workflows; Haystack offers components and pipelines for search, RAG, and agent applications. Suitability depends on current requirements and capabilities.

## References

- [CampusX — Introduction to LangChain (Lecture 01)](https://www.youtube.com/watch?v=nlz9j-r0U9U) — learning reference for the introductory concepts and PDF assistant walkthrough.
- [LangChain documentation — Learn](https://docs.langchain.com/oss/python/learn) — tutorials and conceptual guides for current LangChain use cases.
- [LangChain documentation — Embedding model integrations](https://docs.langchain.com/oss/python/integrations/embeddings) — embedding concepts, comparisons, and integrations.
- [LlamaIndex documentation](https://docs.llamaindex.ai/en/stable/) — framework documentation.
- [Haystack documentation](https://docs.haystack.deepset.ai/) — framework overview and pipeline concepts.
