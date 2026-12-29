---
name: shuddhi
description: >
  Simplifies and cleans existing codebases by removing dead code, unused
  exports, orphan dependencies, deep nesting, oversized files, and repeated
  logic while preserving exact behavior under green tests. Use whenever the
  user asks to refactor messy code, clean technical debt, delete unused files
  or imports, run knip/vulture/cargo machete, flatten nested conditionals, or
  split a huge module without changing behavior. Do NOT use for adding new
  features, fixing bugs, writing new test suites from scratch, or optimizing
  runtime latency and SQL queries.
license: MIT
compatibility: Compatible with Agent Skills (agentskills.io) coding agents and multi-agent swarms.
metadata:
  version: "1.1.0"
  stage: "10-refactor"
  swarm_role: "refactoring-specialist"
  triggers:
    - "removing dead code, unused exports, stale imports, or orphan deps"
    - "flattening deep nesting or splitting oversized modules (over 300 lines)"
    - "collapsing duplicated logic while preserving exact existing behavior"
  consumes:
    - "working source code covered by green pariksha tests"
    - ".agent-cache/repomap.json"
  produces:
    - "smaller behavior-preserving diff and .karya/refactor-notes.md"
    - "refreshed .agent-cache/CONTEXT.md"
  connects_to:
    - "samnvaya"
    - "smriti"
    - "sanrachana"
    - "nirmana"
    - "pariksha"
    - "vega"
---

# Shuddhi — Refactoring, Simplification & Code Hygiene

Reduce complexity, dead code, and reading hops without altering observable behavior or breaking green tests.

## When to Activate & Scope Boundaries

- Activate on dead code, unused deps/exports, high nesting, oversized files (`> 300` lines), duplicated blocks (3+ copies), and lint debt cleanup.
- Redirect out-of-scope requests: new features or bug fixes (`nirmana`), writing fresh test suites (`pariksha`), runtime perf/SQL tuning (`vega`), API/DB contract redesign (`sanrachana`), CSS/visual polish (`sarvocchata`).

## Pre-Flight Checks & Inputs

- Read `.agent-cache/CONTEXT.md` and inspect target symbols/imports in `.agent-cache/repomap.json`.
- Confirm green `pariksha` tests cover the target module BEFORE editing:
  - IF tests do not exist, stop and request minimal characterization tests from `pariksha` first—never refactor blind.
- Check dead-code scanners (`knip`, `ruff`, `vulture`, `cargo machete`, `staticcheck`); fallback to AST/grep cross-reference checks if absent.

## Execution Workflow

1. Read `references/simplification-playbook.md` before splitting large modules, setting complexity limits, or pruning exports.
2. Run the target test suite BEFORE edits and record the green baseline.
3. Apply one cohesive cleanup pass at a time:
   - IF removing unused exports, files, flags, or deps, grep all callers first (including configs, CLI entrypoints, and docs).
   - IF splitting a module `> 350` lines, follow strangler-fig steps—move one pure slice at a time and re-run tests after each move.
   - ELSE flatten nesting via guard clauses, remove dead comments/branches, and extract shared helpers only on the 3rd identical copy (Rule of Three).
4. Re-run `pariksha` tests, strict lint, and typecheck without changing assertions or adding suppressions.
5. Run `python3 scripts/build_repomap.py` (`smriti`) and write `.karya/refactor-notes.md` summarizing net LOC/complexity delta.

## Inter-Skill Handoff Contract

- Reads: green `pariksha` baseline, `.agent-cache/repomap.json`, and review findings.
- Writes: streamlined source files, `.karya/refactor-notes.md`, and refreshed `.agent-cache/CONTEXT.md`.
- Hands off to `pariksha` (regression check) and `samnvaya` (final rollup).

## Failure Modes & Recovery

- **Mixing feature or bug edits into cleanup**: Split out behavioral changes and route them to `nirmana`.
- **Deleting a dynamically referenced symbol**: Restore immediately and verify reflection, CLI, config, and doc references before deleting.
- **Over-abstraction increasing indirection**: Undo premature helper wrappers when fewer than 3 real callers exist.
- **Test fails mid-refactor**: Revert the last small move, inspect the invariant violated, and retry in a smaller step.

## Exit Evidence Gate

- [ ] `pariksha` suite passed BEFORE and AFTER refactoring with zero weakened assertions.
- [ ] Net LOC, nesting depth, or duplication reduced with zero speculative abstractions added.
- [ ] Strict linter/typecheck exits `0` with zero new suppression pragmas.
- [ ] `.agent-cache/CONTEXT.md` refreshed via `smriti` and `.karya/refactor-notes.md` recorded.
