# Chat models

Chat models generate responses from structured conversation messages, commonly system instructions and user messages. Use `invoke()` to submit a string or message sequence. The result is an AI message; `.content` contains its human-readable text. This practical interface contrasts with a traditional LLM completion interface, which accepts and returns plain text.

Each provider has its own integration package and credential: Groq uses `ChatGroq` and `GROQ_API_KEY`; Gemini uses `ChatGoogleGenerativeAI` and `GOOGLE_API_KEY`; OpenAI uses `ChatOpenAI`; Anthropic uses `ChatAnthropic`. Temperature influences output variability, while `max_tokens` or provider-specific output token settings limit generation length. Provider support and parameter names vary, so consult each integration reference when changing models.

Groq and Gemini are the active examples and require valid credentials and network access. The OpenAI and Anthropic scripts are optional, untested references and require keys not currently available. Run active examples from the module root using `python 02-chat-models/01_groq_chat_model.py` or `python 02-chat-models/02_gemini_chat_model.py`.
