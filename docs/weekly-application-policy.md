# Weekly application cadence and duplicate prevention

**Status: requirements and scaffold only.** No scheduler or agent is operational; no emails or applications are sent.

## Cadence

- Application workflow uses one logical batch per configured local calendar week (ISO week-year/week). A batch can include multiple new suitable vacancies; this is not a one-vacancy-per-week limit.
- Initial timezone: Europe/Helsinki. Weekday and local time have not been chosen. Schedule stays disabled until the user configures them. At runtime, handle timezone changes/DST explicitly.
- Discovery and profile synchronization may run more often, but applications wait for the next configured batch. Notify promptly if a deadline falls before the next batch, without automatically sending an early application.
- Persist a unique week key and batch ID. Repeated triggers, process failures and reboots resume the same batch, not a second batch. Resume within its configured week using persisted progress. Unresolved approvals or expired jobs are reviewed/deferred at week boundary.
- Each application requires user approval of exact job, weekly batch, destination, answers and document hashes; a schedule never grants approval. No live submission in dry-run.

## Complete application history

The independent Application History Verification Agent maintains a deterministic gate against the canonical ledger, authorized imports and verified employer receipts. Users must import their already-submitted manual/external applications or reconcile missing records. The system cannot reliably know applications whose evidence was not provided; incomplete or ambiguous history must be reviewed.

Use canonical employer identity and a verified requisition ID where available, plus normalized canonical URL and confirmed source aliases. Compare normalized role/location and advertisement content evidence to flag uncertain reposts. Different confirmed requisitions from one company are distinct. Never treat a fuzzy match alone as definitive; ask the user when identity is ambiguous.

| History | Result |
| --- | --- |
| Same vacancy submitted last week | Already applied; skip |
| Same vacancy submitted this week | Already applied; skip |
| Same vacancy submitted, then rejected or withdrawn | Already applied; skip |
| Same vacancy on two websites / confirmed repost | Already applied or existing pending job; do not create a duplicate |
| Same employer, different confirmed vacancy ID | Evaluate eligibility normally |
| Unknown delivery outcome / conflicting records | Hold for manual reconciliation; do not resend |
| Verified failure before any external submission | Review and retry only if permitted within current/new approved weekly batch |
| No matching record, verified history complete | Eligible for normal matching and drafting |

## Required execution gates

1. Before drafting: classify each shortlisted vacancy and skip all previously submitted vacancies; route uncertain identity/history to review; persist evidence and reason.
2. Immediately before any external send/upload/submit that constitutes application execution: check current status, current weekly batch, approval hashes, and current history; acquire an atomic per-vacancy reservation in the database. Prevent concurrent sends and duplicate side effects across browser and email paths.
3. After the operation: persist a verified receipt as submitted. If delivery is uncertain, persist unknown status and block future sends until reconciliation. Do not blindly retry based on a network timeout.

## Storage and reports

Store history under private local storage, not Git. Design unique job aliases, one weekly batch key per user/week, transaction-backed vacancy reservations, immutable history events and receipt/status records. Keep timestamp, employer, title, source URLs and aliases, requisition identity, source of history evidence, batch ID, status and reason. Retain minimal necessary personal data with controlled deletion/export; never upload history to public CI.

Weekly report: discovered and eligible jobs, previously applied and skipped, ambiguous items needing review, expired or soon-due jobs, prepared/awaiting approval, verified submissions, and uncertain/failed outcomes.

## Acceptance tests planned

- Exact requisition appears in different weeks and different permitted sources: one submission only.
- Same employer and role title but distinct confirmed requisition IDs: eligible for independent review.
- Manual historical record, rejection and withdrawal remain excluded.
- Ambiguous repost, missing history or unknown receipt requires review rather than send.
- Repeating a trigger/resuming after failure does not create another batch or send.
- Two workers racing on the same vacancy: at most one reservation and no repeat external delivery.
- Job with deadline before next batch is alerted; no automatic off-schedule application.
- Schedule disabled and unset day/time: no live execution.
- Approval remains mandatory and invalidates on changed batch, destination or document hashes.
