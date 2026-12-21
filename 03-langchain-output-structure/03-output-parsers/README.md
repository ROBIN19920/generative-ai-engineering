# Output parsers

Output parsers transform model messages into application values. In a runnable chain, prompt, model, and parser are joined with `|`; the parser receives the model response. `AIMessage` is LangChain’s chat response object and its `.content` contains the generated text. Repeatedly extracting `.content` by hand becomes awkward in multi-stage chains, so `StrOutputParser` standardizes that conversion.

## String parser

The example first calls the model for a report, then passes that text into a second prompt asking for exactly five lines. `StrOutputParser` turns the second AI message into a plain string. The pipe operator composes each transformation into a runnable chain.

## JSON parser

`JsonOutputParser` asks for JSON and parses text into Python dictionaries and lists. `get_format_instructions()` returns prompt text describing the required JSON format. `PromptTemplate` fills reusable template variables; `partial_variables` bind format instructions once when the prompt is created. `parse(text)` can also be called directly. Valid JSON only guarantees JSON syntax, not your full business schema or factual correctness. Representative shape: `{'product': 'Example Phone', 'highlights': ['bright display']}`.

## Structured parser

`ResponseSchema` declares each expected field by name, description, and type string. `StructuredOutputParser.from_response_schemas(...)` creates a parser from those declarations, and its format instructions guide the model. Parsed results are dictionaries. This parser provides format guidance and parsing, not Pydantic’s full runtime constraint validation. Representative shape: `{'name': 'Mira Shah', 'occupation': 'Designer'}`.

## Pydantic parser

`PydanticOutputParser` accepts a Pydantic model. Its `get_format_instructions()` includes a JSON schema derived from that model; after generation it parses and validates the response into a model instance. The person example requires `age > 18`. A valid deterministic result is `Person(name='Mira', age=24, city='Pune')`; age 18 raises a Pydantic `ValidationError`. The executable example uses a model call, while deterministic validation is covered without an API call in `tests/test_examples.py`.

All examples use Groq through shared `common.py`; parser classes themselves remain provider-independent LangChain Core components. Malformed output can raise parsing or validation errors.
