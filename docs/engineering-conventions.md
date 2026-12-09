# Engineering conventions

Keep conventions practical and scoped to the work being documented.

## Dependencies

Record dependencies inside the module or project that uses them, rather than adding them to the repository root. Use that work's `pyproject.toml` or `requirements.txt`, include version constraints when they matter for reproducibility, and document the installation command in its README. Keep optional test or notebook dependencies scoped there as well.

## Tests

Document the test command in each project's README. For projects using pytest, a typical command is `python -m pytest`; install pytest as a project-specific development dependency. Report the command and observed result, and do not describe unrun tests as passing.

## Model configuration

Record the provider, exact model identifier, relevant API or SDK version, prompt/template version, generation parameters, retrieval settings, and other options that can affect behavior. Record when and how configuration was evaluated. Use placeholders or variable names for credentials; never write secret values into notes, notebooks, or logs.

## Evaluation results

Describe the input data or source, evaluation procedure, metrics or rubric, baseline, and sample size. Report observations as measured, include relevant latency and cost measurements with their method, and state limitations. Separate qualitative impressions from measured results; do not invent results or generalize beyond the evaluation performed.

## Secrets and sensitive data

Keep API keys and local settings in an untracked `.env` file or another local secret store. Use `.env.example` only for variable names and placeholder values. Do not commit credentials, private prompts, personal data, or restricted datasets; redact sensitive values from outputs and logs before sharing them.
