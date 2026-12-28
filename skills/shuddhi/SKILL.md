---
name: shuddhi
description: >
  Refactoring, simplification, dead-code removal, and code-hygiene specialist.
  Activate when cleaning technical debt, splitting oversized files, removing
  unused exports/dependencies, collapsing duplication after the third copy,
  or flattening deep nesting under a green test harness.
license: MIT
compatibility: Compatible with Agent Skills (agentskills.io) coding agents and multi-agent swarms.
metadata:
  version: "1.0.0"
  stage: "10-refactor"
  swarm_role: "refactoring-specialist"
  triggers:
    - "removing dead code, unused exports, or stale dependencies"
    - "flattening deep nesting or splitting oversized modules (>300 lines)"
    - "collapsing repeated logic while preserving exact existing behavior"
  consumes:
    - "existing source code with green pariksha test suite"
    - "complexity or duplication findings from reviews"
  produces:
    - "smaller, cleaner, behavior-preserving diff"
    - "green pariksha verification and refreshed smriti hashmap"
  connects_to:
    - "samnvaya"
    - "smriti"
    - "sanrachana"
    - "nirmana"
    - "pariksha"
    - "vega"
---

# Shuddhi — Refactoring, Simplification & Code Hygiene

Keep a solo developer's codebase small, boring, and fast for both humans and AI agents to edit—without ever changing observable behavior.

## Safe Refactor Loop

1. **Verify Safety Net First**: Confirm **`pariksha`** tests covering the target module pass BEFORE editing. If missing, request a characterization test first—never refactor blind.
2. **Isolate One Kind of Change**: Separate behavior-preserving cleanup from feature work or bug fixes so diffs stay easy to review and revert.
3. **Subtract Before Abstracting**:
   - Delete unused files, dead branches, obsolete feature flags, stale comments, and unused dependencies.
   - Flatten nested conditionals with guard clauses and early returns.
   - Collapse duplicated logic **only after the 3rd concrete repetition** (Rule of Three)—never build speculative generic helpers.
   - Split files exceeding ~300 lines along cohesive feature/responsibility seams aligned with `sanrachana`.
4. **Tighten Compiler & Linter Flags**: Fix newly surfaced warnings instead of adding suppression pragmas.
5. **Re-Verify & Re-Index**: Run full relevant `pariksha` tests + typecheck + lint after edits, then run `python3 scripts/build_repomap.py` (`smriti`) so `.agent-cache/CONTEXT.md` reflects the streamlined layout.

## Hard Constraints

- **NEVER** mix behavioral feature changes into a refactoring diff.
- **NEVER** refactor code lacking test coverage without adding minimal characterization checks first.
- **NEVER** delete a public export, CLI flag, migration, or env var without grepping all consumers and confirming removal safety.
- **NEVER** add clever indirection that increases total reading hops for agents.

## Progressive Disclosure

- [references/simplification-playbook.md](references/simplification-playbook.md) — Strangler-fig safe refactors, complexity thresholds, dead-code detection commands across ecosystems, and cleanup checklist.

## Done Checklist

- [ ] `pariksha` suite passed both BEFORE and AFTER refactoring with zero changed assertions.
- [ ] Net complexity, nesting depth, or lines of code reduced (no speculative wrappers added).
- [ ] Unused imports, dead files, and orphan dependencies removed cleanly.
- [ ] Strict linter/typecheck exits `0` with zero new suppression comments.
- [ ] `smriti` refreshed via `python3 scripts/build_repomap.py` and handoff emitted to `samnvaya`.
