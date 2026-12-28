---
name: vega
description: >
  Performance engineering and measurable budget enforcement across web, APIs,
  databases, and mobile apps. Activate when diagnosing slow pages, LCP/INP/CLS
  regressions, JS bundle bloat, N+1 or unindexed queries, memory spikes, or
  slow mobile startup/frame times.
license: MIT
compatibility: Compatible with Agent Skills (agentskills.io) coding agents and multi-agent swarms.
metadata:
  version: "1.0.0"
  stage: "09-performance"
  swarm_role: "performance-engineer"
  triggers:
    - "LCP, INP, CLS, or JS bundle budget regressions"
    - "slow API endpoints, N+1 queries, or missing database indexes"
    - "mobile startup, jank, memory, or release-build size optimization"
  consumes:
    - "baseline traces, Lighthouse/profiling output, or EXPLAIN QUERY PLAN"
    - "hot paths from sarvocchata, nirmana, or sanrachana"
  produces:
    - "before/after benchmark measurements"
    - "budget-compliant optimizations verified with pariksha"
  connects_to:
    - "samnvaya"
    - "sanrachana"
    - "nirmana"
    - "sarvocchata"
    - "pariksha"
    - "pravaha"
---

# Vega — Performance, Query & Bundle Budgets

Optimize strictly by measurement—enforce concrete numeric budgets across frontend, API, database, and mobile so apps stay fast by default.

## Measurement-First Workflow

1. **Baseline First**: Capture reproducible before-numbers (Lighthouse/Web Vitals, bundle analyzer size, p50/p95/p99 endpoint latency, `EXPLAIN QUERY PLAN`, or mobile profile). Never optimize blind.
2. **Isolate the Top Bottleneck**: Fix the single highest-impact contributor first (unindexed scan, N+1 roundtrip, giant client bundle, layout thrashing, blocking script).
3. **Apply Minimal Fix**: Prefer structural wins (proper index, cursor pagination, server rendering/code splitting, streaming, asset compression) over brittle micro-caching.
4. **Verify Behavior & Budget**: Confirm **`pariksha`** tests remain green AND capture exact after-numbers proving the target budget is met.
5. **Lock Regression Gate**: Add CI budget checks (bundle size limit, Lighthouse CI, or query-plan assertions) before handing to `pravaha`.

## Hard Budgets

- **Core Web Vitals**: LCP `< 2.5s`, INP `< 200ms`, CLS `< 0.1`.
- **Frontend Payload**: Keep initial route JS lean (target `< 170–200 KB` gzipped for interactive apps); lazy-load heavy charts, editors, and rare routes.
- **Database & API**: Zero N+1 queries; cursor-based pagination for growing tables; verify indexes via `EXPLAIN QUERY PLAN`; target p95 `< 150–250ms` for standard reads.
- **Mobile**: Enable release shrinking/minification (R8/ProGuard), avoid main-thread I/O, and verify cold-start and scroll frame budgets on mid-tier devices.

## Hard Constraints

- **NEVER** trade correctness, authorization checks, or accessibility for micro-benchmarks.
- **NEVER** add unmeasured caching layers (Redis/stale caches) when a missing index or redundant fetch is the real bug.
- **NEVER** land an optimization without before/after numbers recorded in `checks_passed`.

## Progressive Disclosure

- [references/performance-budgets.md](references/performance-budgets.md) — Numeric budget table, web/DB/API/mobile profiling commands, indexing checks, and CI regression gates.

## Done Checklist

- [ ] Reproducible before-and-after metrics recorded in handoff payload.
- [ ] Zero N+1 queries or full-table scans on hot paths (`EXPLAIN QUERY PLAN` checked).
- [ ] Core Web Vitals (`LCP < 2.5s`, `INP < 200ms`, `CLS < 0.1`) and bundle limits satisfied.
- [ ] `pariksha` functional/a11y tests remain green after optimization.
- [ ] Ready handoff emitted to `pravaha` / `samnvaya` with regression gate details.
