# Application History Verification Agent

**Status: planned module.** Owns the independent deterministic duplicate-application decision. Read the local application ledger, aliases and authorized imported manual records. Match exact employer/requisition IDs and confirmed aliases; use normalized job title/location and advertisement differences only to propose ambiguous matches for review. Distinguish genuinely new requisitions from reposts.

## Required gates

1. After matching, before generating CVs/letters, block prior submitted jobs or unresolved history.
2. Immediately before approved form/email submission, repeat the check and acquire a transactional reservation bound to the exact job, weekly batch, destination and approved document hashes.

Return a typed decision such as new_eligible, already_applied, history_review_required, pending_existing, or expired. Store matching evidence, prior states, timestamps, batch identity and reason. Previously sent applications remain blocked across weeks and outcomes. Uncertain delivery must be reconciled, not automatically retried. Never suppress all roles at one employer.

See [weekly policy](../../docs/weekly-application-policy.md) and [schedule config](../../config/weekly_application.json). History verification is not authorization to send; application execution remains a separate approved action. Use synthetic fixtures in tests.
