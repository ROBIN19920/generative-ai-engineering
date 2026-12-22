# Chain fundamentals

An LLM application usually combines input collection, prompt construction, model invocation, response parsing, and presentation. Calling each component manually means the application must coordinate every intermediate value and handle each transition itself. A chain connects those components into a reusable pipeline and transfers each output to the next stage. The caller can then provide the initial input and invoke the complete workflow.

Chains reduce orchestration code, clarify component boundaries, support composition, and make repeatable processing flows easier to maintain. A pipeline can run stages one after another, run independent branches in parallel, or select a route based on a condition.

## LCEL and the pipe operator

LangChain Expression Language (LCEL) composes compatible components with `|`:

```python
chain = prompt | model | parser
result = chain.invoke({"topic": "cricket"})
```

The prompt turns the input dictionary into a model request, the model produces a response, and the parser turns it into the desired application value. `invoke()` starts the composed pipeline. This introduces composition without covering the full Runnable model.

## Visualizing a chain

`chain.get_graph().print_ascii()` prints a graph of the composed stages. It is useful for inspecting how a pipeline is connected.

```mermaid
flowchart LR
    A[Initial input] --> B[Prompt]
    B --> C[LLM]
    C --> D[Parser]
    D --> E[Application output]
```
