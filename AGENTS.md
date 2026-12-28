# AGENTS.md — Cold-Start Entry Guide

Follow these four steps in exact order on every new session in a repository powered by this suite.

## 1. Load Fast Context (`smriti`)

- Read `.agent-cache/CONTEXT.md` FIRST instead of scanning the full repository tree.
- If `.agent-cache/CONTEXT.md` is missing or `git status` shows modified/added/deleted source files, refresh it incrementally:
  ```bash
  python3 scripts/build_repomap.py
  ```
- Open full source files only when `.agent-cache/repomap.json` identifies relevant symbols or roles.

## 2. Route Through `samnvaya`

- Read `skills-manifest.json` to inspect every available skill (`stage`, `swarm_role`, `triggers`, `consumes`, `produces`, `connects_to`).
- Select the smallest set of skills that covers the task; run independent lanes in parallel with explicit non-overlapping file ownership.
- Load each chosen skill's `SKILL.md` first, then open only the `references/*.md` files required for the active step.

## 3. Fill Missing Skills Automatically (`anveshana`)

- If the task depends on a framework, runtime, cloud platform, or domain not covered in `skills-manifest.json`, trigger `anveshana`.
- `anveshana` searches trusted registries, compares 2–3 peer candidates, runs a security audit, normalizes frontmatter to `STANDARDS.md`, installs the skill, and auto-wires it:
  ```bash
  python3 scripts/sync_skills.py
  python3 scripts/validate_repo.py
  ```
- Reload `skills-manifest.json` immediately and continue routing via `samnvaya`.

## 4. Mandatory Completion Gates

- **NEVER** declare a task complete without passing **`pariksha`** (tests, typecheck, and browser/a11y checks where UI changed).
- **NEVER** merge or deploy without passing **`kavach`** (dependency freshness, vulnerability scan, secret scan, and static security review).
- After structural edits or new modules, regenerate `.agent-cache/CONTEXT.md` via `python3 scripts/build_repomap.py`.
- Emit the compact handoff payload defined in `skills/samnvaya/references/handoff-schema.md`.
