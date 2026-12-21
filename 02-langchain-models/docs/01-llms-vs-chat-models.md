# LLMs and chat models

An LLM is the underlying text-generation capability: it predicts likely continuations based on context. A completion-style API exposes that capability with a plain text prompt and a plain text result. A chat model uses a message-oriented interface, where roles such as system, human, and assistant make conversation structure explicit.

In LangChain, both model types can be called with `invoke()`, but their inputs, outputs, and provider endpoints differ. Chat model invocation returns an AI message object; its `.content` is the response text. Chat models may use a completion endpoint under the hood, but that does not make them interchangeable with a traditional completion model interface. Choose the chat interface for role-based conversation and the completion interface when working with a provider's text-completion API.
