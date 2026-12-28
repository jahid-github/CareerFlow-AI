# Database

Planned SQLite storage for source snapshots, verified profile versions, claims/evidence, jobs, matching results, workflow events, document plans, approval records, submissions and recruiter responses. Schema/migrations here; actual database under ignored runtime_data/. Use migrations, transaction boundaries and unique job/submission constraints.

Planned ledger adds canonical vacancy identity, source URL aliases, user-confirmed manual application history, status event history, receipt evidence, history-check decisions, unique weekly batch key (local ISO week-year/week per user), and transactional vacancy reservation. Preserve submitted history across weeks; unknown outcome remains blocked until reconciled. Enforce database uniqueness and concurrency-safe acquisition; do not rely solely on text matching or AI decisions.
