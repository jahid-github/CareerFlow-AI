# Job Discovery Agent

Ingest manual or permitted sources, normalize advertisements, validate active status and deadlines, deduplicate and store source references.

**Status:** Planned module. Implement per AGENTS.md and docs/roadmap.md; use synthetic fixtures and typed contracts before adding live integrations.

Discovery may run between weekly application batches. Retain employer/requisition IDs, normalized URLs and possible cross-source/repost aliases for history verification. Alert about deadlines before the next batch without automatically applying.
