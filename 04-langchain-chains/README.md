# Module 04 — LangChain Chains

This module builds reusable LLM workflows with LangChain Expression Language (LCEL). Chains connect prompts, models, parsers, and routing logic so an application can invoke a complete pipeline with its initial input. All model examples use configurable Groq `ChatGroq`.

## Learning objectives

- Explain why component composition reduces manual orchestration.
- Read and compose `prompt | model | parser` pipelines.
- Distinguish sequential, parallel, and conditional execution.
- Use `RunnableParallel`, `RunnableBranch`, and Pydantic output parsing.
- Inspect a composed pipeline with `get_graph().print_ascii()`.

## Why chains and how they work

A typical application collects input, builds a prompt, invokes a model, parses its response, and presents the result. Without composition, the application must manually pass every intermediate value and coordinate errors and data shapes. A chain links compatible components into a reusable pipeline; invoking the chain with the starting input transfers values through each connected stage.

LCEL's pipe operator composes components: `prompt | model | parser`. The prompt formats input, the model responds, and the parser produces the application's desired output. `invoke()` executes that composition. This module focuses on composition patterns rather than the internals of Runnables.

```mermaid
flowchart LR
    I[Input] --> P[Prompt]
    P --> M[Groq model]
    M --> O[Parser]
    O --> R[Result]
```

`chain.get_graph().print_ascii()` prints a representation of the pipeline for inspection.

## Examples

### Simple chain

A `PromptTemplate` asks for five interesting facts about a topic. `ChatGroq` generates the response and `StrOutputParser` returns plain text. The chain is `prompt | model | parser`; the script accepts a topic and prints its graph and result.

### Sequential chain

The first prompt creates a report. Its parsed text becomes the `{report}` input to a second prompt, which produces a five point summary. Sequential execution is useful when a later task depends on earlier work, such as drafting then summarizing.

### Parallel chain

`RunnableParallel` executes named `notes` and `quiz` branches against the same document. Their outputs form a dictionary with those keys. A merge prompt consumes both values to create one handout. Independent analyses can run concurrently, and additional named branches can be added to extend the result.

### Conditional chain

A Pydantic `Feedback` model constrains sentiment to `positive` or `negative`. `PydanticOutputParser` and its format instructions make the classifier return a validated structure. Plain prose is unsuitable for exact comparisons because wording varies; a validated field gives routing logic a stable value. `RunnableBranch` contains condition and runnable pairs and selects the matching response chain. A default `RunnableLambda` handles unmatched values. Only the chosen response branch runs.

## Pattern comparison

| Feature | Sequential | Parallel | Conditional |
|---|---|---|---|
| Execution | Step-by-step | Concurrent | Condition-based |
| Dependency | Previous output feeds next stage | Independent branches | Depends on classification |
| Component | LCEL composition | RunnableParallel | RunnableBranch |
| Application | Report then summary | Notes and quiz | Feedback routing |

Use sequential composition when output from one stage is required by the next. Use parallel composition when independent tasks can analyze the same input. Use conditional routing when a classification or other value determines which operation should run.

## Project structure

```text
04-langchain-chains/
├── README.md
├── common.py
├── .env.example
├── 01-fundamentals/README.md
├── 02-simple-chain/{README.md,simple_chain.py}
├── 03-sequential-chain/{README.md,sequential_chain.py}
├── 04-parallel-chain/{README.md,parallel_chain.py}
├── 05-conditional-chain/{README.md,conditional_chain.py}
└── tests/test_chains.py
```

## Installation and configuration

Use Python 3.10 or newer. Install the repository's shared dependencies:

```bash
python -m pip install -r ../02-langchain-models/requirements.txt
```

Copy `.env.example` to `.env` in this module and set `GROQ_API_KEY` and `GROQ_MODEL` to values available to your Groq account. `common.py` loads both values and creates `ChatGroq`; no model identifier or credential is embedded in source.

## Run examples

Run commands from this module directory:

```bash
python 02-simple-chain/simple_chain.py
python 03-sequential-chain/sequential_chain.py
python 04-parallel-chain/parallel_chain.py
python 05-conditional-chain/conditional_chain.py
```

The parallel example includes a representative document and uses it when input is empty. Each example requires a working Groq configuration. The tests use a local fake model and do not make network requests.

## Key takeaways

Chains automate data transfer between components and make workflows composable. Sequential pipelines express dependencies, parallel pipelines combine independent results, and conditional pipelines route structured values to selected operations. Graph inspection helps make composition visible.
