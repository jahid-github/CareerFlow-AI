# Development roadmap

- [x] Phase 0: Repository scaffold, requirements and optional MCP architecture/registry, weekly scheduling and application history gate design.
- [ ] Phase 1: Setup local environment, typed domain schemas, data directories, config, SQLite migrations, shared model adapter, MCP client interface and default-disabled tool registry, application ledger and weekly batch schema, and tests.
- [ ] Phase 2: Master CV and authorized profile import, GitHub evidence extraction, verification and versioning; optional read-only GitHub MCP with mock tests.
- [ ] Phase 3: Manual job import then allowed-source discovery, normalization, active status, cross-source identity normalization and deduplication; optional permitted read-only browser MCP usage.
- [ ] Phase 4: Mandatory eligibility, ranking, gap explanations and Application History Verification Agent with imported records; block duplicates before drafting.
- [ ] Phase 5: Dynamic CV planning, content selection, DOCX/PDF renderer, layout verification and provenance.
- [ ] Phase 6: Cover letters, application answers, email drafts.
- [ ] Phase 7: Quality gates, synthetic end-to-end job package, approval review; first MVP milestone.
- [ ] Phase 8: Persistent Master Agent, bounded retry, recovery, idempotency; unique weekly batch, per-vacancy reservations and resume semantics; shared MCP/direct-adapter security gateway.
- [ ] Phase 9: Approved form/attachment/email preparation, permitted submission, final duplicate/weekly-window check and receipt verification; restricted browser/email tools only after approval gates are tested.
- [ ] Phase 10: Tracking, history reconciliation and authorized recruiter response classification.
- [ ] Phase 11: Local dashboard, Telegram notification and profile/job schedules, configurable disabled-by-default weekly application batch, deadline alerts and weekly reports.
- [ ] Phase 12: Security hardening, tests, documentation, optional cloud deployment; optionally expose scoped CareerFlow MCP tools (no live submission).

## Acceptance gates

MVP: one eligible job from an actual advertisement, verified facts, different ordered CV sections for different postings, polished DOCX/PDF, tailored cover letter, validation report and a pending approval (no submit). Final: demonstrated authorization gate, no duplicate submission across sources/reposts/weeks, one batch per configured week, verified receipt, tracking and recovery; no personal records in Git.
