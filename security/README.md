# Security and privacy

See AGENTS.md. Implement least-privilege adapters, local encrypted or OS-protected secrets, approval binding, untrusted-input handling, sanitized exports, data retention and deletion. Keep real PII, tokens, browser storage and emails out of Git and CI artifacts. No unattended submission by default.

## MCP threat model

Treat servers, tool metadata, returned page content and documents as untrusted. Allowlist exact server/tool identities, verify schema and side effects independently, enforce canonical paths/domain constraints, per-call authorization and minimal audit logs. Reject prompt injection, poisoned tool descriptions, confused-deputy access, unexpected server changes, credential or PII disclosure, browser session leakage and duplicate side effects. Keep remote data transfer disabled by default and fail closed. Use synthetic tests for deny-by-default, changed schemas, traversal/symlink escapes, unapproved writes, and uncertain submission receipts. See [MCP design](../docs/mcp-integration.md).

## Weekly and application-history controls

Require persistent transactional batch and vacancy reservations; recheck duplicate history at the final send boundary across all adapters. Unknown/ambiguous outcomes fail closed and need reconciliation. Restrict history import and records to private storage; minimize logged details. No live schedule until weekday/time and approval requirements are configured.
