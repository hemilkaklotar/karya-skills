# Performance Budgets & Profiling Reference

Concrete targets, diagnostic commands, database indexing checks, and CI regression gates.

## Numeric Budget Table

| Surface | Metric | Target Budget | Hard Fail Threshold |
| --- | --- | --- | --- |
| Web (Mobile 4G) | **LCP** (Largest Contentful Paint) | `<= 2.0s` | `> 2.5s` |
| Web (Interactive) | **INP** (Interaction to Next Paint) | `<= 150ms` | `> 200ms` |
| Web (Visual Stability) | **CLS** (Cumulative Layout Shift) | `<= 0.05` | `> 0.1` |
| Web (Initial Route) | Gzipped JS bundle | `<= 170 KB` | `> 250 KB` |
| API (Standard Read) | Server latency p95 | `<= 150ms` | `> 300ms` |
| API (Write / Mutation) | Server latency p95 | `<= 250ms` | `> 500ms` |
| Database | Queries per list request | `1–2` constant | Unbounded / N+1 |
| Android / Mobile | Dropped frames on scroll | `< 1%` | `> 5%` janky frames |

## Web & Bundle Optimization Checklist

- Measure bundles with `vite-bundle-visualizer`, `@next/bundle-analyzer`, or `rollup-plugin-visualizer` before removing or splitting deps.
- Route-split secondary pages and dynamically import heavy libraries (charts, PDF viewers, editors, maps).
- Serve images in AVIF/WebP with explicit `width`/`height` or `aspect-ratio`, `loading="lazy"` below the fold, and `fetchpriority="high"` on the hero LCP image only.
- Self-host/subset fonts, set `font-display: swap` with metric-compatible fallbacks to kill font-swap CLS.
- Eliminate render-blocking JS and redundant client state re-renders (derive values inline; keep state local to the smallest subtree).
- Animate compositor properties (`transform`, `opacity`) only—never layout properties.

## Database & Query Optimization (SQLite / D1 / Postgres)

- Inspect hot queries with `EXPLAIN QUERY PLAN <sql>` (SQLite/D1) or `EXPLAIN (ANALYZE, BUFFERS) <sql>` (Postgres).
- Eliminate accidental `SCAN` / sequential scans on large tables with composite indexes matching `(equality_col, range_or_sort_col)` order.
- Replace deep `OFFSET` pagination with **cursor/keyset pagination** (`WHERE (created_at, id) < (?, ?) ORDER BY created_at DESC, id DESC LIMIT ?`).
- Select only needed columns—forbid `SELECT *` on wide rows carrying blobs/JSON payloads.
- Batch related lookups (`WHERE id IN (...)` or single `JOIN`) to eliminate N+1 loops inside request handlers.
- Keep edge Worker / serverless cold starts tight: avoid heavy top-level SDK imports; reuse pooled connections where applicable.

## Mobile Performance Checks

- Enable R8 shrinking, resource shrinking, and baseline profiles for Android/Compose release builds.
- Move JSON parsing, DB reads, and image decoding off the main/UI thread.
- Use stable keys in lazy lists (`LazyColumn`, `FlatList`, `RecyclerView`) to prevent unnecessary recomposition/re-renders.

## CI Regression Gates

- Add Lighthouse CI or Playwright Web Vitals assertions on critical landing/app routes.
- Enforce bundle size caps (`size-limit` or CI byte check) failing PRs on unexpected bloat.
- Track p95 API latency and query counts in integration benchmarks for core endpoints.
