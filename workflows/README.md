# Workflows

Implement persistent LangGraph state with explicit transitions listed in AGENTS.md. Keep adapter contracts typed, profile sync and discovery independent, generation bounded by memory, validation before approval, and submission disabled by default. Use job fingerprints and approved artifact hashes for idempotency. No live scheduled workflows until verified.

Weekly workflow: collect new jobs, match, history gate, draft and validate, per-job approval, final history check plus transactional reservation, permitted delivery during the configured batch, receipt and tracking. A repeated trigger resumes the same batch. If history is uncertain or prior application is confirmed, skip/review; discovery and profile sync can run independently.
