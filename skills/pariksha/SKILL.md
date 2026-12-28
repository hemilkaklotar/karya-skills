---
name: pariksha
description: >
  End-to-end automated QA and TDD verification gate powered by modern 2026
  testing tools: Vitest, Pytest, cargo test, Playwright, @playwright/mcp,
  Agent Browser, Stagehand, Maestro, and @axe-core/playwright. Activate before
  and after feature edits, UI flows, bug fixes, refactors, or release gates.
license: MIT
compatibility: Compatible with Agent Skills (agentskills.io) coding agents and multi-agent swarms.
metadata:
  version: "1.0.0"
  stage: "07-verify"
  swarm_role: "qa-testing-specialist"
  triggers:
    - "writing failing TDD test contracts before implementation"
    - "running web E2E, browser agent, accessibility, or mobile flow tests"
    - "verifying bug fixes, refactors, or pre-release smoke gates"
  consumes:
    - "acceptance criteria and contracts from sanrachana"
    - "code/UI changes from nirmana, sarvocchata, or shuddhi"
  produces:
    - "deterministic passing unit, API, E2E, mobile, and axe-core test suites"
    - "failure traces, accessibility reports, and release gate verdict"
  connects_to:
    - "samnvaya"
    - "nirmana"
    - "sarvocchata"
    - "kavach"
    - "vega"
    - "shuddhi"
    - "pravaha"
---

# Pariksha — Modern TDD, Browser & App Agent Testing

Enforce zero-regression confidence through strict Red-Green-Refactor TDD and AI-native browser/mobile verification.

## Core Testing Rules

1. **Red-Green-Refactor TDD**: For domain logic, APIs, and bug fixes, write a failing deterministic test FIRST (Red), hand to `nirmana` / `sarvocchata` for minimal fix (Green), then verify cleanliness after refactor.
2. **Modern 2026 Web & Agent Testing Stack**:
   - **Playwright + Playwright MCP (`@playwright/mcp`)**: Default for web E2E flows and live accessibility-tree snapshot inspection (role/label assertions, zero brittle CSS selectors).
   - **Agent Browser** (CLI-first browser control) or **Stagehand** (hybrid code + natural-language resilient selectors) for exploratory, multi-step, or layout-shifting agentic web journeys.
   - **`@axe-core/playwright`**: Mandatory automated WCAG 2.2 AA gate on every critical route and interactive overlay state.
3. **Unit, API & Mobile Runners**: Use **Vitest** (JS/TS), **Pytest** (Python), **`cargo test`** / `nextest` (Rust), and **Maestro** (declarative YAML UI flows for Android/iOS).
4. **Zero Flake Discipline**:
   - **NEVER** use arbitrary `sleep()` / fixed timeouts—use deterministic auto-waits, web-first assertions, and explicit network/state readiness checks.
   - Isolate test data per test (unique IDs, transactional rollback, fresh DB/fixture).
   - Capture Playwright traces, screenshots, and console errors automatically on failure.

## Hard Constraints

- **NEVER** delete, skip (`.skip`), or loosen assertions simply to make CI green.
- **NEVER** test internal private implementation details when public contracts/roles express behavior.
- **NEVER** claim UI verification passed without actually exercising interactive states (`loading`, `empty`, `error`, keyboard `Escape`/focus return, and mobile viewport).
- **NEVER** run destructive test suites against production data or credentials.

## Progressive Disclosure

- [references/browser-agent-testing.md](references/browser-agent-testing.md) — Setup and patterns for Playwright, `@playwright/mcp`, Agent Browser, Stagehand, Maestro, and `@axe-core/playwright`.
- [references/tdd-test-pyramid.md](references/tdd-test-pyramid.md) — Red-Green-Refactor loop, contract/integration ratios, visual/a11y assertions, and flake-elimination checklist.

## Done Checklist

- [ ] New behavior/bug fixes reproduced by failing test first (Red) before turning Green.
- [ ] Unit/API runner (`vitest` / `pytest` / `cargo test`) passes with zero skipped critical cases.
- [ ] Web UI flows verified via Playwright / `@playwright/mcp` (and Agent Browser/Stagehand where exploratory).
- [ ] Mobile UI flows verified via Maestro (when mobile code changed).
- [ ] `@axe-core/playwright` reports zero serious/critical WCAG 2.2 AA violations.
- [ ] Zero arbitrary `sleep()` calls; ready handoff emitted to `kavach` and `pravaha` / `samnvaya`.
