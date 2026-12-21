# Chains workflow

```mermaid
flowchart TB
  subgraph Sequential
    S1[English text] --> S2[Translate to Hindi]
    S2 --> S3[Summarize Hindi text]
  end
  subgraph Parallel
    P0[Shared input] --> P1[Generate report A]
    P0 --> P2[Generate report B]
    P0 --> P3[Generate report C]
    P1 --> PC[Combine reports]
    P2 --> PC
    P3 --> PC
  end
  subgraph Conditional
    F[Customer feedback] --> D{Sentiment?}
    D -->|Positive| POS[Positive feedback path]
    D -->|Negative| NEG[Negative feedback path]
  end
```
