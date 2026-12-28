# TDD & Test Pyramid Reference

Deterministic Red-Green-Refactor workflow, test layer balance, and CI flake-elimination rules.

## Red-Green-Refactor Loop

1. **Red**: Write the smallest failing test expressing one concrete requirement or reproducing the exact bug report. Run it and confirm it fails for the **expected reason** (not a typo or broken fixture).
2. **Green**: Coordinate with `nirmana` / `sarvocchata` to implement the minimal code that makes the test pass—zero speculative features.
3. **Refactor**: Hand to `shuddhi` (or clean locally) while keeping every test green after each edit.
4. **Gate**: Run full relevant suite (unit + integration + E2E/a11y) before reporting `status: ready`.

## Balanced Test Pyramid (Solo-Dev Friendly)

- **Unit (Base — fastest, ~60–70%)**: Pure domain rules, calculations, validators, state transitions, edge cases (`vitest`, `pytest`, `cargo test`). Runs in milliseconds.
- **Integration / Contract (Middle — ~20–30%)**: API handlers against real ephemeral DB (SQLite/Testcontainers), schema validation errors, authz rejection paths, migration round-trips.
- **End-to-End / Agent / Mobile (Top — ~10–15%)**: Critical revenue/core user journeys via Playwright + `@axe-core/playwright` and Maestro. Cover happy path, empty state, validation error, and auth boundary.
- **Never skip contract tests** between frontend and backend—validate request/response JSON against the shared `sanrachana` schema.

## Flake Elimination Checklist

- [ ] Zero `setTimeout` / `time.sleep` / `waitForTimeout` calls used as synchronization.
- [ ] Every async test awaits explicit UI state, DB row, or mocked HTTP completion.
- [ ] Time-sensitive logic injects a fake clock / frozen timestamp.
- [ ] Randomness uses seeded PRNGs or fixed deterministic fixtures.
- [ ] Tests create isolated records and clean up or run inside rolled-back transactions—zero order dependency across tests.
- [ ] External third-party APIs are stubbed at the HTTP boundary (MSW, `respx`, `wiremock`) for CI reliability, with separate opt-in smoke checks for live sandboxes.
- [ ] CI uploads Playwright trace/screenshot artifacts on failure so root cause is diagnosable on the first run.

## Pre-Release Smoke Suite (`pravaha` Gate)

After staging or production deploy, run a tight read-only/synthetic Playwright + API check:
- Health endpoint returns `200` with expected build SHA/version.
- Landing page renders with zero console/page errors and LCP/CLS intact.
- Auth boundary rejects unauthenticated access to protected endpoints (`401`/`403`).
- Core read path returns valid schema-matching data.
