# The six core LangChain components

LangChain's components address different responsibilities in an LLM application. A small application may use only a model and prompt; a knowledge assistant may add indexes and memory, while an agent may use tools. They are building blocks, not a mandatory stack.

## Models

Models are the interface through which an application communicates with AI models. Providers expose different APIs and response formats; a standardized interface makes common interactions more consistent and can make switching providers easier. Specific provider features can still vary.

| Model kind | Input | Output | Typical role |
| --- | --- | --- | --- |
| Language model | Text | Text | Generate a response, summary, translation, or classification. |
| Embedding model | Text | Numeric vector | Represent text for similarity-based retrieval. |

## Prompts

A prompt is the input and instructions supplied to a language model. Output can be sensitive to wording, so prompts need to express the task and expected response clearly. Prompt templates make instructions reusable and use placeholders for values supplied at runtime.

Role-based prompts can distinguish system messages, which set general behavior, from user messages, which contain a request. Few-shot prompting includes examples of inputs and desired outputs to guide a model. For example, a customer-support ticket classifier can be shown sample tickets labeled by category before it classifies a new ticket.

## Chains

Chains connect application steps into a pipeline. A stage's output can become the next stage's input, reducing the manual work of coordinating calls and passing values between them.

- **Sequential:** translate English text into Hindi, then summarize the Hindi translation.
- **Parallel:** produce multiple reports from the same input and combine the results.
- **Conditional:** route positive and negative customer feedback through different processing paths.

The [chains workflow](../diagrams/chains-workflow.md) shows these patterns.

## Indexes

Indexes connect an LLM application to external knowledge. A pretrained model cannot automatically answer from private company information that was not part of its available input. An index workflow prepares that information for retrieval and supplies relevant content to the model.

The four parts are:

1. **Document loaders** read source documents into the application.
2. **Text splitters** divide content into smaller chunks.
3. **Vector stores** keep text representations and their embeddings for similarity search.
4. **Retrievers** find relevant content for a query and return it to the application.

For a company policy question, the application loads policy documents, splits and embeds their text, stores the vectors, and retrieves relevant passages when an employee asks a question. Retrieved passages are provided to the language model as context. See [semantic search and RAG](03-semantic-search-and-rag.md).

## Memory

LLM API calls are stateless: a later call does not inherently include earlier exchanges. A conversational application can provide conversation history with subsequent requests so the model has context for follow-up questions.

| Memory type | Purpose | Trade-off |
| --- | --- | --- |
| Conversation Buffer Memory | Retain the conversation history. | Context grows as the conversation grows. |
| Conversation Buffer Window Memory | Retain a recent window of exchanges. | Older context falls outside the window. |
| Summary-Based Memory | Keep a summary of earlier conversation. | A summary is a condensed representation rather than the full history. |
| Custom Memory | Apply application-defined context handling. | Behavior depends on what the application implements. |

See the [memory workflow](../diagrams/memory-workflow.md).

## Agents

A chatbot generally responds to a message using its model and provided context. An agent can also reason about a task, choose tools, and use results across multiple steps before responding.

For a travel-booking request, an agent can break the task into steps and choose relevant travel tools. In a simpler example, it may select a calculator for arithmetic or a weather API for weather information, inspect the returned result, and then answer the user. Tool choice depends on the request and available tools.

See the [agent and tool interaction](../diagrams/agent-tool-interaction.md).

## How the components work together

A prompt can shape a model call; a chain can coordinate that call with other steps; an index can provide retrieved context; memory can supply conversation history; and an agent can select tools for a task. Each component solves a different part of the application workflow. The [overview diagram](../diagrams/langchain-components-overview.md) summarizes these roles.
