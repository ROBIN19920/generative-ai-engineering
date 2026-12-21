# TypedDict fundamentals

`TypedDict` describes expected dictionary keys and value types for static type checkers. It is useful when results should remain ordinary dictionaries while their shape is documented. Annotations such as `str` and `list[str]` communicate field types; they do not validate at runtime. `Annotated` can attach a human-readable field description for schema generation. `NotRequired[T]` marks a key optional while preserving its value type, and `Literal[...]` restricts a field to named alternatives.

The example models a product review: sentiment is one of three values and `pros` may be omitted. `with_structured_output(Review)` asks the model integration to shape its response to this contract. Provider enforcement depends on the method and model.
