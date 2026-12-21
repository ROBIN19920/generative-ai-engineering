# Memory workflow

Without supplied history, each stateless API request is processed without earlier conversation turns. A context-aware application includes conversation history with a later request.

```mermaid
flowchart LR
  subgraph Stateless[Stateless interaction]
    U1[User turn 1] --> R1[API request 1]
    R1 --> A1[Response 1]
    U2[Follow-up turn] --> R2[API request 2 without history]
  end
  subgraph ContextAware[Context-aware conversation]
    U3[User turn 1] --> C1[Request 1]
    C1 --> A3[Response 1]
    A3 --> H[Conversation history]
    U4[Follow-up turn] --> C2[Request 2]
    H --> C2
    C2 --> A4[Response using context]
    A4 --> H
  end
```
