from common import get_llm
schema = {"title":"Review", "description":"Product review", "type":"object", "properties":{"sentiment":{"type":"string","enum":["positive","negative","mixed"]},"summary":{"type":"string"}}, "required":["sentiment","summary"]}
print(get_llm().with_structured_output(schema).invoke("Review: Great phone and smooth camera."))
