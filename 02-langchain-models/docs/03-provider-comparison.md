# Provider comparison

| Integration | LangChain class | Credential | This module's use |
| --- | --- | --- | --- |
| Groq | `ChatGroq` (`langchain-groq`) | `GROQ_API_KEY` | Active chat example |
| Google Gemini | `ChatGoogleGenerativeAI`, `GoogleGenerativeAIEmbeddings` (`langchain-google-genai`) | `GOOGLE_API_KEY` | Active chat and embedding examples |
| OpenAI | `OpenAI`, `ChatOpenAI` (`langchain-openai`) | `OPENAI_API_KEY` | Optional completion and chat references |
| Anthropic | `ChatAnthropic` (`langchain-anthropic`) | `ANTHROPIC_API_KEY` | Optional chat reference |
| Hugging Face local | `HuggingFaceEmbeddings` (`langchain-huggingface`) | None for public model | Active local embedding example |

Provider classes share useful LangChain conventions such as `invoke()` but do not have identical capabilities, model catalogs, parameter names, limits, or billing. Keep credentials in ignored local `.env` files and consult current provider documentation before selecting a replacement model. The Hugging Face API token placeholder is included for future hosted Hub use; local inference on the public model does not require it.
