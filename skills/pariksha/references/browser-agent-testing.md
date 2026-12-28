# Browser & App Agent Testing Reference

Modern 2026 verification workflows across Playwright, `@playwright/mcp`, Agent Browser, Stagehand, Maestro, and `@axe-core/playwright`.

## Tool Selection Matrix

| Scenario | Primary Tool | Why |
| --- | --- | --- |
| Deterministic web E2E & CI regression | **Playwright** | Fast parallel workers, auto-wait, traces, cross-browser, network mocking |
| Live interactive agent UI inspection | **Playwright MCP (`@playwright/mcp`)** | Operates on semantic accessibility snapshots instead of fragile pixel guesses |
| CLI-first scripted / exploratory QA | **Agent Browser** | Low-overhead deterministic CLI commands, easy subshell capture & dogfooding |
| Resilient hybrid AI journeys | **Stagehand** | Combines Playwright precision with natural-language `act`/`extract`/`observe` fallback |
| Accessibility gate (WCAG 2.2 AA) | **`@axe-core/playwright`** | Automated contrast, ARIA, label, landmark, and heading checks per route |
| Android & iOS mobile UI flows | **Maestro** | Clean declarative YAML flows, built-in retry/wait semantics, minimal boilerplate |

## Playwright + `@axe-core/playwright` Standards

- Locate elements semantically: `getByRole`, `getByLabel`, `getByText` — avoid brittle `nth-child`, hashed CSS classes, or deep XPath selectors.
- Assert web-first conditions (`await expect(locator).toBeVisible()`, `toHaveText`, `toHaveAccessibleName`) rather than manual polling.
- Fail test runs on unexpected `pageerror` or `console.error` events (allowlist only explicitly tested error cases).
- Run `new AxeBuilder({ page }).withTags(["wcag2a", "wcag2aa", "wcag22aa"]).analyze()` on resting, modal-open, empty, and error states; fail on `critical` / `serious` violations.
- Configure `trace: "retain-on-failure"`, `screenshot: "only-on-failure"`, and test both desktop (`1280x800`) and compact mobile (`390x844`) viewports.
- Exercise reduced motion (`reducedMotion: "reduce"`) and keyboard paths (`Tab`, `Shift+Tab`, `Enter`, `Escape`, focus restoration).

## `@playwright/mcp`, Agent Browser & Stagehand Rules

- **`@playwright/mcp`**: Use accessibility-snapshot refs for deterministic multi-step checks while inspecting live local previews (`localhost` / staging only).
- **Agent Browser**: Keep sessions scoped to ephemeral test accounts/URLs; capture screenshot + snapshot diff on any visual defect before patching in `sarvocchata`.
- **Stagehand**: Reserve LLM-assisted actions for exploratory verification or third-party UI variance; graduate stable regression paths into deterministic Playwright specs for CI speed and zero token cost.

## Maestro Mobile Flow Standards

- Keep flows atomic in `.maestro/<flow-name>.yaml` covering launch → critical path → empty/error state → assertion.
- Prefer `id` (resource/testTag) or accessible text labels over raw screen coordinates.
- Verify back-navigation, keyboard dismissal, safe-area clearance, and dynamic font scaling where applicable.
- Keep CI smoke flows under 60–90 seconds per critical user journey; isolate backend test accounts before running.
