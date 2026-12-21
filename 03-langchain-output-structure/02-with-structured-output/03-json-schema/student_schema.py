"""Load and inspect a JSON Schema without making an LLM call."""
import json
from pathlib import Path

schema_path = Path(__file__).with_name("student_schema.json")
schema = json.loads(schema_path.read_text(encoding="utf-8"))
print("title:", schema["title"])
print("required:", schema["required"])
print("properties:", ", ".join(schema["properties"]))
