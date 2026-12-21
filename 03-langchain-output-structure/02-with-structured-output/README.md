# Native structured output

`ChatGroq.with_structured_output(schema, method=...)` binds a schema to a chat model and returns parsed data. TypedDict is a light dictionary contract, Pydantic adds validation and constraints, and JSON Schema expresses a portable declarative contract (`title`, `description`, `type`, `properties`, `required`, `enum`, `items`).

## TypedDict

`TypedDict` documents dictionary keys and value types for static analysis; it does not validate at runtime. See the [fundamentals](01-typeddict/README.md) and [executable example](01-typeddict/example.py) for annotations, `Annotated`, `NotRequired`, and `Literal`.

## Pydantic

Pydantic uses `BaseModel` and `Field` for descriptions, defaults, optional values, and constraints. It validates and may coerce compatible input types. `EmailStr` requires `email-validator`. Models convert to dictionaries with `model_dump()` or JSON with `model_dump_json()`.

## JSON Schema

A JSON Schema is a dictionary describing an object contract. `properties` defines fields; `required` names mandatory fields; `enum` restricts values; `items` describes list elements. See the [native schema example](03-json-schema/example.py).

## Native methods and compatibility

The `method` option selects an integration strategy such as tool/function calling or JSON mode. Supported methods and schema behavior vary by model and integration version. JSON mode requests valid JSON but does not itself enforce every application constraint. Check current Groq model capability documentation before choosing a method. No live capability claim is made here.

The [student extraction example](04-student-extraction/example.py) retains the reference repository’s data extraction objective using local sample records and a Pydantic schema.
