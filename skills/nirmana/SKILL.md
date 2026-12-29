---
name: nirmana
description: >
  Implements backend code, API endpoints, server handlers, CLI commands,
  business logic, database migrations, background jobs, and root-cause bug
  fixes with strict typing and atomic diffs. Use whenever the user asks to
  write or fix an endpoint, add business logic, create a SQL or DB migration,
  build a worker/webhook/cron job, fix a 500 error, race condition, or runtime
  bug in an existing codebase. Do NOT use for CSS/Tailwind/UI styling or WCAG
  layout work, writing standalone test suites, dependency CVE audits,
  behavior-preserving refactors, or CI/CD deployment workflows.
license: MIT
compatibility: Compatible with Agent Skills (agentskills.io) coding agents and multi-agent swarms.
metadata:
  version: "1.1.0"
  stage: "05-implement"
  swarm_role: "fullstack-implementer"
  triggers:
    - "implementing backend APIs, domain logic, CLI tools, or background jobs"
    - "writing safe idempotent database migrations and repository adapters"
    - "debugging and fixing root-cause backend or runtime bugs"
  consumes:
    - ".karya/architecture.md (boundary contracts)"
    - "failing test contract from pariksha"
    - ".agent-cache/CONTEXT.md"
  produces:
    - "atomic strictly typed production code and migrations"
    - ".karya/impl-notes.md"
  connects_to:
    - "samnvaya"
    - "smriti"
    - "sanrachana"
    - "sarvocchata"
    - "pariksha"
    - "kavach"
    - "shuddhi"
---

# Nirmana — Backend, Data & Logic Implementation

Deliver the smallest, strictly typed, production-ready code change that satisfies boundary contracts and turns failing `pariksha` tests green.

## When to Activate & Scope Boundaries

- Activate for API routes, domain logic, CLI flags, webhooks, workers, DB migrations, and root-cause bug fixes.
- Redirect out-of-scope requests: UI/CSS/Tailwind/HIG/a11y (`sarvocchata`), test suite creation (`pariksha`), CVE/secret audits (`kavach`), pure cleanup/renames (`shuddhi`), deploy automation (`pravaha`), architecture ADRs (`sanrachana`).

## Pre-Flight Checks & Inputs

- Read `.agent-cache/CONTEXT.md`, `.karya/architecture.md` (if present), and the failing test contract from `pariksha`.
- Confirm claimed `files_locked` do not overlap active `sarvocchata` UI files.
- Fallback: IF no failing reproduction test exists for a bug fix or new domain branch, request or write the minimal failing check via `pariksha` first before editing production logic.

## Execution Workflow

1. Read `references/implementation-standards.md` before coding handlers, outbound calls, error boundaries, or SQL migrations.
2. Validate unknown assumptions early:
   - IF integrating a new external API, webhook, or runtime primitive, verify payload shape and error codes in an isolated smoke slice first.
   - ELSE implement pure domain logic first and wire thin I/O adapters second.
3. Enforce strict typing and safe I/O: zero `any`/unsafe casts, parameterized SQL only, runtime boundary validation, explicit timeouts, server-side pagination caps, and structured errors (no silent catches).
4. For schema changes, author additive expand-migrate-contract migrations with `NOT NULL`, `UNIQUE`, `CHECK`, `FOREIGN KEY`, and lookup indexes.
5. Keep the diff strictly atomic (defer unrelated cleanup to `shuddhi`).
6. Run strict typecheck, lint, and targeted tests; record exact commands, changed view-model shapes, and migration notes in `.karya/impl-notes.md`.

## Inter-Skill Handoff Contract

- Reads: `.karya/architecture.md`, `pariksha` failing test paths, and targeted source files from `.agent-cache/repomap.json`.
- Writes: production source files, idempotent migrations, and `.karya/impl-notes.md`.
- Hands off to `pariksha` (verification), `kavach` (when auth, SQL, crypto, or deps changed), and `smriti` (when files were added or moved).

## Failure Modes & Recovery

- **Missing API field or ambiguous contract**: Pause coding and emit `status: blocked` to `sanrachana` instead of inventing field names.
- **Unrelated test breaks after edit**: Fix the root cause in the current slice—never loosen assertions, add skips, or silence compiler warnings.
- **SQL injection risk or unbounded list query**: Replace interpolation with bound parameters and enforce a capped `LIMIT` / cursor.
- **Debug leftovers**: Remove temporary print statements and scratch fixtures before marking `ready`.

## Exit Evidence Gate

- [ ] Diff is atomic and confined to `files_locked` with zero UI/style edits.
- [ ] Strict typecheck, lint, and targeted unit/integration tests pass with recorded exit code `0`.
- [ ] Zero silent catches, unsafe casts, hardcoded secrets, or unparameterized SQL.
- [ ] `.karya/impl-notes.md` records commands run, migration safety, and downstream handoffs (`pariksha` / `kavach` / `smriti`).
