"""Optional, untested Anthropic chat model reference; requires ANTHROPIC_API_KEY."""
import os
from dotenv import load_dotenv
from langchain_anthropic import ChatAnthropic

load_dotenv()
if not os.getenv("ANTHROPIC_API_KEY"):
    raise RuntimeError("Anthropic reference requires ANTHROPIC_API_KEY in the module .env file.")
model = ChatAnthropic(model="claude-3-5-haiku-latest", temperature=0.2, max_tokens=256)
print(model.invoke("Explain an API in two sentences.").content)
