from langchain_core.output_parsers import JsonOutputParser
from langchain_core.prompts import PromptTemplate
from common import get_llm

parser = JsonOutputParser()
prompt = PromptTemplate(template="Describe a fictional phone.\n{format_instructions}\n", input_variables=[], partial_variables={"format_instructions": parser.get_format_instructions()})
print((prompt | get_llm() | parser).invoke({}))
