from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from common import get_llm

llm = get_llm()
report = llm.invoke("Write a concise report about urban trees.")
print(report.content)
chain = ChatPromptTemplate.from_template("Summarize in exactly five lines:\n{text}") | llm | StrOutputParser()
print(chain.invoke({"text": report.content}))
