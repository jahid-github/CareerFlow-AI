# Architecture

## Layers

- Presentation: local Streamlit dashboard and optional Telegram notifications.
- Orchestration: LangGraph master workflow, typed shared state and persistent checkpoints.
- Intelligence: common local Ollama adapter; semantic matching and evidence-backed generation.
- Deterministic services: eligibility, filtering, source normalization, validation and document rendering.
- Integration: authorized data sources; manual imports first; direct adapters and optional MCP client behind a shared policy gateway. Playwright and email only for approved paths.
- Persistence: SQLite and private filesystem for dated source snapshots and per-job application artifacts.

## Data flow

```mermaid
flowchart TD
  P[Master CV, LinkedIn export, GitHub evidence] --> S[Profile sync and verification]
  S --> K[(Approved career profile)]
  J[Authorized job sources] --> D[Normalize, deduplicate, check active]
  D --> M[Eligibility and matching]
  K --> M
  M --> W[Weekly batch controller]
  W --> I[Application History Verification Agent]
  DB[(Application history and aliases)] --> I
  I -->|New eligible| C[Job-specific CV section planning]
  I -->|New eligible| L[Letter and answers]
  I -->|Already applied or uncertain| SK[Skip or review]
  C --> V[Render and validate]
  L --> V
  V --> H{User approval}
  H -->|Revise| C
  H -->|Approved| F[Final history check and reservation]
  DB --> F
  F -->|Clear and in approved batch| X[Permitted application adapter]
  F -->|Duplicate or uncertain| SK
  X --> T[(Receipts and tracking)]
  T --> DB
```

## Weekly batching and application identity

The Master Agent allows one logical application batch per configured local ISO week. The schedule has no selected day/time and is disabled by default; discovery and profile refresh can run independently. The independent history agent queries the complete local ledger and imported manual records at shortlist and submission time. Use stable canonical vacancy and employer/requisition keys plus aliases, with transactions enforcing one reservation per canonical vacancy and one batch per local week. Ambiguous identity, unknown delivery, missing history or a changed approval fails closed into review. See [weekly application policy](weekly-application-policy.md).

## Optional MCP tool layer

```mermaid
flowchart TD
  A[LangGraph agents] --> S[Typed service interfaces]
  S --> G[Application policy gateway]
  G --> D[Deterministic Python adapters]
  G --> M[MCP client and server registry]
  M --> R[GitHub read-only adapter]
  M --> F[Restricted local filesystem]
  M --> P[Playwright permitted browser tasks]
  M --> E[Authorized email and Drive adapters]
  C[Optional custom CareerFlow MCP server] --> S
```

All external reads and writes remain subject to source authorization, least privilege and application-controlled approval. MCP server and tool metadata cannot override these constraints. The registry is initially disabled and discloses no personal directory paths or credentials. See [MCP integration](mcp-integration.md).

## Performance strategy

Use source fingerprints to skip unchanged inputs, deterministic filters before model calls, shared model inference, cached structured analyses and model-output validation. Default max AI concurrency is 1 for memory-constrained local machines. Benchmark before increasing concurrency. No assumed throughput or hiring probabilities. Keep deterministic operations direct; use MCP where integration reuse or flexible tool selection provides value. Limit tool listings, cache safe read results and avoid repeated model-driven browser calls.

## Deployment

Local-first with Python, Ollama and LibreOffice. Optional cloud model and infrastructure later after cost and privacy review. Use GitHub Actions for code-only CI initially, not real applicant records or live submission.
