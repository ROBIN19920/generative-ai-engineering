# Module 03 — LangChain Structured Output and Output Parsers

This module develops two complementary ways to turn model responses into application data. Structured output asks a model integration to return a schema-shaped result; output parsers interpret a response after generation. The examples use configurable Groq chat models.

## Contents

- [Introduction](01-introduction-to-structured-output/README.md)
- [Native structured output](02-with-structured-output/README.md): [TypedDict](02-with-structured-output/01-typeddict/example.py), [Pydantic](02-with-structured-output/02-pydantic/example.py), [JSON Schema](02-with-structured-output/03-json-schema/example.py)
- [Output parsers](03-output-parsers/README.md): [String](03-output-parsers/01-string-output-parser/example.py), [JSON](03-output-parsers/02-json-output-parser/example.py), [Structured](03-output-parsers/03-structured-output-parser/example.py), [Pydantic](03-output-parsers/04-pydantic-output-parser/example.py)
- [Comparison and summary](04-comparison-and-summary/README.md)

## Architecture

```mermaid
flowchart TD
 U[User prompt] --> L[LLM]
 L --> D{Native schema support?}
 D -->|Yes| N[with_structured_output] --> R[Structured result]
 D -->|No or parser needed| P[Output parser route] --> R
 R --> A[Downstream Python application]
```

```mermaid
flowchart LR
 T[TypedDict: lightweight typing] --- S[Schema choices]
 P[Pydantic: validation and constraints] --- S
 J[JSON Schema: portable declarative schema] --- S
```

```mermaid
flowchart LR
 L[Raw LLM response] --> O[Output parser]
 O --> S[Str: text]
 O --> J[JSON: dict]
 O --> R[Structured: declared fields]
 O --> P[Pydantic: validated model]
```

## Setup

Use Python 3.10 or newer and install the repository dependencies from `02-langchain-models/requirements.txt`. Copy `.env.example` to `.env`, then set a Groq API key and a model available to your account. From this module directory, run an example with `python path/to/example.py`; because examples import `common.py`, run scripts from this directory, for example `python 02-with-structured-output/01-typeddict/example.py`.

The examples require network access and a valid Groq account. No API call is made by unit tests. Native structured output capabilities depend on the selected model and provider integration. `with_structured_output` may use tool calling or JSON mode; select a model documented by Groq and the installed `langchain-groq` integration for the chosen method. This repository has no credentials to verify live model behavior, so examples are capability-dependent.

## Instructor example mapping

The reference repositories contain these practical source files. This mapping records where their teaching objective is represented here, including examples that are not direct feature-for-feature ports. The transcripts were not present in the workspace; the coverage below is based on repository source inventory and code examples.

| Instructor source | Concept and purpose | Module coverage / adaptation |
|---|---|---|
| `typeddict_demo.py` | Define typed dictionary data contracts | [TypedDict example](02-with-structured-output/01-typeddict/example.py) defines annotated, literal, and optional review fields. |
| `with_structured_output_typeddict.py` | Extract structured fields with a TypedDict schema | Same TypedDict example uses `with_structured_output`; Groq is configured via environment. |
| `pydantic_demo.py` | Define Pydantic data models and validation | [Pydantic example](02-with-structured-output/02-pydantic/example.py) demonstrates typed constrained fields. |
| `with_structured_output_pydantic.py` | Native structured output with Pydantic | Same Pydantic example. Runtime behavior depends on the chosen Groq model’s supported method. |
| `json_schema.json` | Declarative JSON Schema fields and constraints | [JSON Schema example](02-with-structured-output/03-json-schema/example.py) expresses title, description, properties, required fields, and enum. |
| `with_structured_output_json.py` | Native schema output from JSON Schema | Same JSON Schema example. No OpenAI-specific call remains. |
| `with_structured_output_llama.py` | Structured output with a Llama model/provider path | Closest equivalent is the configurable Groq `ChatGroq` structured-output examples. Exact parity cannot be asserted because Groq model support differs by model and method. |
| `students_dataset.csv` | Data used by the structured extraction demonstration | Not copied as an artifact: it is instructor demonstration input rather than a distinct LangChain API. The module uses focused review/person inputs to illustrate the same schema behavior. |
| `stroutputparser.py` | Generate a report, then summarize it through a second prompt/model call and parse to string | [String parser example](03-output-parsers/01-string-output-parser/example.py) follows the two-stage report-to-summary chain. |
| `stroutputparser1.py` | Show raw AI message content and string parsing | Same string parser example prints the raw message content before composing a parser chain. |
| `jsonoutputparser.py` | Supply JSON format instructions and parse model output | [JSON parser example](03-output-parsers/02-json-output-parser/example.py) uses `get_format_instructions`, `PromptTemplate` partials, and a dictionary result. |
| `structuredoutputparser.py` | Define `ResponseSchema` fields and parse structured output | [Structured parser example](03-output-parsers/03-structured-output-parser/example.py) uses `from_response_schemas`. |
| `pydanticoutputparser.py` | Instruct and validate output with a Pydantic person model | [Pydantic parser example](03-output-parsers/04-pydantic-output-parser/example.py) requires `age > 18`. |

## Technologies

Python, LangChain Core, `langchain-groq`, Pydantic, and python-dotenv.

## References

- [Structured output reference implementation](https://github.com/campusx-official/langchain-structured-output)
- [Output parsers reference implementation](https://github.com/campusx-official/langchain-output-parsers)
- [Structured output lecture](https://www.youtube.com/watch?v=y5EmRr1O1h4)
- [Output parsers lecture](https://www.youtube.com/watch?v=Op6PbJZ5b2Q)
