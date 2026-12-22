# Sequential chain: report and summary

## Problem and objective

A useful summary depends on a report that does not exist yet. This example creates a detailed report, then asks the model to summarize that generated report in five points.

## Concepts and architecture

Two prompt templates share one Groq model and each stage uses `StrOutputParser`. The first stage produces report text. A `RunnableLambda` wraps that text in a `{"report": ...}` mapping expected by the second prompt. The final parsed output is the summary.

## Implementation and execution

`build_chain()` composes the report prompt, model, parser, mapping step, summary prompt, model, and parser. `main()` accepts a topic and defaults to “Unemployment in India,” then prints the graph and result.

Run `python 03-sequential-chain/sequential_chain.py` from the module directory. Expected output is a five point summary based on a generated report; exact phrasing varies.

## Observations

The second stage cannot start with a meaningful report until the first stage finishes. This dependency is what distinguishes a sequential chain from independent parallel branches.
