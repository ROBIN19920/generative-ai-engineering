# Native structured output

`ChatGroq.with_structured_output(schema, method=...)` binds a schema to a chat model and returns parsed data. TypedDict is a light dictionary contract, Pydantic adds validation and constraints, and JSON Schema expresses a portable declarative contract (`title`, `description`, `type`, `properties`, `required`, `enum`, `items`). Examples are in the three subfolders.

TypedDict uses annotations, `Annotated` descriptions, `NotRequired`, and `Literal`; its annotations do not validate at runtime. Pydantic uses `BaseModel` and `Field` for descriptions, defaults, optional values, and constraints; it validates and may coerce compatible input types. `EmailStr` requires `email-validator`. Models can be converted to dictionaries with `model_dump()` or JSON with `model_dump_json()`.

The `method` option selects an integration strategy such as tool/function calling or JSON mode. Supported methods and schema behavior vary by model and integration version. JSON mode requests valid JSON but does not itself enforce all application constraints. Check current Groq model capability documentation before choosing a method; no live capability claim is made here.
