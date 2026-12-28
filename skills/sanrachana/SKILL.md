---
name: sanrachana
description: >
  Designs simple, modular, agent-friendly software architectures using
  vertical slices, strict boundary contracts, pure domain cores, and concise
  1-page ADRs. Activate before building major features, refactoring system
  boundaries, designing APIs or database schemas, or resolving module coupling.
license: MIT
compatibility: Compatible with Agent Skills (agentskills.io) coding agents and multi-agent swarms.
metadata:
  version: "1.0.0"
  stage: "04-architect"
  swarm_role: "system-architect"
  triggers:
    - "designing a new feature architecture, module layout, or boundary"
    - "defining API schemas, database tables, or state-store contracts"
    - "writing a concise ADR or untangling circular dependencies"
  consumes:
    - "product requirements and constraints"
    - ".agent-cache/CONTEXT.md"
  produces:
    - "vertical-slice module plan with file ownership map"
    - "typed API/schema contracts and 1-page ADR"
  connects_to:
    - "samnvaya"
    - "smriti"
    - "nirmana"
    - "sarvocchata"
    - "pariksha"
    - "kavach"
    - "vega"
---

# Sanrachana — Simple & Agentic Architecture

Design small, obvious architectures that a solo developer and AI agents can comprehend, modify, and verify in seconds.

## Core Design Principles

1. **Vertical Slices Over Tangled Layers**: Group code by feature (`features/orders/{api,domain,ui,tests}`) instead of sprawling horizontal folders so agents read one directory to change one feature.
2. **Small, Focused Files**: Target **< 300 lines** per module with one clear responsibility and predictable filenames.
3. **Pure Core, Thin Adapters**: Keep domain rules pure and deterministic (no DB, HTTP, clock, or env globals inside core logic); isolate I/O behind narrow typed adapters.
4. **Explicit Boundary Contracts**: Define typed schemas (Zod, Pydantic v2, JSON Schema, OpenAPI, SQL constraints) at every API, queue, storage, and client-server seam BEFORE coding starts.
5. **Zero Circular Imports**: Enforce a strict acyclic dependency graph (core ← adapters ← feature entrypoints); check imports via `smriti` `repomap.json`.
6. **Deterministic State Transitions**: Model workflows as explicit finite states / discriminated unions rather than conflicting boolean flags (`isLoading` + `isError` + `isEmpty`).
7. **Earn Every Abstraction**: Start with the simplest working structure; add queues, microservices, ORMs, or plugin layers only after concrete load/change pain is measured.

## Architecture Workflow

1. Read `.agent-cache/CONTEXT.md` (`smriti`) to respect existing conventions and module boundaries.
2. Sketch the vertical slice, exact files to create/edit, and disjoint ownership for `nirmana` vs. `sarvocchata`.
3. Define boundary schemas, migration shape, error variants, and idempotency keys.
4. Check latency/query hotspots with `vega` and auth/trust boundaries with `kavach`.
5. Record irreversible or high-leverage decisions in a concise 1-page ADR ([references/agentic-architecture.md](references/agentic-architecture.md)).

## Hard Constraints

- **NEVER** let UI components import DB clients, secret configs, or internal backend handlers directly.
- **NEVER** introduce speculative microservices, event buses, or generic base classes for a single use case.
- **NEVER** leave undocumented implicit contracts between frontend and backend—share or generate types from one source of truth.
- **NEVER** modify production feature code directly during an architecture-only pass—emit contracts to `nirmana` / `sarvocchata`.

## Progressive Disclosure

- [references/agentic-architecture.md](references/agentic-architecture.md) — Vertical-slice layout patterns, schema-first contract checklist, 1-page ADR template, anti-overengineering gates, and agent-readability rules.

## Done Checklist

- [ ] Vertical-slice directory plan and disjoint file locks defined.
- [ ] Every API/DB/UI boundary has a strict typed schema and explicit error contract.
- [ ] Zero circular dependencies and files scoped under ~300 lines.
- [ ] High-impact trade-offs captured in a <= 1-page ADR (when applicable).
- [ ] Ready handoff emitted to `nirmana`, `sarvocchata`, and `pariksha` with acceptance criteria.
