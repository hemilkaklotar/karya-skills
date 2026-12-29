# karya-skills

**Autonomous End-to-End Agent Skills Suite for Solo Engineers** — 12 interconnected, zero-fluff skills turning any `agentskills.io`-compatible coding agent into a disciplined full-lifecycle engineering team: from zero-to-one bootstrap and SHA-256 context indexing to autonomous web skill discovery, Apple HIG UI craft, AI-native browser testing, zero-CVE dependency audits, and one-command CI/CD deploys.

![Standard: agentskills.io](https://img.shields.io/badge/standard-agentskills.io-0f766e)
![Skills: 12 Interconnected](https://img.shields.io/badge/skills-12_interconnected-1d4ed8)
![Scripts: Zero-Dep Python 3](https://img.shields.io/badge/scripts-zero--dep_python_3-334155)
![Discovery: Autonomous Web Audit](https://img.shields.io/badge/discovery-autonomous_web_audit-7c3aed)
![Context: SHA-256 Repomap](https://img.shields.io/badge/context-sha--256_repomap-b45309)
![License: MIT](https://img.shields.io/badge/license-MIT-16a34a)
[![skills.sh](https://img.shields.io/badge/skills.sh-npx_skills_add-0f172a)](#install-with-skillssh)
[![Live Explorer](https://img.shields.io/badge/GitHub_Pages-Live_Explorer-0f766e)](https://hemilkaklotar.github.io/karya-skills/)

> **Interactive Explorer:** Browse all 12 skills, trace live handoff edges, read every `SKILL.md` and reference doc, and copy one-click `skills.sh` install commands at **[hemilkaklotar.github.io/karya-skills](https://hemilkaklotar.github.io/karya-skills/)**.

---

## Install with skills.sh

Install all 12 skills in one command via the open [`skills.sh`](https://skills.sh/) CLI (`npx skills`):

```bash
# Install all 12 skills globally (zero prompts)
npx skills add hemilkaklotar/karya-skills --all -g -y

# Install all 12 skills into the current project (.agents/skills/)
npx skills add hemilkaklotar/karya-skills --all

# Preview all 12 skills without installing
npx skills add hemilkaklotar/karya-skills --list

# Install a single skill
npx skills add hemilkaklotar/karya-skills --skill sarvocchata

# Target specific coding agents
npx skills add hemilkaklotar/karya-skills --all -a claude-code cursor codex gemini-cli opencode antigravity

# Try a skill instantly without installing
npx skills use hemilkaklotar/karya-skills@sarvocchata
```

This repository also publishes an `agentskills.io` v0.2.0 discovery manifest at `https://hemilkaklotar.github.io/karya-skills/.well-known/agent-skills/index.json` with SHA-256 digests.

---

## End-to-End Lifecycle

```mermaid
flowchart LR
    arambha["arambha\n(Bootstrap)"] --> smriti["smriti\n(SHA-256 Map)"]
    smriti --> anveshana["anveshana\n(Auto-Discover)"]
    anveshana --> sanrachana["sanrachana\n(Architect)"]
    sanrachana --> nirmana["nirmana\n(Implement)"]
    sanrachana --> sarvocchata["sarvocchata\n(UI & HIG Craft)"]
    nirmana --> pariksha["pariksha\n(Browser & TDD)"]
    sarvocchata --> pariksha
    pariksha --> kavach["kavach\n(Deps & Security)"]
    kavach --> vega["vega\n(Performance)"]
    kavach --> shuddhi["shuddhi\n(Simplify)"]
    vega --> pravaha["pravaha\n(CI/CD Deploy)"]
    shuddhi --> pravaha
    samnvaya["samnvaya\n(Swarm Orchestrator)"] -. routes & gates .-> smriti
    samnvaya -. routes & gates .-> anveshana
    samnvaya -. routes & gates .-> pariksha
    samnvaya -. routes & gates .-> kavach
    samnvaya -. routes & gates .-> pravaha
```

---

## Complete Skill Suite (12 Skills)

| Stage | Skill | Role | Modern 2026 Tooling & Focus | Entry |
| --- | --- | --- | --- | --- |
| `00-orchestrate` | `samnvaya` | Swarm Orchestrator | Dynamic `skills-manifest.json` routing, parallel file locks, mandatory gates | [SKILL.md](skills/samnvaya/SKILL.md) |
| `01-index` | `smriti` | Context Indexer | Incremental SHA-256 `repomap.json` + `< 120`-line `CONTEXT.md` cold starts | [SKILL.md](skills/smriti/SKILL.md) |
| `02-discover` | `anveshana` | Skill Discovery | Gap detection, web search (`skills.sh`, official repos), 100-pt rubric, auto-wire | [SKILL.md](skills/anveshana/SKILL.md) |
| `03-bootstrap` | `arambha` | Project Bootstrapper | Latest stable LTS setup (`pnpm`, `uv`, `cargo`, Gradle catalogs), hooks, starter CI | [SKILL.md](skills/arambha/SKILL.md) |
| `04-architect` | `sanrachana` | System Architect | Vertical slices, pure domain core, Zod/Pydantic/OpenAPI contracts, 1-page ADRs | [SKILL.md](skills/sanrachana/SKILL.md) |
| `05-implement` | `nirmana` | Full-Stack Implementer | Atomic strict-typed code, safe expand-migrate-contract DB changes, structured errors | [SKILL.md](skills/nirmana/SKILL.md) |
| `06-ui-craft` | `sarvocchata` | UI Craft Specialist | Apple HIG clarity/deference/depth, 3-tier tokens, 8-state matrix, WCAG 2.2 AA | [SKILL.md](skills/sarvocchata/SKILL.md) |
| `07-verify` | `pariksha` | QA & Testing Gate | Vitest, Pytest, `cargo test`, Playwright, `@playwright/mcp`, Agent Browser, Stagehand, Maestro, `@axe-core/playwright` | [SKILL.md](skills/pariksha/SKILL.md) |
| `08-security` | `kavach` | Security & Deps Auditor | Trivy, OSV-Scanner, Gitleaks, Semgrep, Renovate, SHA-pinned Actions, CycloneDX SBOM | [SKILL.md](skills/kavach/SKILL.md) |
| `09-performance` | `vega` | Performance Engineer | LCP/INP/CLS budgets, bundle caps, `EXPLAIN QUERY PLAN`, cursor pagination, R8 | [SKILL.md](skills/vega/SKILL.md) |
| `10-refactor` | `shuddhi` | Refactoring Specialist | Dead-code removal (`knip`, `ruff`, `clippy`), Rule of Three, complexity caps | [SKILL.md](skills/shuddhi/SKILL.md) |
| `11-deploy` | `pravaha` | Release Ops Engineer | Hardened GitHub Actions, previews, OIDC, health checks, SLO alerts, 1-command rollback | [SKILL.md](skills/pravaha/SKILL.md) |

---

## Flagship Capabilities

- **Instant Cold-Start Context (`smriti`)** — `scripts/build_repomap.py` computes SHA-256 hashes for every source file, skips unchanged files on subsequent runs, extracts top-level symbols/imports across 8+ languages, and writes a compact `< 120`-line `.agent-cache/CONTEXT.md` so fresh agent threads grasp the repo in one file read.
- **Zero-Intervention Skill Auto-Discovery (`anveshana` + `samnvaya`)** — Whenever a project stack exposes a gap against `skills-manifest.json`, `anveshana` searches trusted registries, scores 2–3 peer candidates on a weighted 100-point rubric, runs an OWASP Agentic Skills Top 10 audit, normalizes frontmatter, installs the winner, and runs `scripts/sync_skills.py` so `samnvaya` routes to it immediately.
- **Always-Updated, Zero-CVE Stack (`kavach`)** — Combines Trivy, OSV-Scanner (including OpenSSF malicious package checks), Gitleaks (`--redact`), Semgrep, ecosystem-native audits, SHA-pinned GitHub Actions, Renovate update grouping, and CycloneDX SBOM export.
- **Modern Browser & App Agent Testing (`pariksha`)** — Pairs deterministic Vitest/Pytest/`cargo test` TDD with Playwright, `@playwright/mcp` accessibility snapshots, Agent Browser CLI QA, Stagehand hybrid journeys, Maestro mobile flows, and automated `@axe-core/playwright` WCAG 2.2 AA gates.

---

## Make Agents Auto-Trigger Skills Reliably

Skills are lazy-loaded by default. Pair the installed suite with a lightweight always-loaded routing layer so agents invoke the right skill automatically on every natural-language prompt (no `/skill-name` required):

| Client | Drop-In Template | Install Command |
| --- | --- | --- |
| **AGENTS.md / CLAUDE.md / Codex / Gemini / OpenCode** | [routing/AGENTS.snippet.md](routing/AGENTS.snippet.md) | `python3 scripts/sync_skills.py --install-routing <project-dir>` (append `AGENTS.karya-skills.md` into `AGENTS.md` or `CLAUDE.md`) |
| **Cursor** | [routing/karya-skills.mdc](routing/karya-skills.mdc) | `python3 scripts/sync_skills.py --install-routing <project-dir>` (copies to `.cursor/rules/karya-skills.mdc` with `alwaysApply: true`) |
| **Claude Code Hook** | [routing/claude-hook/skill-activation-prompt.py](routing/claude-hook/skill-activation-prompt.py) | `python3 scripts/sync_skills.py --install-claude-hook ~/.claude` (then merge `hooks/settings.snippet.json` into `~/.claude/settings.json`) |

## Quick Start (Offline / Zero-Node Alternative)

All repository automation scripts require **Python 3 standard library only** (use `python` on Windows if `python3` is unavailable):

```bash
# 1. Discover, wire into skills-manifest.json, link skills, and install routing helpers
python3 scripts/sync_skills.py --link-to .agents/skills --install-routing .

# 2. Build incremental SHA-256 repository hashmap and .agent-cache/CONTEXT.md
python3 scripts/build_repomap.py

# 3. Run spec compliance, repo hygiene, security, and trigger evals
python3 scripts/validate_skills.py
python3 scripts/validate_repo.py
python3 scripts/run_trigger_evals.py --mode rules
```

Run live Claude Code verification (requires `claude` CLI on `PATH`):

```bash
python3 scripts/run_trigger_evals.py --mode claude
```

---

## Agent Compatibility

Use `npx skills add hemilkaklotar/karya-skills --all -g -a <agent>` (recommended) or link locally via `sync_skills.py --link-to <path>`:

| Agent | `skills.sh` One-Liner | Local Python Link Path |
| --- | --- | --- |
| **Antigravity / Generic** | `npx skills add hemilkaklotar/karya-skills --all -g -a antigravity` | `python3 scripts/sync_skills.py --link-to ~/.agents/skills` |
| **Claude Code** | `npx skills add hemilkaklotar/karya-skills --all -g -a claude-code` | `python3 scripts/sync_skills.py --link-to ~/.claude/skills` |
| **OpenAI Codex CLI** | `npx skills add hemilkaklotar/karya-skills --all -g -a codex` | `python3 scripts/sync_skills.py --link-to ~/.codex/skills` |
| **Cursor** | `npx skills add hemilkaklotar/karya-skills --all -a cursor` | `python3 scripts/sync_skills.py --link-to .cursor/skills` |
| **Gemini CLI** | `npx skills add hemilkaklotar/karya-skills --all -g -a gemini-cli` | `python3 scripts/sync_skills.py --link-to ~/.gemini/skills` |
| **OpenCode** | `npx skills add hemilkaklotar/karya-skills --all -g -a opencode` | `python3 scripts/sync_skills.py --link-to ~/.config/opencode/skills` |

See [AGENTS.md](AGENTS.md) for the cold-start protocol, [REGISTRY.md](REGISTRY.md) for the full I/O graph, and [STANDARDS.md](STANDARDS.md) for authoring and security rules.

---

## Contributing & Community

- **[CONTRIBUTING.md](CONTRIBUTING.md)** — Local setup, adding skills, Pages UI rules, and PR verification checklist.
- **[CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)** — Contributor Covenant v2.1 community standards.
- **[SECURITY.md](SECURITY.md)** — Private vulnerability reporting and built-in security safeguards.
- **[SUPPORT.md](SUPPORT.md)** — Where to ask questions, file bugs, or propose new skills.
- **[CHANGELOG.md](CHANGELOG.md)** — Release history following Keep a Changelog & SemVer.

---

## License

Released under the [MIT License](LICENSE). All 12 bundled skills also declare `license: MIT` in their `SKILL.md` frontmatter.
