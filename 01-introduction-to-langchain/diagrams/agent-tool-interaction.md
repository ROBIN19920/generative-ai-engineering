# Agent and tool interaction

```mermaid
flowchart TD
  U[User request] --> R[Reason about request and decompose task]
  R --> S[Select a tool]
  S --> T[Execute tool]
  T --> O[Observe tool result]
  O --> C{More steps needed?}
  C -->|Yes| R
  C -->|No| F[Compose final response]
  F --> U
```
