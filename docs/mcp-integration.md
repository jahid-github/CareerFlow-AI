# Model Context Protocol integration

**Status: design and scaffold only.** No MCP server is connected or running, and no credentials, real browser profiles, external tool names or executable server commands are configured.

## Why MCP is optional

CareerFlow AI is a local-first multi-agent platform. LangGraph orchestrates tasks; Ollama reasons; direct Python services perform predictable work. MCP provides a standardized interface to external tools and data sources. Use MCP when a trusted server avoids redundant integration work, not for every function. Ordinary file access, filtering, scoring, rendering, database access and stable API calls can remain direct. The first MVP must work without MCP.

## Planned integrations

| Adapter | Intended use | Initial access |
| --- | --- | --- |
| [GitHub MCP](https://github.com/github/github-mcp-server) | Repository evidence for profile updates | Read-only |
| [Playwright MCP](https://github.com/microsoft/playwright-mcp) | Permitted job-page inspection; later approved form preparation | Isolated, constrained, no uncontrolled actions |
| [Filesystem MCP reference](https://github.com/modelcontextprotocol/servers/tree/main/src/filesystem) | Authorized local CV/profile inputs | Read-only, canonical directory boundary; prefer direct access where simpler |
| Gmail | Recruiter replies and drafts | Authorized API or vetted server, no send |
| Google Drive | Explicitly authorized profile/doc imports | Authorized API or vetted server, no unrestricted access |
| CareerFlow MCP (custom) | Typed reusable job/profile/draft/status capabilities | Local scoped APIs, no live submission |

Official reference servers are examples and require a security review before use. No particular Gmail/Drive MCP implementation has been selected. Open-source software can be free while a hosted API, cloud runtime or model incurs costs; no paid integration is required.

## Integration contracts

Agent -> typed service -> application policy gateway -> direct adapter or MCP client -> approved server/tool. Internal capability names are not provider tool identifiers; discover and review exact tool names, schemas and behavior before allowlisting any. The client must not expose unrestricted discovered tools to the model. The registry at config/mcp_servers.json is descriptive configuration, not an executable connection definition. An empty allowlist denies all calls. Store executable commands, paths and secrets only in local ignored configuration after review.

For each call, authenticate and authorize the caller; check server identity and pinned version, tool allowlist, schema and arguments; constrain target paths/domains, classify side effects independently; validate per-application approval when needed; set timeout and output limits; redact sensitive content; persist a minimal audit outcome. Block unexpected tools/schema changes and untrusted instructions. Never treat server annotations as proof of safety. Never blindly retry or resend an uncertain external write. Reuse approval rules for direct and MCP adapters.

## Rollout

1. Phase 1: typed client interface and mocked transport; default-deny registry; no network calls.
2. Phase 2: read-only GitHub tool mapping and evidence extraction; user verification of new claims.
3. Phase 3: permitted job discovery; manual imports and deterministic scraping/feed adapters first, optional restricted browser inspection.
4. Phase 8–9: policy gateway, approval binding, audited constrained application preparation; only then evaluate authorized browser/email actions.
5. Phase 12: optional authenticated local custom MCP server; scoped tools for job search, matching, CV planning, draft generation, validation and status. Do not expose a live submission capability.

## Acceptance criteria

- Core workflow works with MCP disabled.
- Mock calls deny unknown servers/tools, altered schemas, unauthorized paths, remote private-data transfer and unapproved actions.
- Tool operations cannot alter a verified profile or send applications without independent approval.
- Credentials and real personal documents are never committed or logged.
- Browser sessions are isolated; CAPTCHA/MFA/ambiguous declarations require human intervention.
- MCP failure produces a safe recoverable error or permitted direct-adapter fallback; never silently retries an uncertain submission.

## References

- [MCP documentation](https://modelcontextprotocol.io/)
- [Official Python SDK](https://github.com/modelcontextprotocol/python-sdk)
- [MCP reference servers](https://github.com/modelcontextprotocol/servers)

## Weekly history gate

MCP adapters and direct adapters obey the same weekly application batch and independent history verification gates. The final history decision and transactional reservation must happen before any approved external side effect. MCP tool calls cannot bypass prior-application checks, weekly window or per-application approval. See [weekly application policy](weekly-application-policy.md).
