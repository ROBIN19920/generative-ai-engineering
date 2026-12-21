"""Optional, untested OpenAI chat model reference; requires OPENAI_API_KEY."""
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()
if not os.getenv("OPENAI_API_KEY"):
    raise RuntimeError("OpenAI reference requires OPENAI_API_KEY in the module .env file.")
model = ChatOpenAI(model="gpt-4o-mini", temperature=0.2, max_tokens=256)
print(model.invoke("Explain an API in two sentences.").content)
