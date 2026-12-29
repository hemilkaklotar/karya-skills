---
name: vega
description: >
  Diagnoses and fixes performance bottlenecks with measurable before/after
  budgets across web, APIs, databases, and mobile apps. Use whenever the user
  asks to fix slow pages, improve Core Web Vitals (LCP, INP, CLS), shrink JS
  bundle size, eliminate N+1 or unindexed SQL queries, inspect EXPLAIN QUERY
  PLAN, switch to cursor pagination, fix memory spikes, or reduce mobile
  startup and scroll jank. Do NOT use for general dead-code cleanup, visual CSS
  redesign, functional bug fixes, or security and CVE scanning.
license: MIT
compatibility: Compatible with Agent Skills (agentskills.io) coding agents and multi-agent swarms.
metadata:
  version: "1.1.0"
  stage: "09-performance"
  swarm_role: "performance-engineer"
  triggers:
    - "LCP, INP, CLS, Lighthouse, or JS bundle size regressions"
    - "slow APIs, N+1 queries, unindexed scans, or cursor pagination"
    - "memory spikes, cold-start latency, or mobile scroll jank"
  consumes:
    - "baseline traces, query plans, or bundle stats"
    - "hot paths from sarvocchata, nirmana, or sanrachana"
  produces:
    - "before/after benchmark metrics in .karya/perf-report.md"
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

Enforce numeric latency, payload, query, and frame budgets strictly by reproducible measurement before and after every change.

## When to Activate & Scope Boundaries

- Activate on slow routes/APIs, LCP/INP/CLS regressions, bundle bloat, N+1 queries, missing SQL indexes, memory leaks, or mobile jank.
- Redirect out-of-scope requests: dead-code removal/style cleanup (`shuddhi`), visual redesign (`sarvocchata`), functional bugs (`nirmana`), CVE/secret audits (`kavach`).

## Pre-Flight Checks & Inputs

- Read `.agent-cache/CONTEXT.md` and locate hot files, routes, or SQL queries.
- Check available profiling tools (Lighthouse, bundle analyzer, `sqlite3`/`psql` `EXPLAIN`, browser DevTools, Python `time.perf_counter`):
  - IF a profiler is unavailable, capture deterministic fallback timings/byte+gzip sizes and document the unmeasured surface in `.karya/perf-report.md`.

## Execution Workflow

1. Read `references/performance-budgets.md` before setting thresholds, inspecting query plans, or configuring CI budget gates.
2. Capture a reproducible **before** baseline (LCP/INP/CLS, raw + gzip bundle bytes, p50/p95 endpoint latency, query count, or `EXPLAIN QUERY PLAN`).
3. Rank bottlenecks and fix only the highest-impact structural cause first:
   - IF DB-bound (scan / N+1 / deep `OFFSET`), add composite index, batch lookup (`IN`/join), or switch to cursor pagination.
   - IF frontend-bound (large JS / CLS / blocking script), code-split heavy routes, lazy-load optional chunks, set explicit dimensions/aspect ratios, and remove layout animations.
   - ELSE optimize cold-start imports, main-thread I/O, or R8 shrinking/stable list keys on mobile.
4. Capture reproducible **after** numbers using the exact same command/fixture as the baseline.
5. Hand off to `pariksha` to confirm functional/a11y regressions are zero, and wire CI budget checks for `pravaha` where appropriate.

## Inter-Skill Handoff Contract

- Reads: baseline traces, `.karya/architecture.md`, and hot-path modules from `.agent-cache/repomap.json`.
- Writes: minimal targeted optimization diff and `.karya/perf-report.md` (before/after table + regression gate).
- Hands off to `pariksha` (correctness check) and `pravaha` (CI budget enforcement).

## Failure Modes & Recovery

- **Optimizing without a baseline**: Stop immediately; measure first so regressions and no-ops are never shipped.
- **Caching over a missing index**: Remove premature cache complexity and fix the underlying `EXPLAIN QUERY PLAN` scan instead.
- **Breaking authz or accessibility for speed**: Revert immediately; security (`kavach`) and accessibility (`sarvocchata`) never regress for benchmarks.
- **Unreproducible noisy benchmark**: Pin dataset size, warm-up passes, and environment notes in `.karya/perf-report.md`.

## Exit Evidence Gate

- [ ] Reproducible before AND after measurements recorded in `.karya/perf-report.md`.
- [ ] Hard budgets checked (`LCP <= 2.5s`, `INP <= 200ms`, `CLS <= 0.1`, zero N+1, indexed hot queries).
- [ ] `pariksha` confirmed green with zero behavioral or accessibility regressions.
- [ ] Ready handoff emitted to `pravaha` / `samnvaya`.
