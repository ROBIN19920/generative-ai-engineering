# 02 — LangChain Models

This module explores three model interfaces used in GenAI applications: completion style LLMs, conversational chat models, and embedding models. It builds on [01 — Introduction to LangChain](../01-introduction-to-langchain/README.md).

## Learning objectives

- Explain the difference between text completion and message based chat interfaces.
- Call provider models with LangChain's `invoke()` method.
- Generate vectors for queries and document collections.
- Rank text by cosine similarity and understand why embeddings support semantic search and RAG.
- Distinguish runnable Groq/Gemini examples from optional provider references.

## Model map

```mermaid
flowchart LR
  T[Plain text] --> L[Completion LLM]
  M[Messages: system, human] --> C[Chat model]
  D[Documents] --> E[Embedding model]
  Q[Search query] --> E
  E --> V[Numeric vectors]
  V --> S[Cosine similarity / retrieval]
```

LLMs generate text from text prompts. Chat models accept structured messages and return an assistant message. Embedding models map text to vectors whose geometry can represent semantic relationships. Chat APIs often use completion internally, but their LangChain interfaces are not interchangeable with the traditional completion API.

## Folder navigation

- [01 — LLM models](01-llm-models/README.md): a traditional OpenAI completion reference.
- [02 — Chat models](02-chat-models/README.md): Groq, Gemini, and optional OpenAI/Anthropic references.
- [03 — Embedding models](03-embedding-models/README.md): Gemini and local Hugging Face embeddings plus similarity ranking.
- [Concept notes](docs/01-llms-vs-chat-models.md), [embeddings](docs/02-embedding-models.md), and [provider comparison](docs/03-provider-comparison.md).

## Providers and status

| Example | Provider/key | Status |
| --- | --- | --- |
| Groq chat | Groq / `GROQ_API_KEY` | Active; requires service and key to run |
| Gemini chat and embeddings | Google / `GOOGLE_API_KEY` | Active; requires service and key to run |
| Local embeddings | Hugging Face model download; no API key | Active; first run downloads weights |
| OpenAI completion/chat | OpenAI / `OPENAI_API_KEY` | Optional reference, not tested here |
| Anthropic chat | Anthropic / `ANTHROPIC_API_KEY` | Optional reference, not tested here |

## Install and configure

From this directory, create a virtual environment and install dependencies:

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
```

Put your own Groq and Google keys in `.env`. The root `.gitignore` excludes it. Never commit credentials. Reference scripts require the corresponding optional provider key.

## Run examples

Run commands from `02-langchain-models/`:

```bash
python 02-chat-models/01_groq_chat_model.py
python 02-chat-models/02_gemini_chat_model.py
python 03-embedding-models/01_gemini_embed_query.py
python 03-embedding-models/02_gemini_embed_documents.py
python 03-embedding-models/03_huggingface_local_embeddings.py
python 03-embedding-models/04_document_similarity.py
```

Optional references: `python 01-llm-models/01_openai_llm_reference.py`, `python 02-chat-models/03_openai_chat_model_reference.py`, and `python 02-chat-models/04_anthropic_chat_model_reference.py`.

## Key takeaways

- Use chat model interfaces for role-based conversations and inspect the returned message's `.content` for text.
- Keep provider packages and credential variables explicit.
- Compare vectors created by the same embedding model and compatible task configuration.
- Similarity scores are relative to the chosen collection and are not calibrated probabilities.

Technical learning sequence reference: [campusx-official/langchain-models](https://github.com/campusx-official/langchain-models). The examples here are independently organized and documented.
