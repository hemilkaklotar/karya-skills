# Implementation Standards Reference

Concrete engineering rules for backend, CLI, worker, and data-layer code written by `nirmana`.

## Contract-First Coding Loop

1. Confirm input/output schema and error union from `sanrachana` (no guessing field names).
2. Confirm failing behavioral test exists via `pariksha` (Red phase) before modifying domain logic.
3. Implement minimal pure domain logic first, keeping external I/O behind adapter functions.
4. Wire handler/CLI adapter: parse → authorize → execute domain → serialize → map typed errors.
5. Re-run typecheck + lint + targeted test suite (Green phase); keep formatting clean.

## Error Handling & Resilience

- Distinguish **domain/user errors** (400/404/409/422 with safe human message + code) from **unexpected faults** (500 with correlation ID, redacted details).
- Never catch and discard exceptions; either handle with explicit fallback semantics, wrap with context and rethrow, or convert at the boundary.
- Attach explicit **timeouts** and bounded retries (exponential backoff + jitter, retry idempotent operations only) to every outbound network call.
- Guard concurrent writes against race conditions using DB unique constraints, transactions, or optimistic version checks (`WHERE version = ?`).
- Enforce explicit pagination limits (`limit` capped server-side) on all list queries—never return unbounded result sets.

## Safe Database & Migration Checklist

- Always use **parameterized queries / prepared statements**; never concatenate user input into SQL strings.
- Prefer additive expand-then-contract migrations:
  1. Add nullable column / new table / new index without breaking live code.
  2. Backfill idempotently in bounded batches.
  3. Switch reads/writes cleanly and verify via `pariksha`.
  4. Drop deprecated columns only in a follow-up release.
- Define `NOT NULL`, `UNIQUE`, `CHECK`, and `FOREIGN KEY` constraints at the DB layer so invariants hold beyond one app path.
- Add indexes for every `WHERE`, `JOIN`, and `ORDER BY` hot path (verify via `vega` `EXPLAIN QUERY PLAN`).
- Keep seed data deterministic and strictly separated from production migrations.

## Proof-of-Concept Rule & Logging

- When touching a third-party API, webhook, or runtime primitive for the first time, run a tiny isolated smoke test proving payload shape, auth headers, and error codes before writing full abstraction layers.
- Emit structured JSON logs with timestamp, level, request/trace ID, route/job name, and duration—never log passwords, bearer tokens, session cookies, API keys, or raw PII.
- Delete temporary debug scripts and fixture dumps before emitting `status: ready`.
