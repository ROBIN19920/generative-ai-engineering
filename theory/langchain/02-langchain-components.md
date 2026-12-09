# Understanding the LangChain Ecosystem and Its Core Components

> **Scope:** This note explains the six conceptual components introduced in Lecture 02. It is a theory guide, not a practical implementation. The component labels and memory patterns reflect the lecture's teaching model; LangChain APIs and architecture have evolved, so current documentation is linked separately in [Technical references](#n-technical-references).

## A. Learning objectives

After studying this lecture, an engineer should be able to:

- Describe the purpose of models, prompts, chains, memory, indexes, and agents, and explain why an application may use only a subset of them.
- Separate model-provider integration from product rules and business logic.
- Choose between dynamic templates, role-based messages, and few-shot examples for different prompting needs.
- Explain sequential, parallel, and conditional workflow execution, including how data passes between stages.
- Trace private documents from ingestion through retrieval to answer generation.
- Compare the four memory patterns introduced in the lecture and reason about their context, cost, and persistence tradeoffs.
- Describe how an agent selects tools, handles their results, and returns an answer, including failure cases.
- Relate the lecture's historical component vocabulary to current LangChain model, runnable, retrieval, state, and agent concepts.

## B. Introduction and context

LangChain exists to help engineers assemble applications around language models. A model call is only one part of a product: applications also need to prepare inputs, connect data and tools, coordinate steps, preserve selected state, and return useful results.

LangChain provides abstractions and integrations for these recurring tasks. Knowing the components before implementation helps an engineer assign clear responsibilities, select only the pieces a use case needs, and identify where provider-specific behavior or application policy belongs.

This lecture is conceptual. It introduces no practical implementation, and the examples below are original illustrations of the described patterns rather than runnable code.

## C. Overview of the six components

The lecture groups common LLM application responsibilities into six components:

1. **Models** — interpret input, generate language, or encode text as vectors, depending on the model type.
2. **Prompts** — shape model input with instructions, messages, examples, and request-specific values.
3. **Chains** — coordinate predefined operations and pass data between them.
4. **Memory** — make selected information from earlier interactions available later.
5. **Indexes** — prepare and search external data so an application can provide relevant context.
6. **Agents** — use a model to choose among available tools and continue based on tool results.

These are conceptual responsibilities, not a required checklist. A one-shot text classifier may need a model and a prompt, but no index, persistent memory, or agent. A document assistant may use retrieval and state while following a fixed workflow. An agent is appropriate only when model-directed tool choice adds value. When used, its model/tool-selection loop is a bounded part of the surrounding application workflow: the loop receives a task, selects and observes tools, then returns a result to the workflow, which remains responsible for the rest of the request and response lifecycle.

```mermaid
flowchart LR
    U[User request] --> W[Surrounding application workflow]
    W --> P[Prompt construction]
    P --> M[Model]
    M --> W
    W --> O[Application response]
    C[Chain or workflow] -. coordinates .-> W
    X[Indexes and retrieval] -. selected context .-> P
    S[Memory or conversation state] -. relevant history .-> P
    W -->|only when tool choice is needed| A[Optional agent loop]
    A --> AM[Agent model call]
    AM -->|tool call| T[Tools and external systems]
    T -->|tool result| A
    AM -->|final result| W
```

The arrows show common relationships, not a mandatory execution graph. The optional agent loop handles model-directed tool selection inside the broader workflow. An application can use a fixed chain without an agent, or an agent without a document index.

## D. Models

### Why model abstraction matters

Providers expose different APIs, authentication schemes, model names, request options, response formats, rate limits, and capabilities. Even models that accept similar prompts may differ in tool calling, structured output, context length, streaming, latency, or output behavior.

A standardized model interface gives application code a common way to invoke supported models and receive results. This can make experimentation and provider changes easier because some integration details stay behind an adapter. It does not make providers interchangeable in every respect: a change still requires checking capabilities, output quality, limits, cost, safety behavior, and configuration.

Keep provider integration at a boundary. Application business logic should express product rules—such as which documents a user may access or what counts as an acceptable decision—without depending on a provider's raw request schema. A provider adapter can translate to the selected API, while explicit application policy remains testable and auditable. This separation reduces the reach of a provider change and makes failures easier to localize.

### Language models and embedding models

The lecture's “Models” component includes two distinct model families:

| Characteristic | Language Models | Embedding Models |
|---|---|---|
| Input | Text | Text |
| Output | Generated text | Numerical vectors |
| Primary purpose | Generation | Semantic representation |
| Common use cases | Chatbots, agents | Semantic search, retrieval |

Language models support natural-language generation, such as explaining a policy or drafting a response. Embedding models convert text into vector representations that can be compared for search. They serve different purposes and are not interchangeable: an embedding vector is not a user-facing answer, and a generative response is not a drop-in semantic index. A system may obtain these capabilities from different models and providers.

## E. Prompts

A prompt is the input supplied to a language model. For a chat model, that input is often a structured sequence of messages, each with a role and content. Prompt design shapes what the model is asked to do and what context it receives; it cannot guarantee that a model will follow instructions perfectly.

### Dynamic and reusable prompt templates

**Concept:** A template defines stable instructions with named fields filled from each request. For example, a support template can include `{product_name}` and `{customer_question}`.

**Problem solved:** Repeatedly assembling nearly identical prompt strings by hand leads to duplicated text, inconsistent instructions, and formatting errors. A template keeps shared wording in one place and makes required inputs explicit.

**Original example:** A travel service uses “Summarize the cancellation rules for `{booking_type}` in `{locale}` for this itinerary: `{itinerary}`.” Each request supplies the itinerary and language while the task structure remains consistent.

**Production use:** Use templates for stable task instructions with request-specific fields, such as classifying support tickets, extracting invoice fields, or generating a response draft. Validate and escape untrusted inputs appropriately; template substitution is not a security boundary.

### Role-based prompts

**Concept:** Assign messages to roles such as system/developer instructions, user input, assistant history, or tool output. The role communicates the intended function of each message to a chat model.

**Problem solved:** Flattening all information into one string makes it harder to distinguish durable behavior instructions from the current request, earlier turns, and external data.

**Original example:** A data assistant receives a system instruction to answer only from supplied tables, a user message asking for quarterly returns, and a separate tool message containing query results.

**Production use:** Use role separation in chat applications and tool workflows where trusted instructions, user-controlled content, conversation history, and machine-produced results should remain distinguishable. Roles help structure input; they are not, by themselves, access control or prompt-injection protection.

### Few-shot prompting

**Concept:** Include a small set of input/output examples that demonstrate the expected task and output pattern before the new input.

**Problem solved:** A verbal instruction may not fully specify a nuanced label boundary, tone, or formatting pattern. Examples can make that pattern concrete without updating model weights.

**Original example:** For classifying help requests, show examples such as “I was charged twice” → `billing`, and “The export button is missing” → `product_issue`, followed by the new message to classify.

**Production use:** Use a carefully selected set of representative examples when a task has subtle categories or a strict response style. Examples consume context tokens and can bias results; select, version, and evaluate them rather than assuming that more examples always help.

| Approach | What changes per request? | Main benefit | Main tradeoff | Example fit |
|---|---|---|---|---|
| Dynamic template | Values inserted into stable instructions | Reuse and consistent formatting | Variable completeness and prompt versioning must be managed | Ticket classification |
| Role-based messages | Content is separated by message role | Clearer separation of instructions, user input, history, and tool output | Roles do not enforce permissions or eliminate injection risks | Chat with tool results |
| Few-shot examples | Demonstrations accompany the task input | Shows the desired mapping or output style | Uses context budget and may bias the model | Nuanced label assignment |

These techniques can be combined: a role-based prompt can contain a reusable template and a few selected examples.

## F. Chains

In the lecture's framing, a **chain** is a predefined multi-stage workflow that connects operations. One stage's output becomes another stage's input. A chain may include prompts, models, ordinary functions, retrievers, or other services; the point is explicit data flow rather than a special kind of model.

Chains reduce manual integration by giving workflow steps clear inputs and outputs and by coordinating their execution. This makes a known process easier to inspect and change than scattered calls embedded in unrelated application code. Error handling, validation, retries, and observability still need deliberate design.

### Sequential chain

Run one stage after another, passing each result forward. For the lecture's translation-and-summary example, translate an English passage into Hindi, then summarize the Hindi translation.

```mermaid
flowchart LR
    I[English passage] --> T[Translate to Hindi]
    T --> H[Hindi translation]
    H --> S[Summarize in Hindi]
    S --> O[Hindi summary]
```

Sequential execution fits dependent tasks: the summarizer cannot run until the translation exists. Each stage should define the expected output contract for the next one.

### Parallel chain

Run independent branches at the same time, then combine their outputs. For example, generate separate operations, customer-support, and revenue reports from their respective data, then synthesize an executive overview.

```mermaid
flowchart LR
    I[Reporting request] --> O[Operations report]
    I --> C[Support report]
    I --> R[Revenue report]
    O --> S[Combine findings]
    C --> S
    R --> S
    S --> F[Consolidated report]
```

Parallelism can reduce elapsed time when branches are independent, but it does not make them free: total model/API work, concurrency limits, partial failures, and consistent report formats still matter.

### Conditional chain

Choose a path based on a condition, such as a validated classification result. In the lecture's feedback example, positive and negative customer feedback receive different follow-up processing.

```mermaid
flowchart TD
    I[Customer feedback] --> C[Determine sentiment]
    C --> D{Sentiment}
    D -->|Positive| P[Draft thanks and capture praise]
    D -->|Negative| N[Summarize issue and prepare escalation]
    P --> O[Review and respond]
    N --> O
```

When the categories are defined, use an explicit, validated routing rule where practical; a model-generated label should not silently route a high-impact action without checks. Conditional paths help when workflows genuinely differ by input type or business rule.

### Workflow choice and data propagation

Use a predefined workflow when the task has a known sequence, branches, and completion criteria. Its paths are easier to test and reason about, and its behavior is more bounded. Use model-directed execution when the next action cannot be specified in advance and the model needs to select among tools based on intermediate results. That flexibility adds uncertainty and requires stronger limits and monitoring.

The practical distinction is not “chains are always deterministic” versus “agents are always autonomous.” A chain can contain model calls and conditional logic; an agent can sit within a larger controlled workflow. Current LangChain expresses many compositions through runnable interfaces and workflow/state graphs. Those modern abstractions should not be confused with every historical `Chain` class or example from older versions.

## G. Indexes

An **index** is the lecture's conceptual grouping for making external information available to an LLM application. The four elements named in the lecture are document loaders, text splitters, vector stores, and retrievers. An embedding model is also required for vector-based semantic search, although it is a separate model capability rather than a storage system.

### Responsibilities in the retrieval pipeline

1. **Document loader — ingestion:** reads a source such as a PDF, internal policy repository, or database and converts it into a standard document representation, usually including content and source metadata. It does not decide which passages answer a future question.
2. **Text splitter — chunking:** divides long documents into smaller retrievable passages. Good boundaries preserve enough context for a passage to make sense; chunk size and overlap affect recall, duplication, and later prompt size.
3. **Embedding generation:** an embedding model converts each chunk into a vector. This enables semantic comparison; embedding quality and compatibility with query-time embeddings affect search behavior.
4. **Vector store — vector storage:** stores vectors alongside chunk text or a reference and metadata. It supports operations such as similarity search, but exact metrics, filtering, indexing, and persistence depend on the chosen backend.
5. **Retriever — retrieval:** accepts a query and returns relevant documents. A retriever may call a vector store, but the abstraction can also wrap other search strategies or sources. It chooses candidate context; it does not generate the final answer.
6. **LLM — answer generation:** receives the user's question and selected context, then produces a response. It does not ingest or search the corpus by itself.

```mermaid
flowchart LR
    D[Private leave-policy document] --> L[Document loader]
    L --> S[Text splitter]
    S --> E[Embedding model]
    E --> V[(Vector store)]
    S -. chunk text and metadata .-> V
    Q[Employee question] --> R[Retriever]
    V --> R
    R --> C[Relevant context]
    Q --> P[Question plus context prompt]
    C --> P
    P --> M[Generative LLM]
    M --> A[Answer with policy source]
```

For example, an employee asks, “How much notice do I need before taking parental leave?” The organization loads its approved leave policy, splits it into passages, embeds and indexes them, and retains page or section metadata. At question time, a retriever searches for relevant passages and supplies them with the question to the LLM. The response can then explain the cited policy section. Authorization must be enforced before retrieval so a user cannot receive content they are not permitted to see; the model should not be treated as the access-control layer.

This pipeline connects directly to the PDF question-answering architecture in [Lecture 01](01-introduction-to-langchain.md): document preparation is the indexing path, and query embedding, retrieval, context assembly, and answer generation form the question-time path. The “index” label describes the data-access subsystem, not a promise that every application uses vector storage.

**Evaluation note:** evaluate retrieval separately from answer generation. Recall@K measures how many of the relevant expected passages appear in the top *K* results; Precision@K measures what fraction of those top *K* results are relevant. Separately assess answer correctness and faithfulness to the retrieved evidence. These retrieval metrics alone do not evaluate an end-to-end RAG system, so assess answer quality and other application requirements as well.

## H. Memory

Most LLM API calls are request/response operations: the model only sees the messages or context included in the current request. If a follow-up says “What about for contractors?” without restating the prior topic, a stateless call has no basis for resolving “what.” The application must decide what history or durable facts to retain and what to send on later turns.

The lecture introduces four memory approaches. They describe retention strategies, not guaranteed current API names:

### Conversation Buffer Memory

- **Retains:** the full sequence of conversation messages.
- **Supplies later:** sends the relevant stored history back with a subsequent prompt.
- **Advantages:** preserves detail and conversational references; simple mental model.
- **Limitations:** history grows without bound and may include stale or irrelevant details.
- **Token/cost implications:** repeatedly sending more history increases input tokens, latency, and per-request cost; a context limit can eventually be exceeded.

### Conversation Buffer Window Memory

- **Retains:** a recent window, commonly described as the last *k* turns or messages.
- **Supplies later:** includes only that recent window as conversational context.
- **Advantages:** bounds prompt growth and keeps recent context accessible.
- **Limitations:** important facts outside the window disappear from the model's view; counting turns versus individual messages must be defined.
- **Token/cost implications:** usually more predictable than a full buffer, though long messages can still make a fixed number of turns expensive.

### Summary-based Memory

- **Retains:** a compressed summary of earlier exchanges, sometimes paired with a short recent-message window.
- **Supplies later:** inserts the summary and any retained recent turns into the next prompt.
- **Advantages:** preserves selected long-running context in fewer tokens than a full transcript.
- **Limitations:** summaries can omit nuance, misstate details, or fail to preserve exact wording; updating and validating the summary is additional work.
- **Token/cost implications:** reduces repeated history tokens when compression is effective, but summary creation or refresh may require extra model calls and tokens.

### Custom Memory

- **Retains:** application-defined state such as user preferences, account facts, task progress, or selected events in a database or other store.
- **Supplies later:** retrieves and injects only the fields relevant to the current request, often alongside a recent message window.
- **Advantages:** can provide durable, structured, scoped information and avoid sending an entire conversation every time.
- **Limitations:** engineers must define schemas, retention, updates, deletion, identity boundaries, and retrieval behavior. Incorrect or stale state can be worse than no state.
- **Token/cost implications:** storage and retrieval have operational cost; selective context can lower prompt tokens, while lookup or summarization calls may add latency and cost.

| Approach | What is retained? | What reaches a later model call? | Main advantage | Main limitation / cost driver |
|---|---|---|---|---|
| Conversation buffer | Entire transcript | Full history | Detailed continuity | Prompt tokens grow with every turn |
| Buffer window | Recent *k* turns/messages | Only the window | Bounded recent context | Older details fall out; long turns can still be large |
| Summary-based | Compressed representation of older dialogue | Summary, often plus recent messages | Longer-range context at lower prompt size | Compression can lose details; refresh may call a model |
| Custom memory | Application-chosen structured facts/events | Relevant retrieved fields | Durable, selective, domain-specific state | Requires careful storage, access, updates, and retrieval |

**Modern engineering note:** the lecture's Buffer, Window, Summary, and Custom Memory names refer to a historical LangChain Memory abstraction family. Current LangChain guidance describes conversation state in terms of messages, thread-scoped state, and persistence/checkpointing (with LangGraph infrastructure in many current agent workflows). Do not assume the lecture's memory classes remain current or that state is automatically included in every API call. Decide explicitly what to persist, how to scope it, what to trim or summarize, and how privacy and deletion work.

Short-term conversation state is context scoped to one thread or conversation, commonly its messages and other in-progress fields. Long-term memory is selected information retained for use across separate conversations, such as a saved preference. Whether and where either is persisted, how it is retrieved, which users or threads can access it, how long it is retained, and how it is deleted are application design decisions.

## I. Agents

A conventional chatbot usually follows a relatively fixed pattern: accept a message, call a model with known context, and return text. An **agent** adds a model-directed control loop: it can choose among available tools, use their results, and continue until it can produce a response or reaches a stopping condition. Tool access does not mean the model can or should act without constraints.

### Agent and tool cycle

1. **Reason about the request:** the model interprets what information or action is needed.
2. **Select a tool:** it chooses a suitable tool from those made available and creates arguments for it.
3. **Execute:** the application validates and runs the tool, such as a weather API or calculator.
4. **Receive the result:** the result is returned to the agent as new input; errors and empty results also need explicit handling.
5. **Continue or finish:** the model may call another tool, such as a calculator to convert a temperature or compute a difference, or provide a final response.

```mermaid
sequenceDiagram
    actor User
    participant Agent as Agent / model
    participant Weather as Weather API
    participant Calculator
    User->>Agent: What is the temperature in City A in Fahrenheit?
    Agent->>Agent: Identify current weather and unit conversion needs
    Agent->>Weather: Request current temperature for City A
    Weather-->>Agent: 20 degrees Celsius
    Agent->>Calculator: Convert 20 C to Fahrenheit
    Calculator-->>Agent: 68 degrees Fahrenheit
    Agent->>Agent: Check tool outputs and compose response
    Agent-->>User: It is 68 degrees Fahrenheit in City A.
```

This example assumes a weather service returns Celsius and a separate calculator performs the conversion. The model must select the weather lookup first, pass a valid location, interpret the returned unit correctly, and only then request a calculation. If the API fails or returns a stale reading, the agent should report that limitation rather than invent a value.

Tool availability alone is insufficient. Tool descriptions and input schemas need to be clear; execution needs authorization, validation, timeouts, and error handling; returned values need interpretation and, where appropriate, verification. Bound the tools and actions an agent can use, and require human review for consequential operations. Evaluate the full loop, not just whether a tool call was emitted.

## J. Engineering comparison

| Component | Primary responsibility | Problem solved | Typical application | Relationship with other components |
|---|---|---|---|---|
| Models | Generate language, interpret inputs, or produce embeddings | Provides core model capability behind an interface | Chat response or semantic encoding | Receives prompts; may use tools under an agent; embedding outputs feed indexes |
| Prompts | Structure instructions, messages, examples, and request values | Makes model input reusable and explicit | Support classification or response drafting | Supplies context to a model or agent; may include retrieved data and state |
| Chains | Coordinate predefined operations and data flow | Reduces handwritten glue across multi-stage workflows | Translate, summarize, and format a report | Connects prompts, models, retrieval, and ordinary application functions |
| Memory | Retain selected conversation or application state | Resolves follow-up references and supports continuity | Multi-turn assistant | State may be selected for a prompt, workflow, or agent turn |
| Indexes | Ingest, organize, and expose external information for search | Makes large or private corpora available without placing all data in a prompt | Policy knowledge assistant | Loaders/splitters/embeddings/vector stores/retrievers supply context to prompts or agents |
| Agents | Select and execute tools in a model-directed loop | Handles tasks whose next action depends on intermediate results | Weather lookup followed by calculation | Use a model, prompt, tools, and possibly state or retrieval; can be bounded by a workflow |

## K. How the components work together

Consider a company knowledge assistant. A fixed workflow first authenticates the employee, retrieves only documents that employee may access, loads selected conversation state, and builds a prompt containing the question and relevant passages. A model drafts an answer; the application attaches source references and returns it. A chain or workflow coordinates the known steps.

If the employee instead asks for a live exchange rate, an agent path may select an authorized rate tool, inspect its result, and use it to answer. Conversation state can preserve the user's chosen base currency. The index remains responsible for stored company knowledge; it is not automatically involved in unrelated live-data questions.

```mermaid
flowchart TD
    U[User input] --> Auth[Authenticate and authorize]
    Auth --> W[Workflow / chain]
    W --> State[Load relevant conversation state]
    W --> Route{Knowledge lookup or live action?}
    Route -->|Knowledge| Ret[Indexes and retriever]
    Ret --> Ctx[Relevant authorized context]
    State --> P[Construct prompt]
    Ctx --> P
    U --> P
    P --> M[Model]
    Route -->|Live action when needed| Agent[Agent selects a bounded tool]
    Agent --> Tool[Tool execution]
    Tool --> Agent
    Agent --> M
    M --> W
    W --> Save[Update selected conversation state]
    Save --> F[Final response with sources when relevant]
```

This is one illustrative architecture, not a required design for every application. The diagram shows possible responsibilities; production systems may use separate services, combine steps, skip memory, omit tools, or replace vector retrieval with an existing search system. Authorization and business rules belong in application controls, not merely in a prompt.

## L. Engineering takeaways

- Treat the six labels as separable responsibilities. Select components based on the use case instead of adding them all by default.
- Keep provider adapters separate from business rules. Standard interfaces reduce coupling, but provider capabilities and behavior still need evaluation.
- Treat prompts as versioned application inputs. Templates improve reuse, roles structure messages, and examples demonstrate patterns; none are security controls.
- Use predefined orchestration for known workflows. Parallelize independent work and make conditional branches explicit; use agent-directed choice when the next step truly depends on model judgment.
- Keep ingestion, chunking, embedding, vector storage, retrieval, and generation observable as distinct stages. Retrieval supplies evidence; a model generates the response.
- Design conversation state intentionally. Full history, a window, a summary, or structured application memory each trade fidelity, token use, latency, and persistence differently.
- Treat tools as executable interfaces with permissions, schemas, validation, and failure modes. An agent's result quality depends on selection and result handling as well as the model.
- Map lecture vocabulary to current docs before coding. Component ideas endure longer than specific class names and APIs.

## M. Self-assessment

1. A team wants to switch between two model providers. Which part of its design should absorb provider-specific request differences, and which application rules should remain outside that adapter?
2. Why are language models and embedding models not interchangeable, even if one provider offers both?
3. A support prompt contains stable instructions and three changing fields. Which prompting approach fits, and what must be validated before the model call?
4. For a chat application, what distinction do role-based messages create, and why do message roles not replace authorization controls?
5. When might few-shot examples improve a task, and what two costs or risks should be measured?
6. In the English-to-Hindi then summarize workflow, why must the stages be sequential? What output contract should connect them?
7. Three independent departments need reports combined into one overview. Why is parallel execution reasonable, and what should the combining stage account for?
8. How would you route positive and negative feedback differently while reducing the chance that an uncertain label triggers an inappropriate action?
9. In a private policy assistant, which step creates vectors, which stores them, and which selects passages at query time?
10. Explain why a retriever and a generative model have different responsibilities in a question-answering application.
11. An employee asks a follow-up that refers to “that policy.” What does a stateless model call lack, and what state decision must the application make?
12. Compare full-buffer and window memory when a conversation becomes long. What happens to context fidelity and prompt cost?
13. A summary memory approach cuts repeated history tokens. What additional failure mode and cost can it introduce?
14. Describe the agent's tool loop for retrieving weather and converting units. What should happen if the weather tool returns no current observation?
15. A task follows the same three steps for every request, while another must choose among tools based on intermediate results. Which orchestration style fits each, and why?

## N. Technical references

The links below are current official documentation checked for this note. The lecture's component taxonomy and named memory approaches are conceptual/historical; these pages describe current interfaces and patterns and should guide implementation decisions.

- [LangChain overview](https://docs.langchain.com/oss/python/langchain/overview) — current framework positioning.
- [Models](https://docs.langchain.com/oss/python/langchain/models) and [embedding model integrations](https://docs.langchain.com/oss/python/integrations/embeddings) — model interfaces and the separate embedding capability.
- [PromptTemplate](https://reference.langchain.com/python/langchain-core/prompts/prompt/PromptTemplate), [ChatPromptTemplate](https://reference.langchain.com/python/langchain-core/prompts/chat/ChatPromptTemplate), and [FewShotPromptTemplate](https://reference.langchain.com/python/langchain-core/prompts/few_shot/FewShotPromptTemplate) — current prompt template reference pages.
- [Runnable reference](https://reference.langchain.com/python/langchain-core/runnables) — current composable runnable interfaces used for workflow composition; do not read this as a guarantee that every historical chain class remains current.
- [Document loader integrations](https://docs.langchain.com/oss/python/integrations/document_loaders), [text splitter integrations](https://docs.langchain.com/oss/python/integrations/splitters), [vector store integrations](https://docs.langchain.com/oss/python/integrations/vectorstores), [retriever integrations](https://docs.langchain.com/oss/python/integrations/retrievers), and [retrieval overview](https://docs.langchain.com/oss/python/langchain/retrieval) — current retrieval building blocks.
- [Short-term memory](https://docs.langchain.com/oss/python/langchain/short-term-memory) — current thread-scoped conversation state and persistence pattern.
- [Agents](https://docs.langchain.com/oss/python/langchain/agents) and [tools](https://docs.langchain.com/oss/python/langchain/tools) — current model/tool loop and tool interface guidance.
- [LangChain v1 migration guide](https://docs.langchain.com/oss/python/migrate/langchain-v1) — changes relevant when comparing current APIs with older LangChain examples.

## Answer key

1. Put provider-specific request and response mapping in the integration boundary. Keep product policy, authorization, and business decisions in application code so they remain testable and do not silently change with a provider.
2. A language model generates or transforms text; an embedding model maps text to vectors for comparison. Their outputs and intended downstream operations differ.
3. A dynamic reusable template. Validate required values, types/formatting, output constraints, and safe treatment of untrusted text before sending it.
4. Roles distinguish instruction, user input, assistant history, and tool output. They organize model context but do not enforce who can read data or perform actions.
5. Examples can make subtle label boundaries or output patterns concrete. Measure added context-token/latency cost and the risk of bias, overfitting to examples, or unrepresentative coverage.
6. Summarization depends on the translated text, so translation must finish first. Define language, content, and any formatting expectations so the summary stage receives a predictable result.
7. The department analyses are independent, so they can run concurrently before synthesis. The combine step should handle missing/failed branches, reconcile inconsistent formats or periods, and avoid claiming unsupported cross-report conclusions.
8. Classify feedback, validate the label/confidence or route uncertain cases to review, then use explicit paths. Do not let an unchecked model label directly trigger consequential action.
9. The embedding model creates vectors, the vector store persists and searches vector records, and the retriever returns candidate passages for a query.
10. Retrieval selects relevant source documents; generation uses the question and selected context to write an answer. A retriever need not generate text, and a generative model does not itself guarantee retrieval of source evidence.
11. The call lacks prior conversation context. The application must choose what to persist and later provide, scoped to the right user/thread with appropriate limits and privacy controls.
12. A full buffer preserves more detail but sends increasing amounts of history, raising token use and eventually facing context limits. A window bounds recent context and token growth but drops older details that may become relevant.
13. Compression can omit or distort details; generating or refreshing the summary can require additional model calls, tokens, and latency.
14. The agent selects the weather tool, validates its arguments, inspects the returned value and unit, then selects the calculator and checks the result before answering. If there is no current observation, it should say it could not obtain current weather rather than fabricate a value.
15. Use a predefined chain/workflow for the fixed three-step process because its path is known and testable. Use a bounded agent for the task where the next tool depends on intermediate results, while setting limits and monitoring the loop.
