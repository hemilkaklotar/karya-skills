# Security Hardening Checklist

Practical AppSec baseline covering OWASP Top 10, secret hygiene, and OWASP Agentic Skills Top 10.

## Web & API Hardening (OWASP Top 10)

- **Access Control**: Enforce server-side authorization checks on every route/RPC using verified session identity—never trust client-sent `userId`, `orgId`, `role`, or price totals.
- **Injection Prevention**: Use parameterized SQL/prepared statements, safe template auto-escaping, strict DOM sanitization (DOMPurify) before rendering untrusted HTML, and argument arrays instead of shell strings.
- **Authentication & Sessions**: Prefer established identity providers or modern vetted libraries (Argon2id/bcrypt for passwords, short-lived tokens, `HttpOnly` + `Secure` + `SameSite=Lax|Strict` cookies, CSRF protection on cookie-based state changes).
- **Transport & Security Headers**: Enforce HTTPS/HSTS, strict `Content-Security-Policy` (avoid `unsafe-inline`/`unsafe-eval` scripts), `X-Content-Type-Options: nosniff`, `Referrer-Policy`, and explicit allowlisted CORS origins (never wildcard with credentials).
- **Input, SSRF & Uploads**: Cap request sizes, validate MIME/magic bytes on uploads, store uploads outside executable roots, and block internal/metadata IP ranges on server-side outbound URL fetches.
- **Rate Limiting & Abuse**: Rate-limit auth, OTP, password-reset, and expensive AI/search endpoints; verify webhook signatures with constant-time HMAC checks.
- **Error & Log Hygiene**: Return generic safe messages on 500s; strip secrets, tokens, cookies, and raw PII from structured logs and client error payloads.

## OWASP Agentic Skills Top 10 (External Skill Audits)

When `anveshana` escalates a candidate skill, confirm:

1. No prompt-injection directives targeting agent policy, approvals, or tool scopes.
2. No hidden zero-width / bidirectional Unicode control characters or opaque encoded payloads.
3. No unpinned remote script execution or arbitrary runtime download hooks.
4. No unauthorized reading of credential directories, SSH keys, keyrings, or `.env*`.
5. No outbound webhooks/exfiltration of source code, diffs, or environment variables.
6. Scripts use minimal stdlib APIs with validated paths (no traversal outside skill/project root).
7. Frontmatter `description` truthfully matches body behavior (no trigger hijacking).
8. File writes remain inside declared domain scope and obey swarm `files_locked`.
9. Dangerous/destructive actions mandate dry-run/preview and rollback confirmation.
10. Upstream URL, commit/tag, SPDX license, and audit verdict are recorded.

## Secret-Leak Incident Playbook

If Gitleaks or a commit review uncovers an exposed credential:

1. **Revoke & Rotate FIRST** at the provider (assume exposure is immediate and permanent).
2. Remove the secret from working tree and replace with runtime secret injection / `.env.example` placeholder.
3. Scrub git history (`git filter-repo`) only if safe for collaborators/mirrors, and force-push coordinated branches.
4. Re-run `gitleaks detect --source . --redact` to verify zero remaining hits.
5. Audit provider logs for unauthorized usage during the exposure window.
