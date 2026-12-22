# Conditional chain: customer feedback

## Problem and objective

Customer feedback needs a response suited to its sentiment. This example classifies feedback and routes positive and negative cases to separate response prompts.

## Concepts and architecture

`Feedback` is a Pydantic model with a `Literal["positive", "negative"]` field. A `PydanticOutputParser` supplies formatting instructions to the classification prompt and validates the result. Unconstrained prose is hard to compare reliably; a validated field supplies a consistent routing value.

`RunnableBranch` holds condition-and-runnable pairs. It checks the structured sentiment and invokes the positive or negative response chain. Its final default is a `RunnableLambda` fallback. The routed mapping preserves the original feedback alongside the classifier result. Only the matching response chain runs.

## Implementation and execution

`build_chain()` creates the classifier, response prompts, routing map, and branch. `main()` demonstrates one positive and one negative example and prints the graph.

Run `python 05-conditional-chain/conditional_chain.py` from the module directory. Expected output contains a suitable response for each input; wording can vary.

## Observations

The fallback is defensive even though the declared Pydantic literal accepts only two values. Keeping a default branch makes the control flow explicit if conditions change later.
