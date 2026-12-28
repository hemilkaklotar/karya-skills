# Skill Registry

Complete catalog of the 12 interconnected skills powering this end-to-end solo developer suite.

## Catalog

| Stage | Skill | Role | Primary Triggers | Consumes | Produces | Connects To |
| --- | --- | --- | --- | --- | --- | --- |
| `00-orchestrate` | [`samnvaya`](skills/samnvaya/SKILL.md) | `swarm-orchestrator` | Multi-step task kickoff, routing across lanes, conflict resolution | `skills-manifest.json`, `.agent-cache/CONTEXT.md`, user goal | Execution plan, file locks, consolidated handoff | All 11 peer skills |
| `01-index` | [`smriti`](skills/smriti/SKILL.md) | `context-indexer` | New agent thread, post-refactor sync, stale context cache | Source tree, `.agent-cache/repomap.json` | Updated `repomap.json`, compact `CONTEXT.md` | `samnvaya`, `anveshana`, `arambha`, `sanrachana`, `nirmana`, `shuddhi` |
| `02-discover` | [`anveshana`](skills/anveshana/SKILL.md) | `skill-discovery-specialist` | Missing framework/domain skill, new stack detected | `skills-manifest.json`, stack manifests, web registries | Audited & wired skill, refreshed manifest | `samnvaya`, `smriti`, `kavach`, `arambha` |
| `03-bootstrap` | [`arambha`](skills/arambha/SKILL.md) | `project-bootstrapper` | New repo scaffold, toolchain setup, hook/CI initialization | Project brief, chosen stack | Configured repo, lockfile, `AGENTS.md`, starter CI | `samnvaya`, `smriti`, `anveshana`, `sanrachana`, `kavach`, `pravaha` |
| `04-architect` | [`sanrachana`](skills/sanrachana/SKILL.md) | `system-architect` | Module boundaries, API/DB schema design, ADRs | Product requirements, `CONTEXT.md` | Vertical-slice plan, typed contracts, 1-page ADR | `samnvaya`, `smriti`, `nirmana`, `sarvocchata`, `pariksha`, `kavach`, `vega` |
| `05-implement` | [`nirmana`](skills/nirmana/SKILL.md) | `fullstack-implementer` | Feature coding, API handlers, DB migrations, bug fixes | Contracts from `sanrachana`, failing tests from `pariksha` | Atomic, typed production code & migrations | `samnvaya`, `smriti`, `sanrachana`, `sarvocchata`, `pariksha`, `kavach`, `shuddhi` |
| `06-ui-craft` | [`sarvocchata`](skills/sarvocchata/SKILL.md) | `ui-craft-specialist` | UI components, design tokens, responsive layouts, a11y, motion | Design/UI spec, tokens, typed view models | HIG-craft, WCAG 2.2 AA components (8-state matrix) | `samnvaya`, `sanrachana`, `nirmana`, `pariksha`, `kavach`, `vega` |
| `07-verify` | [`pariksha`](skills/pariksha/SKILL.md) | `qa-testing-specialist` | TDD contracts, E2E browser/agent tests, mobile flows, a11y gates | Specs, diffs, running preview/server | Passing unit/API/Playwright/Maestro/axe suites | `samnvaya`, `nirmana`, `sarvocchata`, `kavach`, `vega`, `shuddhi`, `pravaha` |
| `08-security` | [`kavach`](skills/kavach/SKILL.md) | `security-dependency-auditor` | Dependency upgrades, CVE/secret scans, external skill audits | Lockfiles, manifests, Actions, candidate skills | Clean Trivy/OSV/Gitleaks/Semgrep report, SBOM | `samnvaya`, `anveshana`, `arambha`, `nirmana`, `pariksha`, `pravaha` |
| `09-performance` | [`vega`](skills/vega/SKILL.md) | `performance-engineer` | Slow queries, LCP/INP/CLS regressions, bundle bloat | Profiles, query plans, bundle stats | Budget-compliant code & indexed queries | `samnvaya`, `sanrachana`, `nirmana`, `sarvocchata`, `pariksha`, `pravaha` |
| `10-refactor` | [`shuddhi`](skills/shuddhi/SKILL.md) | `refactoring-specialist` | Dead code, deep nesting, duplication, lint debt | Working code + green `pariksha` suite | Smaller, simpler, green codebase + fresh hashmap | `samnvaya`, `smriti`, `sanrachana`, `nirmana`, `pariksha`, `vega` |
| `11-deploy` | [`pravaha`](skills/pravaha/SKILL.md) | `release-ops-engineer` | CI/CD pipelines, preview/prod releases, monitoring, rollbacks | Green `pariksha` + `kavach` gates, artifacts | Automated release, SLO alerts, tested rollback | `samnvaya`, `arambha`, `pariksha`, `kavach`, `vega` |

## End-to-End Solo Developer Lifecycle

- **Cold Start** — `smriti` loads `.agent-cache/CONTEXT.md`; `samnvaya` reads `skills-manifest.json` and plans work.
- **Gap Check** — If any stack/domain skill is missing, `anveshana` searches registries, benchmarks 2–3 peers, gets `kavach` security clearance, installs, and runs `sync_skills.py` to auto-wire it back into `samnvaya`.
- **Bootstrap** — `arambha` initializes new repos with latest stable toolchains, strict checks, hooks, `AGENTS.md`, and starter CI.
- **Design** — `sanrachana` locks vertical slices, typed boundary schemas, and a 1-page ADR before implementation.
- **Build** — `nirmana` (backend/data/logic) and `sarvocchata` (tokens/UI SDK/HIG/a11y) execute in parallel lanes with non-overlapping file locks.
- **Verify** — `pariksha` drives Red-Green-Refactor TDD plus Playwright, Playwright MCP, Agent Browser, Stagehand, Maestro, and axe-core checks.
- **Secure & Update** — `kavach` audits package/plugin freshness, pins Actions by SHA, and enforces Trivy, OSV-Scanner, Gitleaks, and Semgrep gates.
- **Tune & Simplify** — `vega` holds latency, query, and bundle budgets; `shuddhi` trims dead code and complexity under green tests, then refreshes `smriti`.
- **Ship** — `pravaha` automates lint → test → scan → build → staged deploy → smoke check → rollback readiness.
