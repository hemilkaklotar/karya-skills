---
name: pariksha
description: >
  Writes and runs automated unit, integration, contract, E2E, browser-agent,
  mobile, and accessibility tests using Vitest, Pytest, cargo test, Playwright,
  @playwright/mcp, Agent Browser, Stagehand, Maestro, and @axe-core/playwright.
  Use whenever the user asks to write tests, run TDD, verify UI flows in a
  browser, run axe-core accessibility checks, test mobile screens, reproduce a
  bug with a failing test, or fix flaky tests. Do NOT use for implementing
  feature business logic, redesigning visual CSS layouts, scanning packages for
  CVEs or secrets, or optimizing database indexes.
license: MIT
compatibility: Compatible with Agent Skills (agentskills.io) coding agents and multi-agent swarms.
metadata:
  version: "1.1.0"
  stage: "07-verify"
  swarm_role: "qa-testing-specialist"
  triggers:
    - "writing failing TDD test contracts or fixing flaky tests"
    - "running Vitest, Pytest, cargo test, Playwright, Maestro, or axe-core"
    - "verifying interactive web or mobile UI flows before merge or deploy"
  consumes:
    - ".karya/architecture.md, .karya/impl-notes.md, or .karya/ui-spec.md"
    - "running local preview or staging URL"
  produces:
    - "passing automated test suites and failure traces"
    - ".karya/qa-report.md"
  connects_to:
    - "samnvaya"
    - "nirmana"
    - "sarvocchata"
    - "kavach"
    - "vega"
    - "shuddhi"
    - "pravaha"
---

# Pariksha — Automated QA, TDD & Browser/Agent Testing

Guarantee zero regressions via Red-Green-Refactor TDD, deterministic unit/API runners, and AI-native browser/mobile verification.

## When to Activate & Scope Boundaries

- Activate before feature/bug edits (failing Red test), after `nirmana`/`sarvocchata`/`shuddhi` waves, and during pre-release smoke gates.
- Redirect out-of-scope requests: feature implementation (`nirmana`), visual redesign (`sarvocchata`), CVE/secret scans (`kavach`), perf/query tuning (`vega`), deployment scripts (`pravaha`).

## Pre-Flight Checks & Inputs

- Read `.karya/architecture.md`, `.karya/impl-notes.md`, or `.karya/ui-spec.md` to list acceptance criteria, keyboard maps, and target viewports.
- Detect installed runners (`vitest`, `pytest`, `cargo test`, `playwright`, `@playwright/mcp`, `agent-browser`, `stagehand`, `maestro`, `@axe-core/playwright`):
  - IF `@playwright/mcp` or Playwright is unavailable, fall back to Agent Browser CLI, built-in browser inspection, or deterministic HTTP/DOM assertions and record the exact gap in `.karya/qa-report.md`.
  - Confirm tests target local/ephemeral fixtures—never production data.

## Execution Workflow

1. Read `references/tdd-test-pyramid.md` before designing unit, integration, contract, or flake-elimination suites.
2. Read `references/browser-agent-testing.md` before running Playwright, `@playwright/mcp`, Agent Browser, Stagehand, Maestro, or `@axe-core/playwright`.
3. Choose the execution path:
   - IF starting a new feature or bug fix, write the smallest failing test reproducing the exact requirement (**Red**) and verify it fails for the expected reason before handing to `nirmana`/`sarvocchata`.
   - ELSE execute existing + new suites covering happy path, empty state, validation error, auth boundary, keyboard nav (`Escape`/focus return), desktop + mobile viewports, and `prefers-reduced-motion`.
4. Eliminate flakes: replace every `sleep()` / `waitForTimeout()` with web-first assertions or explicit readiness waits; isolate DB fixtures per test; retain trace/screenshot on failure.
5. Write `.karya/qa-report.md` with exact commands, pass/fail counts, axe-core summary, and remaining untested gaps.

## Inter-Skill Handoff Contract

- Reads: `.karya/architecture.md`, `.karya/impl-notes.md`, `.karya/ui-spec.md`, and running preview URLs.
- Writes: test files under test directories and `.karya/qa-report.md`.
- Hands off failing Red tests to `nirmana`/`sarvocchata`, or green verification verdicts to `kavach`, `pravaha`, and `samnvaya`.

## Failure Modes & Recovery

- **Skipped or weakened assertions to turn CI green**: Forbidden—restore strict assertions and fix root cause or route blocker back to owning skill.
- **Brittle CSS/XPath selector failures**: Switch to semantic `getByRole`, `getByLabel`, `getByText`, or Maestro `id` / accessible text.
- **Flaky timing failures**: Inject fake clocks, stub external HTTP boundaries, and replace fixed sleeps with deterministic auto-waits.
- **Missing browser runtime**: Record unavailable tool clearly in `.karya/qa-report.md`; never claim browser checks passed without running them.

## Exit Evidence Gate

- [ ] Exact test commands executed with exit code `0` and zero skipped critical cases.
- [ ] New features/bug fixes verified Red-then-Green with zero arbitrary `sleep()` waits.
- [ ] Web UI verified via Playwright / `@playwright/mcp` (and `@axe-core/playwright` with 0 critical/serious violations) when UI changed.
- [ ] `.karya/qa-report.md` written and handoff emitted to `kavach` / `pravaha`.
