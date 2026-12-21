"""Call a Gemini chat model through LangChain."""
import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()
if not os.getenv("GOOGLE_API_KEY"):
    raise RuntimeError("Missing GOOGLE_API_KEY. Add it to 02-langchain-models/.env.")

model = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.2, max_output_tokens=256)
response = model.invoke("Explain what an API is in two short sentences.")
print(response.content)
