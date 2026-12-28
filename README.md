# CareerFlow AI

**A Self-Updating Multi-Agent Career Intelligence and Job Application Automation Platform**

CareerFlow AI is a local-first, modular career assistant for entry-level, trainee, internship, graduate and thesis positions. It combines deterministic Python automation with AI-assisted reasoning to maintain a verified career profile, discover suitable jobs and create individually structured application documents.

> **Status:** Project scaffold / Phase 0. Agents and integrations are planned, not operational. No live applications or emails are sent.

## Target roles

- Entry-level and junior ICT, cybersecurity, cloud and network engineering
- ICT and industrial automation, robotics, AI and ML engineering
- Trainee, internship, graduate programme and bachelor's thesis worker positions

## Architecture

```mermaid
flowchart TD
    M[Master Agent] --> P[Professional Profile Agent]
    M --> D[Job Discovery Agent]
    P --> K[Verified Career Knowledge Base]
    K --> J[Job Matching Agent]
    D --> J
    J --> R[Application History Verification Agent]
    R -->|New vacancy in weekly batch| C[Dynamic CV Agent]
    R -->|New vacancy in weekly batch| L[Cover Letter Agent]
    R -->|Already applied or uncertain| S[Skip or manual review]
    C --> Q[Quality and Compliance Agent]
    L --> Q
    Q --> H{Explicit user approval}
    H -->|Approved package| B[Final history and weekly batch check]
    B -->|Clear| A[Application Execution Agent]
    B -->|Duplicate or uncertain| S
    H -->|Revise| C
    A --> T[Tracking and Follow-up Agent]
    T --> M
    T --> R
```

## Weekly applications and duplicate prevention (planned)

The job discovery and profile agents may refresh throughout the week. Application preparation/submission is organized into **one batch per calendar week** in the configured timezone (multiple new suitable vacancies may be included in the batch).

The Application History Verification Agent must check the complete application history, including imported manual applications, before generating documents and again immediately before an approved submission. Previously submitted vacancies are skipped permanently, even if rediscovered on another site or in a later week. Different confirmed requisitions from the same employer remain eligible. Ambiguous history and uncertain submission receipts require manual review; no blind retries.

See [weekly application and history policy](docs/weekly-application-policy.md) and [schedule configuration](config/weekly_application.json). The weekday and time are deliberately unset; no automatic schedule or live submission is enabled.

## MCP integration layer (planned)

CareerFlow AI will support an optional, local-first Model Context Protocol (MCP) tool layer. LangGraph remains the workflow orchestrator, Ollama supplies reasoning, and deterministic Python remains the preferred execution method for stable operations. MCP is an adapter boundary, not a replacement for the agents or their approval policies.

Initial integrations: official GitHub MCP (read-only profile evidence), Playwright MCP (permitted browser inspection and later approved form workflows), restricted filesystem access, and authorized email/Drive adapters where useful. A custom CareerFlow MCP server may later expose validated job discovery, matching, CV planning and tracking operations to compatible clients. All MCP servers start disabled; no credentials or real user records belong in this repository.

See [MCP architecture and rollout](docs/mcp-integration.md), [MCP server configuration](config/mcp_servers.json) and [MCP adapter contracts](integrations/mcp/README.md).

## Principles

- One verified, continuously updated career knowledge base; a unique CV structure and cover letter per job.
- Evidence-backed claims, eligibility checks and professional document layout.
- Deterministic processing for extraction, filtering, storage and validation; AI for semantic reasoning and drafting.
- Private data stays local; dry-run by default; no submission without approval.
- Respect job-site access rules, authentication and rate limits.

## Planned technology

Python 3.11+, LangGraph, optional MCP Python SDK, Ollama (local Qwen model), Playwright, SQLite, python-docx, Jinja2, LibreOffice, Pydantic, Streamlit, Telegram and Gmail integrations. Start locally with free tools; cloud deployment is optional.

## Repository navigation

| Folder | Purpose |
| --- | --- |
| `config/` | Example preferences, job sources and policies |
| `agents/` | Ten specialized and orchestration agent modules |
| `knowledge_base/` | Evidence-backed career profile specifications |
| `workflows/` | Workflow contracts and orchestration |
| `integrations/` | Authorized source and delivery adapters |
| `integrations/mcp/` | Optional MCP client, registry, server adapters and gateway contracts |
| `document_engine/` | Dynamic document planning, rendering and validation |
| `database/` | Storage and schema design |
| `dashboard/` | User review, tracking and approval |
| `security/` | Privacy and policy controls |
| `tests/` | Test and acceptance criteria |
| `docs/` | Architecture and development roadmap |
| `deployment/` | Local-first deployment plans |
| `.github/workflows/` | CI and future approved scheduling |

## Getting started

```bash
git clone https://github.com/jahid-github/CareerFlow-AI.git
cd CareerFlow-AI
python -m venv .venv
```

Activate the environment on Windows PowerShell with `.venv\Scripts\Activate.ps1`, or Linux/macOS with `source .venv/bin/activate`. The dependencies in requirements.txt are proposed for implementation phases; install only when needed. Copy .env.example to .env locally and never commit real credentials.

Run the scaffold checks with `python -m unittest discover -s tests -v`.

Read [AGENTS.md](AGENTS.md), [architecture](docs/architecture.md) and [roadmap](docs/roadmap.md) before implementing anything. The first operational milestone is a verified job-specific CV and cover letter generated from a real advertisement, without submitting an application.
