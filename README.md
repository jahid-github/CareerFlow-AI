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
    J --> C[Dynamic CV Agent]
    J --> L[Cover Letter Agent]
    C --> Q[Quality and Compliance Agent]
    L --> Q
    Q --> H{Explicit user approval}
    H -->|Approved package| A[Application Execution Agent]
    H -->|Revise| C
    A --> T[Tracking and Follow-up Agent]
    T --> M
```

## Principles

- One verified, continuously updated career knowledge base; a unique CV structure and cover letter per job.
- Evidence-backed claims, eligibility checks and professional document layout.
- Deterministic processing for extraction, filtering, storage and validation; AI for semantic reasoning and drafting.
- Private data stays local; dry-run by default; no submission without approval.
- Respect job-site access rules, authentication and rate limits.

## Planned technology

Python 3.11+, LangGraph, Ollama (local Qwen model), Playwright, SQLite, python-docx, Jinja2, LibreOffice, Pydantic, Streamlit, Telegram and Gmail integrations. Start locally with free tools; cloud deployment is optional.

## Repository navigation

| Folder | Purpose |
| --- | --- |
| `config/` | Example preferences, job sources and policies |
| `agents/` | Nine specialized and orchestration agent modules |
| `knowledge_base/` | Evidence-backed career profile specifications |
| `workflows/` | Workflow contracts and orchestration |
| `integrations/` | Authorized source and delivery adapters |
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
