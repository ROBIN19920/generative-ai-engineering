# Parallel chain: notes and quiz

## Problem and objective

Transform a document into simple notes and a short quiz, then present both in one handout. Notes and quiz generation are independent tasks and can run concurrently.

## Concepts and architecture

Two prompt/model/parser branches are named `notes` and `quiz` in a `RunnableParallel` mapping. It returns a dictionary whose keys match those names. A merge prompt consumes both values and a final Groq call combines them.

## Implementation and execution

`build_chain()` builds the branch mapping followed by the merge chain. The CLI accepts pasted text or uses a short sample about urban trees. It prints a graph before invoking the full chain.

Run `python 04-parallel-chain/parallel_chain.py` from the module directory. Expected output is one handout with notes and question-and-answer pairs; generated content can vary.

## Observations

Branches can be extended with other independent analyses. Keep branch names aligned with the variables expected by the merge prompt.
