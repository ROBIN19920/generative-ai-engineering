# Generative AI Engineering

A learning journal and engineering portfolio for Generative AI. This repository brings together conceptual notes, focused Python implementations, notebooks, model experiments, and independent end-to-end projects as the work is completed.

## Five learning areas

- **Theory:** Generative AI concepts, language models, prompting, retrieval, and evaluation.
- **Implementations:** Focused Python examples of verified concepts.
- **Notebooks:** Interactive exploration and analysis.
- **Experiments:** Comparisons across models, prompts, and configurations.
- **Projects:** Independent, end-to-end applications that demonstrate engineering practice.

## Technology stack

- Python (project baseline: Python 3.10 or newer)
- Jupyter notebooks for interactive exploration
- LangChain where useful to the learning work
- Model providers and supporting packages added per module or project

Dependencies are intentionally not installed or pinned globally up front. Individual projects should record their own dependencies and configuration using the conventions in [`docs/engineering-conventions.md`](docs/engineering-conventions.md).

## Repository structure

```text
docs/                  Learning roadmap and reusable documentation templates
docs/engineering-conventions.md  Practical conventions for dependencies, tests, evaluation, and secrets
experiments/           Reproducible, focused model and configuration experiments
implementations/       Focused Python implementations of verified concepts
notebooks/             Interactive explorations and course-related notebooks
projects/              Independent end-to-end portfolio projects
theory/                Conceptual notes and technical documentation
```

Each major folder has a short README describing what belongs there. The roadmap tracks the playlist without assuming titles or assigning topics to videos before they are verified.

## Planned featured projects

Ideas will be documented here as they are selected. No project in this section is represented as completed until its implementation and documentation exist.

- [ ] End-to-end Generative AI application (to be scoped)
- [ ] Retrieval-augmented application (to be scoped)
- [ ] Model evaluation or experimentation project (to be scoped)

## Engineering approach

- Keep code readable, modular, and proportionate to the problem.
- Develop implementations and explanations independently; do not copy instructor code unchanged.
- Add dependencies only when a specific module or project needs them.
- Record experiment configuration and observed results, and distinguish observations from assumptions.
- Keep notebooks, scripts, and project documentation easy to navigate.
- Never commit credentials, local databases, large datasets, or generated artifacts.

## Learning reference

The learning path is informed by the [Generative AI using LangChain playlist by CampusX](https://www.youtube.com/playlist?list=PLKnIA16_RmvaTbihpo4MtzVm4XOQa0ER0). CampusX is acknowledged as a learning reference. All notes, explanations, and implementations in this repository are independently developed; they are not presented as official course material.

## Getting started

This repository foundation does not install model-provider or LangChain dependencies. Create a local virtual environment when beginning a specific module or project, then add only that work's dependencies. Copy `.env.example` to a local `.env` and supply credentials privately when needed; never commit `.env`.

The top-level `pyproject.toml` contains repository metadata and has no runtime dependencies. Project-specific dependencies should remain scoped to the relevant project.
