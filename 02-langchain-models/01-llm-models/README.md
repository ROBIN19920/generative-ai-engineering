# LLM models

A large language model predicts and generates text from a text context. A traditional completion interface accepts a string prompt and returns generated text. In LangChain, `OpenAI` from `langchain_openai` provides this completion style. This differs from chat models, which accept role-labeled messages and return an assistant message.

The example initializes a model with a model identifier and generation settings, then calls `invoke(prompt)`. The returned value is text. This is an optional OpenAI reference: it needs `OPENAI_API_KEY`, which is not available for this project, so it is intentionally untested. Groq's supported interface here is `ChatGroq`, a chat completion interface; it is not a drop-in replacement for this legacy completion API.

Run from the module directory with OpenAI credentials configured: `python 01-llm-models/01_openai_llm_reference.py`.
