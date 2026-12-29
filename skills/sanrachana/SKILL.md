---
name: sanrachana
description: >
  Designs modular, agent-friendly software architectures using vertical slices,
  typed API and database boundary contracts, pure domain cores, state machines,
  and concise 1-page ADRs. Use whenever the user asks to design system
  architecture, plan folder structure or module boundaries, draft database
  schemas or OpenAPI/Zod/Pydantic contracts, resolve circular dependencies, or
  write an ADR before coding. Do NOT use for implementing API handlers or
  migrations, styling UI/CSS components, scaffolding empty repos, or tuning
  query and bundle performance.
license: MIT
compatibility: Compatible with Agent Skills (agentskills.io) coding agents and multi-agent swarms.
metadata:
  version: "1.1.0"
  stage: "04-architect"
  swarm_role: "system-architect"
  triggers:
    - "designing vertical-slice architecture, folder layout, or module boundaries"
    - "defining typed API schemas, database schemas, or state-machine contracts"
    - "writing a 1-page ADR or untangling circular module dependencies"
  consumes:
    - "product requirements and constraints"
    - ".agent-cache/CONTEXT.md"
  produces:
    - ".karya/architecture.md"
    - "typed contract spec and optional 1-page ADR"
  connects_to:
    - "samnvaya"
    - "smriti"
    - "nirmana"
    - "sarvocchata"
    - "pariksha"
    - "kavach"
    - "vega"
---

# Sanrachana — Modular & Agentic Software Architecture

Produce simple, acyclic, strictly typed architectures that both a solo developer and AI coding agents can read, modify, and verify without guesswork.

## When to Activate & Scope Boundaries

- Activate before major features, schema redesigns, cross-module refactors, or durability trade-offs needing an ADR.
- Redirect out-of-scope requests: writing production handlers/migrations (`nirmana`), styling components/themes (`sarvocchata`), fresh repo bootstrap (`arambha`), slow query/bundle fixes (`vega`), dead-code cleanup (`shuddhi`).

## Pre-Flight Checks & Inputs

- Read `.agent-cache/CONTEXT.md` (run `python3 scripts/build_repomap.py` if stale) and inspect `imports` in `.agent-cache/repomap.json` to map existing coupling.
- Check `docs/adr/` (if present) so new decisions extend rather than contradict prior ADRs.
- Fallback: if requirements leave critical data ownership or auth boundaries ambiguous, list explicit assumptions and open questions inside `.karya/architecture.md` before handing off.

## Execution Workflow

1. Read `references/agentic-architecture.md` before finalizing slice boundaries, schema contracts, or an ADR.
2. Map the feature into a vertical slice (co-locating contract, pure domain core, adapter, UI, and tests) targeting `< 300` lines per module.
3. Separate I/O from domain logic:
   - IF the task introduces new data or endpoints, specify runtime boundary schemas (Zod, Valibot, Pydantic v2, OpenAPI, or SQL constraints), explicit error unions, and idempotency keys for writes.
   - ELSE document the existing public contract and state transitions to preserve.
4. Check dependency direction: enforce an acyclic graph (`core <- adapters <- entrypoints`); eliminate circular imports in the plan.
5. Check cross-cutting risk: flag hot queries/pagination rules for `vega` and authz/trust seams for `kavach`.
6. Write `.karya/architecture.md` (module map, exact file ownership split between `nirmana` and `sarvocchata`, contract definitions, and optional 1-page ADR) and emit handoffs.

## Inter-Skill Handoff Contract

- Reads: `.agent-cache/CONTEXT.md`, `.agent-cache/repomap.json`, existing ADRs, and user requirements.
- Writes: `.karya/architecture.md` (plus `docs/adr/ADR-XXX-*.md` when an enduring decision is made).
- Feeds `nirmana` (backend/data contracts), `sarvocchata` (view-model types + states), and `pariksha` (acceptance/contract tests).

## Failure Modes & Recovery

- **Speculative overengineering (microservices, generic bases)**: Collapse back to a modular monolith and apply Rule of Three before adding abstractions.
- **Drifting frontend/backend DTOs**: Define a single shared or generated contract source instead of duplicated manual interfaces.
- **Leaky UI-to-DB imports**: Enforce thin public feature exports (`index.ts`, `__init__.py`, `mod.rs`) and isolate DB clients in adapters.
- **Architecture edit sneaking into production code**: Revert out-of-scope source edits; deliver contracts via `.karya/architecture.md` and delegate coding to `nirmana`/`sarvocchata`.

## Exit Evidence Gate

- [ ] `.karya/architecture.md` defines vertical-slice layout, disjoint file locks, and acyclic import direction.
- [ ] Every API, DB, and UI seam specifies a strict typed schema, error structure, and (for writes) idempotency strategy.
- [ ] All planned modules target `<= 300` lines with zero duplicated DTOs.
- [ ] Enduring choices captured in a `<= 1`-page ADR with explicit revisit trigger.
