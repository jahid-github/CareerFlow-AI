# Master Orchestration Agent

Owns state machine, task scheduling, shared context, bounded retries, checkpointing, approval and side-effect policy. Inputs: verified profile, jobs and user preferences. Outputs: workflow events and auditable state transitions.

**Status:** Planned module. Implement per AGENTS.md and docs/roadmap.md; use synthetic fixtures and typed contracts before adding live integrations.

Create at most one logical weekly application batch per configured local ISO week. Authenticate/resume the existing batch on repeats. Invoke History Verification before drafting and before any approved submission; route duplicates and uncertain cases to skip/review; report weekly outcomes. No live schedule without a configured weekday/time and explicit authorization.
