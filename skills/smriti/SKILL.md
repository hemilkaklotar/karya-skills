---
name: smriti
description: >
  Indexes repositories with a SHA-256 content-addressed repomap and compact
  CONTEXT.md briefing so agents locate files, symbols, and imports without
  re-reading unchanged code. Use whenever starting a fresh session on an
  existing repo, asking where a feature or symbol is defined, mapping codebase
  structure, rebuilding repomap.json, or refreshing context after major edits
  or refactors. Do NOT use for writing feature code, designing system
  architecture, refactoring modules, or searching the web for external skills.
license: MIT
compatibility: Compatible with Agent Skills (agentskills.io) coding agents and multi-agent swarms.
metadata:
  version: "1.1.0"
  stage: "01-index"
  swarm_role: "context-indexer"
  triggers:
    - "fresh session cold-start orientation on an existing repository"
    - "building or refreshing SHA-256 repomap.json and CONTEXT.md"
    - "locating where functions, classes, components, or imports live"
  consumes:
    - "repository source tree"
    - ".agent-cache/repomap.json (optional prior cache)"
  produces:
    - ".agent-cache/repomap.json"
    - ".agent-cache/CONTEXT.md"
  connects_to:
    - "samnvaya"
    - "anveshana"
    - "arambha"
    - "sanrachana"
    - "nirmana"
    - "shuddhi"
---

# Smriti — Repository Hashmap & Fast Context Indexer

Eliminate full-repository re-reading by maintaining an incremental SHA-256 index and a compact `< 120`-line `CONTEXT.md` briefing.

## When to Activate & Scope Boundaries

- Activate at thread start on unfamiliar/modified repos, after multi-file refactors, or when locating symbols and entry points.
- Redirect out-of-scope requests: new repo scaffolding (`arambha`), architecture plans (`sanrachana`), code edits (`nirmana`), external skill discovery (`anveshana`), dead-code cleanup (`shuddhi`).

## Pre-Flight Checks & Inputs

- Verify Python 3 is installed (`python3 --version`, or `python --version` on Windows) and confirm `scripts/build_repomap.py` exists.
- Inspect `.gitignore` to ensure `.agent-cache/` and `.karya/` are ignored before generating caches.
- Fallback: if `scripts/build_repomap.py` is absent in a target repo, run it by absolute path from the installed `karya-skills` directory using `--root <target-repo> --out <target-repo>/.agent-cache`.

## Execution Workflow

1. Check whether `.agent-cache/CONTEXT.md` exists and compare against `git status --short`:
   - IF `.agent-cache/CONTEXT.md` exists and `git status --short` is clean, read `.agent-cache/CONTEXT.md` directly and skip full indexing.
   - ELSE run `python3 scripts/build_repomap.py` (add `--root <path>` / `--out <dir>` when targeting another repo).
2. Read `references/repomap-spec.md` before changing cache schema, extractor regexes, or skip rules.
3. Verify the printed `[REPOMAP]` stats: `unchanged` matches untouched files, `updated` matches modified/new files, and `removed` prunes deleted paths.
4. Query `.agent-cache/repomap.json` by `role`, `symbols`, or `imports` to shortlist only the 2–5 files needed for the task.
5. Re-run `python3 scripts/build_repomap.py` after `arambha`, `nirmana`, or `shuddhi` waves add, move, or delete modules.

## Inter-Skill Handoff Contract

- Reads: repository working tree and optional prior `.agent-cache/repomap.json`.
- Writes: `.agent-cache/repomap.json` (machine-readable hashmap) and `.agent-cache/CONTEXT.md` (`< 120` lines human/agent briefing).
- Downstream consumers (`samnvaya`, `sanrachana`, `nirmana`, `shuddhi`) read `.agent-cache/CONTEXT.md` first before opening source files.

## Failure Modes & Recovery

- **Corrupted or incompatible `repomap.json`**: Delete `.agent-cache/` and re-run `python3 scripts/build_repomap.py` for a clean rebuild.
- **Unexpected binary or huge generated files indexed**: Add the directory or extension to `SKIP_DIRS` / `SKIP_FILES` / `BINARY_EXTENSIONS` after reading `references/repomap-spec.md`.
- **Cache accidentally staged in git**: Run `git rm -r --cached .agent-cache` and confirm `.agent-cache/` is present in `.gitignore`.
- **Syntax error in a source file**: Python AST falls back to regex symbol extraction automatically; note the broken file for `nirmana` to fix.

## Exit Evidence Gate

- [ ] `.agent-cache/CONTEXT.md` exists, is readable UTF-8, and is strictly `< 120` lines.
- [ ] `.agent-cache/repomap.json` parses as valid JSON with `stats` (`total_files`, `unchanged`, `updated`, `removed`).
- [ ] Immediate second run reports `updated=0 removed=0` (proving deterministic caching).
- [ ] `.agent-cache/` is untracked in `git status --short`.
