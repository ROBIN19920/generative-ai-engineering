from langchain_core.output_parsers import StructuredOutputParser, ResponseSchema
from langchain_core.prompts import PromptTemplate
from common import get_llm

schemas = [ResponseSchema(name="name", description="Person name", type="string"), ResponseSchema(name="occupation", description="Occupation", type="string")]
parser = StructuredOutputParser.from_response_schemas(schemas)
prompt = PromptTemplate(template="Invent a professional profile.\n{format_instructions}", input_variables=[], partial_variables={"format_instructions": parser.get_format_instructions()})
print((prompt | get_llm() | parser).invoke({}))
