---
name: arambha
description: >
  Bootstraps and scaffolds brand-new software projects, repos, APIs, CLIs,
  packages, and monorepos from zero with current stable toolchains, strict
  typechecking, linters, formatters, git hooks, .env.example, AGENTS.md, and
  starter CI. Use whenever the user asks to start a new project from scratch,
  init a repo, scaffold a FastAPI/Next.js/Rust/Kotlin app, set up a monorepo,
  or configure strict linting and formatting on a fresh repo. Do NOT use for
  adding features to an existing codebase, designing multi-module architecture
  ADRs, setting up production deploy rollbacks, or refactoring mature code.
license: MIT
compatibility: Compatible with Agent Skills (agentskills.io) coding agents and multi-agent swarms.
metadata:
  version: "1.1.0"
  stage: "03-bootstrap"
  swarm_role: "project-bootstrapper"
  triggers:
    - "scaffolding a brand-new repo, app, API, CLI, package, or monorepo"
    - "initializing strict typecheck, lint, format, git hooks, and .env.example"
    - "creating AGENTS.md, lockfile, and starter CI for a fresh project"
  consumes:
    - "project brief and target stack"
    - "skills-manifest.json"
  produces:
    - "bootstrapped repo with lockfile, AGENTS.md, .env.example, and starter CI"
    - ".agent-cache/CONTEXT.md and .karya/bootstrap.md"
  connects_to:
    - "samnvaya"
    - "smriti"
    - "anveshana"
    - "sanrachana"
    - "kavach"
    - "pravaha"
---

# Arambha — Zero-to-One Project Bootstrapper

Scaffold clean, reproducible solo-developer repositories with strict guardrails enabled from commit one.

## When to Activate & Scope Boundaries

- Activate on greenfield repos, empty folders, new workspace packages, or initial toolchain/hook/CI setup.
- Redirect out-of-scope requests: new features in existing repos (`nirmana`), UI styling (`sarvocchata`), system design ADRs (`sanrachana`), production deploy/alert/rollback ops (`pravaha`), cleaning legacy debt (`shuddhi`).

## Pre-Flight Checks & Inputs

- Check directory contents first; IF non-empty with existing code, stop and hand off to `smriti` + `sanrachana` instead of overwriting files.
- Verify target runtime and package manager are installed (`node`/`pnpm`, `uv`/`python3`, `cargo`, or `gradle`).
- Fallback: IF the runtime is missing or network is unavailable, generate exact reproducible config files cleanly and report the missing install step in `.karya/bootstrap.md`.

## Execution Workflow

1. Check `skills-manifest.json` for stack coverage; IF the target framework lacks a skill, invoke `anveshana` first.
2. Read `references/bootstrap-checklist.md` before writing toolchain configs for Web/TS, Python/FastAPI, Rust, Mobile/Kotlin, or monorepos.
3. Initialize Git on `main`, pin runtime version (`.nvmrc`, `.python-version`, `rust-toolchain.toml`, or `gradle/libs.versions.toml`), and generate a committed lockfile with minimal initial dependencies.
4. Enable strict checks day one: strict typechecking, linter, formatter, fast unit-test runner, and lightweight git hooks (format + lint + secret scan).
5. Add `.gitignore` (including `.env*`, `.agent-cache/`, `.karya/`), `.env.example` (key names only, zero real secrets), `AGENTS.md`, and SHA-pinned starter CI (`.github/workflows/ci.yml`).
6. Run `python3 scripts/sync_skills.py --link-to .agents/skills` (plus `--install-routing .` when appropriate) and `python3 scripts/build_repomap.py`.
7. Request a baseline `kavach` check on lockfiles and secrets, then write `.karya/bootstrap.md` listing exact `dev`, `test`, `lint`, `typecheck`, and `build` commands.

## Inter-Skill Handoff Contract

- Reads: user brief, `skills-manifest.json`, and `references/bootstrap-checklist.md`.
- Writes: project scaffold, lockfile, `AGENTS.md`, `.env.example`, starter CI, `.agent-cache/CONTEXT.md`, and `.karya/bootstrap.md`.
- Hands off to `sanrachana` (architecture) or `samnvaya` with verified setup commands.

## Failure Modes & Recovery

- **Existing repo accidentally targeted**: Abort scaffolding before writing; preserve user files and switch to `smriti`.
- **Floating or deprecated template versions**: Pin current stable LTS runtime and regenerate lockfile cleanly; flag questionable packages for `kavach`.
- **Starter test or CI syntax fails**: Fix locally until `lint`, `typecheck`, and starter test all exit `0` before committing.
- **Unpinned GitHub Actions in starter CI**: Replace floating tags with full 40-char commit SHAs before handing to `pravaha`.

## Exit Evidence Gate

- [ ] Clean install from lockfile succeeds with minimal starter dependencies.
- [ ] Strict `lint`, format check, `typecheck`, and starter test all exit `0`.
- [ ] `.gitignore`, `.env.example`, `AGENTS.md`, and SHA-pinned starter CI exist with zero real secrets.
- [ ] `.agent-cache/CONTEXT.md` generated and `.karya/bootstrap.md` documents verified commands.
