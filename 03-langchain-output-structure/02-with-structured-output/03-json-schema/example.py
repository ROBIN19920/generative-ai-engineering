from common import SMARTPHONE_REVIEW, get_llm

schema = {"title": "Review", "description": "Structured smartphone review extraction", "type": "object", "properties": {"key_themes": {"type": "array", "items": {"type": "string"}, "description": "Concise themes"}, "summary": {"type": "string", "description": "Balanced review summary"}, "sentiment": {"type": "string", "enum": ["positive", "negative", "mixed"], "description": "Overall sentiment"}, "pros": {"type": "array", "items": {"type": "string"}, "description": "Positive attributes"}, "cons": {"type": "array", "items": {"type": "string"}, "description": "Negative attributes"}, "name": {"type": ["string", "null"], "description": "Product name when identifiable"}}, "required": ["key_themes", "summary", "sentiment", "pros", "cons", "name"]}

result = get_llm().with_structured_output(schema).invoke(SMARTPHONE_REVIEW)
print(result)
