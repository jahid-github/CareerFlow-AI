# Architecture

## Layers

- Presentation: local Streamlit dashboard and optional Telegram notifications.
- Orchestration: LangGraph master workflow, typed shared state and persistent checkpoints.
- Intelligence: common local Ollama adapter; semantic matching and evidence-backed generation.
- Deterministic services: eligibility, filtering, source normalization, validation and document rendering.
- Integration: authorized data sources; manual imports first; Playwright and email only for approved paths.
- Persistence: SQLite and private filesystem for dated source snapshots and per-job application artifacts.

## Data flow

```mermaid
flowchart TD
  P[Master CV, LinkedIn export, GitHub evidence] --> S[Profile sync and verification]
  S --> K[(Approved career profile)]
  J[Authorized job sources] --> D[Normalize, deduplicate, check active]
  D --> M[Eligibility and matching]
  K --> M
  M --> C[Job-specific CV section planning]
  M --> L[Letter and answers]
  C --> V[Render and validate]
  L --> V
  V --> H{User approval}
  H -->|Revise| C
  H -->|Approved| X[Permitted application adapter]
  X --> T[(Receipts and tracking)]
```

## Performance strategy

Use source fingerprints to skip unchanged inputs, deterministic filters before model calls, shared model inference, cached structured analyses and model-output validation. Default max AI concurrency is 1 for memory-constrained local machines. Benchmark before increasing concurrency. No assumed throughput or hiring probabilities.

## Deployment

Local-first with Python, Ollama and LibreOffice. Optional cloud model and infrastructure later after cost and privacy review. Use GitHub Actions for code-only CI initially, not real applicant records or live submission.
