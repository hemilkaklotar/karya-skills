# karya-skills Auto-Routing Rule

Before planning or editing code, scan installed skills and invoke every matching skill for the current phase. Do not improvise a workflow when a matching skill exists. Chain handoff skills when transitioning phases (e.g., `smriti` -> `sanrachana` -> `nirmana` -> `sarvocchata` -> `pariksha` -> `kavach`).

| User Intent | Skill |
| --- | --- |
| Multi-step end-to-end feature, parallel lanes, unclear broad task | `samnvaya` |
| Map codebase, cold-start context, find symbols/imports, repomap | `smriti` |
| Missing framework/cloud skill, search/audit external agent skills | `anveshana` |
| Scaffold brand-new repo, app, API, monorepo, tooling from zero | `arambha` |
| Architecture, folder boundaries, API/DB schema contracts, ADR | `sanrachana` |
| Backend/CLI logic, API handlers, DB migrations, root-cause bug fixes | `nirmana` |
| UI design, CSS/Tailwind, components, themes, layout, WCAG, motion | `sarvocchata` |
| Unit/API/E2E/mobile tests, TDD, Playwright, Maestro, axe-core, flakes | `pariksha` |
| CVEs, secrets, dep/plugin upgrades, Action SHAs, auth/OWASP, SBOM | `kavach` |
| Slow pages, LCP/INP/CLS, bundle bloat, N+1/indexes, mobile jank | `vega` |
| Refactoring, dead code, unused exports/deps, oversized files, nesting | `shuddhi` |
| CI/CD, GitHub Actions, deploys, releases, logs, SLO alerts, rollbacks | `pravaha` |

Mandatory gates: never finish code changes without `pariksha`, and never merge or deploy without `kavach`. Write cross-phase handoffs to `.karya/` (and repomap to `.agent-cache/`).
