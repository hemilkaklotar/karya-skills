# Agentic Architecture Reference

Guidelines for keeping architectures simple, strongly typed, and effortless for both solo engineers and AI coding agents to navigate.

## Vertical-Slice Layout

Prefer feature cohesion over sprawling global layer directories:

```text
src/
├── features/
│   ├── auth/          # contract.ts, domain.ts, repo.ts, handler.ts, ui/, auth.test.ts
│   └── billing/       # contract.ts, domain.ts, repo.ts, handler.ts, ui/, billing.test.ts
├── platform/          # thin shared adapters: db, logger, env, http-client
└── shared/            # pure primitives only (no domain rules, no I/O)
```

- Every feature exposes a tiny public surface (`index.ts` / `mod.rs` / `__init__.py`).
- Cross-feature imports go through public contracts only—never reach into another feature's private repo/DB helpers.
- Shared primitives stay minimal; duplicate 5 lines twice before inventing a fragile shared utility.

## Schema-First Boundary Rules

- Validate untrusted input (HTTP bodies, query params, webhooks, CLI args, env vars, external API JSON) at the outer boundary using runtime schemas (Zod, Valibot, Pydantic v2, `serde`).
- Reject unknown/malformed fields early with structured machine-readable error codes (`{ code, message, field? }`).
- Pair every write endpoint performing side effects (payments, webhooks, job creation) with an explicit idempotency key or unique constraint.
- Design database migrations as **expand → migrate → contract** so rollbacks stay safe without downtime.
- Derive frontend TypeScript types directly from backend OpenAPI/JSON Schema or shared contract packages—never hand-maintain duplicate DTOs.

## One-Page ADR Template

Create an ADR only for durable choices (data store, auth model, deployment target, major library, cross-cutting convention):

```markdown
# ADR-000: <Short Decision Title>

- **Status**: Proposed | Accepted | Superseded by ADR-XXX
- **Date**: YYYY-MM-DD

## Context
2–4 sentences describing the concrete constraint or problem.

## Decision
1–2 crisp sentences stating what we will do.

## Alternatives Considered
- **Option A**: Why rejected (cost, complexity, risk).
- **Option B**: Why rejected.

## Consequences
- Positive outcomes and accepted trade-offs.
- Revisit trigger (metric or event that invalidates this choice).
```

## Anti-Overengineering Gates

- Default to a **modular monolith** + single relational DB (Postgres or SQLite/D1) until measured scale forces splitting.
- Reject premature abstractions: require 3 concrete callers before extracting a generic framework helper.
- Keep config flat and typed; fail fast at boot when required env vars are missing.
- Prefer explicit control flow and early returns over clever reflection, metaprogramming, or deep inheritance trees.
- Keep every module concise enough (~150–300 lines) to fit cleanly in a single agent read alongside its test file.
