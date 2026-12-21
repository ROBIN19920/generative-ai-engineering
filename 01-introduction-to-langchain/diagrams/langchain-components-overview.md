# LangChain components overview

The components have distinct responsibilities. The connections below show common ways they can support an application; they do not mean every application must use every component.

```mermaid
flowchart LR
  U[Application request] --> P[Prompts<br/>Structure instructions and input]
  P --> M[Models<br/>Generate text or embeddings]
  C[Chains<br/>Connect processing steps] --> P
  C --> M
  I[Indexes<br/>Prepare and retrieve knowledge] --> P
  H[Memory<br/>Provide conversation history] --> P
  A[Agents<br/>Choose tools and coordinate steps] --> T[Tools]
  T --> A
  A --> M
  M --> O[Application output]
```
