from pydantic import BaseModel, Field
from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.prompts import PromptTemplate
from common import get_llm

class Person(BaseModel):
    name: str
    age: int = Field(gt=18)
    city: str
parser = PydanticOutputParser(pydantic_object=Person)
prompt = PromptTemplate(template="Return a fictional adult person.\n{format_instructions}", input_variables=[], partial_variables={"format_instructions": parser.get_format_instructions()})
print((prompt | get_llm() | parser).invoke({}))
