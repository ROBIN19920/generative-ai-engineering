# Comparison and summary

| Option | Result | Best fit | Main limitation |
|---|---|---|---|
| Native structured output | Schema-shaped object | Provider supports reliable schema mode | Model/integration capability dependent |
| TypedDict | Dictionary | Lightweight typing and simple fields | No runtime validation |
| Pydantic | Model instance | Constraints, coercion, validation | More schema machinery |
| JSON Schema | Dictionary-like data | Portable declarative schemas | Validation depends on integration |
| StrOutputParser | String | Text chains and summaries | No structured fields |
| JsonOutputParser | Dictionary | Flexible JSON extraction | No fixed contract unless schema supplied |
| StructuredOutputParser | Dictionary | Declared response fields | Limited validation |
| PydanticOutputParser | Pydantic model | Validated parser output | Parse errors need handling |

Choose native structured output when a compatible model can honor the schema. Choose TypedDict for lightweight shape hints, Pydantic when the application needs constraints, and JSON Schema for a provider-neutral schema representation. Choose parsers when chaining requires explicit response conversion or native support is unavailable. Other LangChain parser families include CSV, list, Markdown, numbered-list, datetime, and output-fixing parsers; they are not implemented here.
