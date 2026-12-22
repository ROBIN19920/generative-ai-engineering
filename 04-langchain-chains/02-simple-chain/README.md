# Simple chain: facts about a topic

## Problem and objective

A fact generation task needs a topic prompt, an LLM call, and readable text output. The objective is to connect those operations as one reusable chain.

## Concepts and architecture

The example uses `PromptTemplate`, Groq `ChatGroq`, and `StrOutputParser` in the sequence `prompt | model | parser`. The input topic fills `{topic}`, model text flows to the parser, and the parser returns a string.

## Implementation and execution

`build_chain()` accepts an optional model for offline composition tests; without one it obtains the configured Groq model through `common.py`. The CLI asks for a topic and defaults to cricket. It prints the ASCII graph and invokes the chain with `{"topic": topic}`. Missing credentials and model failures are reported with a clear message.

Run `python 02-simple-chain/simple_chain.py` from the module directory. Expected output is five numbered facts; wording and facts can vary between model calls.

## Observations

The caller supplies only the chain's initial input. Each component receives the preceding component's output automatically.
