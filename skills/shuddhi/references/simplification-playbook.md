# Simplification Playbook

Safe cleanup tactics, objective complexity limits, and dead-code discovery commands for solo repositories.

## Objective Health Thresholds

| Signal | Healthy Target | Action Trigger |
| --- | --- | --- |
| Module file length | `<= 300` lines | Split by cohesive responsibility above ~350–400 lines |
| Function length | `<= 50` lines | Extract well-named pure step helpers |
| Nesting depth | `<= 3` levels | Convert to guard clauses & early returns |
| Parameter count | `<= 4` positional args | Pass a single typed options struct/object |
| Duplication | Up to 2 occurrences | Extract shared helper on the 3rd identical pattern |
| Cyclomatic complexity | `<= 10` per function | Replace flag matrices with lookup maps / state unions |

## Dead-Code & Unused Dependency Scanners

| Ecosystem | Command | Purpose |
| --- | --- | --- |
| JS / TS | `npx knip` | Unused files, exports, types, and dependencies |
| Python | `ruff check --select F401,F841,ERA001` / `vulture` | Unused imports, variables, commented-out code |
| Rust | `cargo clippy --all-targets -- -D warnings` / `cargo machete` | Dead code, unused deps in `Cargo.toml` |
| Go | `go vet ./...` / `staticcheck ./...` | Unreachable code, unused symbols |
| Git Hygiene | `python3 scripts/build_repomap.py` | Spot unimported orphan modules via `repomap.json` |

## Safe Strangler Refactor Steps (Large Modules)

1. Pin current observable inputs/outputs with `pariksha` characterization tests.
2. Create the new cohesive module alongside the legacy file (zero behavior change).
3. Move one pure slice at a time; run tests after every single move.
4. Repoint callers incrementally to the clean public contract.
5. Delete the legacy shell and obsolete helpers once zero references remain.
6. Refresh `.agent-cache/CONTEXT.md` via `smriti`.

## Cleanup Rules (Keep Diffs Boring)

- Delete commented-out code blocks—git history already preserves old implementations.
- Remove stale TODO notes lacking owners/tickets by either implementing or deleting the speculative branch.
- Rename misleading variables/functions only when scoped tightly to the module being simplified.
- Check `vega` before replacing simple loops with extra allocations in hot paths.
- Never rename DB columns, API JSON keys, or serialized IDs during an internal refactor—route contract changes through `sanrachana`.
