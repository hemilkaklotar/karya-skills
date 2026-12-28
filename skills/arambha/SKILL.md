---
name: arambha
description: >
  Zero-to-one project bootstrapper that scaffolds clean solo-developer repos
  with latest stable runtimes, strict typechecking, linters, formatters, hooks,
  AGENTS.md, starter CI, initial hashmap, and baseline security scan. Activate
  when starting a new project, app, package, API, or monorepo from scratch.
license: MIT
compatibility: Compatible with Agent Skills (agentskills.io) coding agents and multi-agent swarms.
metadata:
  version: "1.0.0"
  stage: "03-bootstrap"
  swarm_role: "project-bootstrapper"
  triggers:
    - "scaffolding a new project, app, API, CLI, or monorepo"
    - "setting up strict linting, formatting, typecheck, and git hooks"
    - "initializing AGENTS.md, env templates, and baseline CI"
  consumes:
    - "project brief and target stack"
    - "available skills from skills-manifest.json"
  produces:
    - "bootstrapped repository with lockfile and passing checks"
    - "AGENTS.md, .env.example, starter CI workflow"
    - "initial .agent-cache/CONTEXT.md and baseline kavach report"
  connects_to:
    - "samnvaya"
    - "smriti"
    - "anveshana"
    - "sanrachana"
    - "kavach"
    - "pravaha"
---

# Arambha — Zero-to-One Project Bootstrap

Launch new projects with modern, boringly reliable defaults so a solo developer and AI agents ship safely from commit one.

## Bootstrap Sequence

1. **Discover Missing Stack Skills**: Ask `anveshana` to check `skills-manifest.json` against the chosen runtime/framework (e.g., Next.js, Cloudflare Workers, FastAPI, Axum, Kotlin/Compose) and auto-wire any missing skill before scaffolding.
2. **Initialize Latest Stable Toolchain**: Select current LTS/stable runtime and actively maintained packages—lock exact versions in the ecosystem lockfile (`pnpm-lock.yaml`, `uv.lock`, `Cargo.lock`, Gradle version catalog).
3. **Turn On Strict Guardrails Day One**: Enable strict typecheck, linter, formatter, and fast unit-test runner using the matching template rules in [references/bootstrap-checklist.md](references/bootstrap-checklist.md).
4. **Add Agent & Repo Scaffolding**:
   - Copy/adapt `AGENTS.md` pointing agents to `.agent-cache/CONTEXT.md` and `skills-manifest.json`.
   - Create `.gitignore`, `.env.example` (placeholder key names only, zero real secrets), and README quick-start commands.
   - Configure pre-commit/pre-push checks (fast lint + format + secret check) and link skills into `.agents/skills` via `sync_skills.py`.
5. **Add Starter CI (`pravaha`)**: Create a minimal CI workflow running lint → typecheck → tests → vulnerability/secret scan on PRs with actions pinned to immutable commit SHAs.
6. **Baseline Snapshot (`smriti` + `kavach`)**:
   - Run `python3 scripts/build_repomap.py` to generate initial `.agent-cache/CONTEXT.md`.
   - Run `kavach` baseline scan (lockfile audit + secret scan) before writing feature code.

## Hard Constraints

- **NEVER** scaffold using deprecated toolchains, unmaintained templates, or disabled strict compiler flags.
- **NEVER** commit `.env`, API keys, keystores, or generated cache/build folders.
- **NEVER** leave failing starter tests, broken scripts, or empty unimplemented stub files.
- Keep initial dependency count minimal—add libraries only when solving a verified requirement.

## Progressive Disclosure

- [references/bootstrap-checklist.md](references/bootstrap-checklist.md) — Stack-specific checklists for Web/TS, Python/FastAPI, Rust, Mobile/Kotlin, and Full-Stack monorepos plus `.env.example` and hook setup.

## Done Checklist

- [ ] Lockfile generated and clean install succeeds from scratch.
- [ ] Strict lint, format check, typecheck, and starter test all exit `0`.
- [ ] `AGENTS.md`, `.gitignore`, `.env.example`, and SHA-pinned starter CI committed.
- [ ] Initial `smriti` hashmap built and `kavach` baseline scan reports zero High/Critical findings.
- [ ] Ready handoff emitted to `sanrachana` (or `samnvaya`) with exact dev/test/build commands.
