# Observability & Rollback Playbook

Minimal, high-signal production telemetry and fast rollback checklist tailored for a solo engineer.

## Health & Readiness Endpoints

- **`GET /health` (liveness)**: Cheap `200 OK` JSON returning `{ "status": "ok", "version": "<git-sha>" }`—no expensive downstream queries.
- **`GET /ready` (readiness)**: Verifies critical dependencies (DB connectivity, required config loaded) with short timeout (`<= 2s`); returns `503` when unhealthy so load balancers stop routing traffic.

## Structured Logging Standard

Emit single-line JSON logs containing:
- `ts` (ISO-8601 UTC), `level` (`info|warn|error`), `service`, `version` (git SHA)
- `request_id` / `trace_id`, `route` or `job`, `status_code`, `duration_ms`
- `error_code` and sanitized `message` on failures
- **Strictly redact**: passwords, bearer tokens, cookies, API keys, webhook signatures, and sensitive PII.

## Solo-Operator SLO Alerts (Avoid Alert Fatigue)

Alert ONLY on actionable user-impacting conditions:
1. **Availability**: Error rate (`5xx` or failed job ratio) `> 1%` over 5 minutes, OR `/ready` fails twice consecutively.
2. **Latency**: p95 API latency breaches `vega` threshold (`> 500ms` reads / `> 1000ms` writes) sustained for 10 minutes.
3. **Crash / Frontend Errors**: Unhandled exception spike (Sentry / OpenTelemetry / platform logs) tied to a new release SHA.
4. **Cost / Quota**: Billing, queue backlog, or DB storage approaching 80% quota threshold.
5. **Certificate / Domain**: TLS expiry `< 14 days` or DNS mismatch.

## Post-Deploy Smoke Check (Via `pariksha`)

Within 2 minutes of promotion:
1. Confirm `/health` reports the **new commit SHA** and `/ready` returns `200`.
2. Hit primary read route and confirm valid schema response + expected `vega` latency range.
3. Confirm protected endpoint rejects unauthenticated call (`401` / `403`).
4. Load landing/critical UI flow cleanly with zero `console.error` / `pageerror`.

## One-Command Rollback Playbook

1. **Detect**: Trigger on failed smoke check, 5xx spike, or crash surge after release.
2. **Roll Back App FIRST** (never debug live while broken):
   - Edge/Workers: re-promote previous deployment version ID.
   - Containers/PaaS: redeploy previous immutable `<git-sha>` image tag.
   - Git: revert release commit on `main` if deploying from HEAD.
3. **Database Compatibility**: Because migrations follow **expand → migrate → contract**, the prior app version continues running cleanly without destructive DB rollback. Restore snapshot ONLY for verified data corruption.
4. **Verify**: Re-run `/health` (confirm previous SHA) and `pariksha` smoke checks.
5. **Follow Up**: Capture root cause, add a reproducing `pariksha` regression test, fix forward safely, and document the trigger in a brief postmortem note.
