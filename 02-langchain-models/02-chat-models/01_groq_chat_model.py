"""Call a Groq hosted chat model."""
import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()
if not os.getenv("GROQ_API_KEY"):
    raise RuntimeError("Missing GROQ_API_KEY. Add it to 02-langchain-models/.env.")

model = ChatGroq(model="llama-3.3-70b-versatile", temperature=0.2, max_tokens=256)
response = model.invoke("Explain what an API is in two short sentences.")
print(response)
print("\nContent:\n", response.content)
