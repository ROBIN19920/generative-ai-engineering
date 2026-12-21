"""Optional reference for the traditional completion style LLM API."""
import os
from dotenv import load_dotenv
from langchain_openai import OpenAI

load_dotenv()
if not os.getenv("OPENAI_API_KEY"):
    raise RuntimeError("Set OPENAI_API_KEY in 02-langchain-models/.env to run this reference.")

# OpenAI's legacy completion endpoint is distinct from chat-completions.
llm = OpenAI(model="gpt-3.5-turbo-instruct", temperature=0)
response = llm.invoke("Explain a language model in one sentence.")
print(response)
