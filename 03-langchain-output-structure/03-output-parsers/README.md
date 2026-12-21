# Output parsers

Output parsers transform model messages into usable application values. They sit after an LLM in a prompt/model/parser chain and are provider-independent LangChain Core components. They are especially useful when schema-native generation is unavailable.

- `StrOutputParser` extracts text from an `AIMessage.content`, making multi-call chains concise. Its example generates a report and asks for a five-line summary.
- `JsonOutputParser` provides format instructions through `get_format_instructions()` and `parse()` returns a Python dictionary. `PromptTemplate.partial_variables` inserts those instructions. Without a supplied schema, fields are not a fixed validated contract.
- `StructuredOutputParser` builds format instructions from `ResponseSchema` objects via `from_response_schemas()`. It shapes named fields but does not provide Pydantic-level validation.
- `PydanticOutputParser` supplies model schema instructions and returns a validated model; invalid data raises parsing/validation errors. The person example requires age greater than 18.

All examples call Groq through shared `common.py` configuration. Parsers cannot guarantee factual correctness, and parsing can fail if the response violates its requested format.
