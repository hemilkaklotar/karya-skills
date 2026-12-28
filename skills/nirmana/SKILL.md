---
name: nirmana
description: >
  Writes minimal, strictly typed, production-ready backend, CLI, data-layer, and
  business-logic implementations aligned with sanrachana contracts and pariksha
  TDD loops. Activate when implementing features, API endpoints, database
  migrations, background jobs, or root-cause bug fixes.
license: MIT
compatibility: Compatible with Agent Skills (agentskills.io) coding agents and multi-agent swarms.
metadata:
  version: "1.0.0"
  stage: "05-implement"
  swarm_role: "fullstack-implementer"
  triggers:
    - "implementing backend APIs, domain logic, CLI tools, or jobs"
    - "writing safe database migrations and repository adapters"
    - "fixing bugs with minimal root-cause patches"
  consumes:
    - "boundary contracts and slice plan from sanrachana"
    - "failing test contract from pariksha"
  produces:
    - "atomic, strictly typed production code and migrations"
    - "handoff ready for pariksha, kavach, and smriti refresh"
  connects_to:
    - "samnvaya"
    - "smriti"
    - "sanrachana"
    - "sarvocchata"
    - "pariksha"
    - "kavach"
    - "shuddhi"
---

# Nirmana — Core Implementation

Ship the smallest, cleanest, strictly typed implementation that turns failing `pariksha` contracts green without widening scope.

## Implementation Workflow

1. **Read Contracts First**: Load `sanrachana` boundary schemas and the targeted files identified by `smriti`. Confirm owned `files_locked` do not collide with `sarvocchata`.
2. **Start With a Proof Slice**: For unfamiliar SDKs or risky integrations, validate one thin end-to-end path before fanning out across multiple files.
3. **Make Atomic Diffs**: Change only what the requirement demands—keep bug fixes separate from opportunistic refactors (defer cleanup to `shuddhi`).
4. **Enforce Strict Typing & Errors**:
   - Zero `any`, raw unchecked casts, or suppressed compiler warnings.
   - Validate inputs at boundaries; fail with explicit structured errors and preserve contextual causes.
   - Zero empty `catch` blocks or silent fallback values that mask broken invariants.
5. **Write Safe Data Changes**: Author idempotent, reversible migrations with explicit constraints, foreign keys, and indexes on hot lookup columns.
6. **Verify & Refresh**: Run typecheck, lint, and targeted tests; delegate interactive/E2E verification to `pariksha`, security/dependency review to `kavach`, and refresh `smriti` when adding or moving modules.

## Hard Constraints

- **NEVER** edit UI styling, design tokens, or accessibility semantics owned by `sarvocchata`—emit a handoff with updated view-model types instead.
- **NEVER** bypass authorization checks, parameterize SQL via string interpolation, or hardcode secrets/tokens.
- **NEVER** weaken linter, compiler, or test assertions to force a green build.
- **NEVER** commit debug prints, commented-out dead code, or untracked temporary fixtures.

## Progressive Disclosure

- [references/implementation-standards.md](references/implementation-standards.md) — Contract-first coding loop, typed error-boundary rules, idempotent migration checklist, and safe concurrency/timeout patterns.

## Done Checklist

- [ ] Diff is minimal, atomic, and strictly inside `files_locked`.
- [ ] Strict typecheck, lint, and targeted unit/integration tests pass.
- [ ] Errors return explicit actionable structures; zero silent catches or swallowed failures.
- [ ] Migrations are idempotent, indexed, and forward/rollback safe.
- [ ] Handoff emitted to `pariksha` (verification), `kavach` (if deps/auth/SQL changed), and `smriti` (if files added/moved).
