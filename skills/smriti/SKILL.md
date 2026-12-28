---
name: smriti
description: >
  Maintains a SHA-256 content-addressed repository hashmap and ultra-compact
  CONTEXT.md cold-start briefing so coding agents never waste tokens re-reading
  unchanged files. Activate at the start of every new thread, after major
  refactors, or whenever git status shows added, renamed, or heavily edited files.
license: MIT
compatibility: Compatible with Agent Skills (agentskills.io) coding agents and multi-agent swarms.
metadata:
  version: "1.0.0"
  stage: "01-index"
  swarm_role: "context-indexer"
  triggers:
    - "starting a fresh agent session or cold-start context lookup"
    - "after creating, deleting, moving, or refactoring modules"
    - "checking repository structure, entry points, or file symbols quickly"
  consumes:
    - "repository source tree"
    - ".agent-cache/repomap.json (previous cache, optional)"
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

# Smriti — Repository Hashmap & Cold-Start Context

Eliminate redundant full-repo exploration by keeping an incremental SHA-256 index of every source file and a concise `< 120`-line briefing.

## Workflow

1. **Read First (Cold Start)**: Open `.agent-cache/CONTEXT.md` BEFORE listing directories or grepping broadly across the codebase.
2. **Check Freshness**: If `.agent-cache/CONTEXT.md` is missing or `git status --short` reveals unindexed edits, run:
   ```bash
   python3 scripts/build_repomap.py
   ```
   *(Pass `--root <repo>` and `--out <cache-dir>` when indexing another project; use `python` on Windows if `python3` is unmapped.)*
3. **Verify Incremental Stats**: Expect `unchanged` to cover untouched files, `updated` to cover only new/modified SHA-256 hashes, and `removed` to prune deleted paths.
4. **Targeted Reads Only**: Query `.agent-cache/repomap.json` for `role`, `symbols`, and `imports` to shortlist the exact 2–5 files to open in full.
5. **Post-Wave Refresh**: After `arambha`, `nirmana`, or `shuddhi` changes module boundaries or adds files, re-run `build_repomap.py` so the next thread starts warm.

## Hard Constraints

- **NEVER** commit `.agent-cache/` to git (ensure `.agent-cache/` stays listed in `.gitignore`).
- **NEVER** index binary blobs, lockfiles, `node_modules/`, `dist/`, `build/`, `target/`, `.venv/`, or `.env*` files.
- **NEVER** read an entire repository linearly when `CONTEXT.md` + `repomap.json` can narrow scope first.
- Keep `CONTEXT.md` strictly under 120 lines so cold-start ingestion stays fast and cheap.

## Progressive Disclosure

- [references/repomap-spec.md](references/repomap-spec.md) — JSON schema, SHA-256 incremental diff rules, supported languages, token-budget discipline, and cache invalidation triggers.

## Done Checklist

- [ ] `.agent-cache/CONTEXT.md` exists and is `< 120` lines.
- [ ] `.agent-cache/repomap.json` is valid JSON with current `stats` (`total_files`, `unchanged`, `updated`, `removed`).
- [ ] Re-running `build_repomap.py` immediately reports `updated=0 removed=0`.
- [ ] `.agent-cache/` remains untracked in `git status`.
