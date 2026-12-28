# Routing Protocol

Read when decomposing a goal, choosing parallel vs. sequential execution waves, or reloading `skills-manifest.json` after skill installation.

## Intent-to-Skill Routing Matrix

| Task Signal / Intent | Primary Skill | Companion / Gate Skills | Execution Mode |
| --- | --- | --- | --- |
| Cold thread or stale repo map | `smriti` | — | Sequential first |
| Missing framework, cloud, or domain skill | `anveshana` | `kavach`, `smriti` | Sequential before build |
| New repo, toolchain, lint, or CI bootstrap | `arambha` | `smriti`, `kavach`, `pravaha` | Sequential setup |
| New module boundaries, API/DB schema, ADR | `sanrachana` | `smriti`, `vega`, `kavach` | Sequential design |
| Backend, CLI, migration, business logic code | `nirmana` | `sanrachana`, `pariksha`, `kavach` | Parallel with UI |
| UI components, tokens, responsive layout, a11y | `sarvocchata` | `sanrachana`, `pariksha`, `vega` | Parallel with backend |
| Unit, API, Playwright, agent browser, Maestro tests | `pariksha` | `nirmana`, `sarvocchata` | TDD before + gate after |
| Package updates, CVEs, secrets, action SHAs | `kavach` | `pariksha`, `pravaha` | Mandatory pre-merge gate |
| Slow queries, LCP/INP/CLS, bundle bloat | `vega` | `sanrachana`, `pariksha` | Focused optimization wave |
| Dead code, duplication, complexity reduction | `shuddhi` | `pariksha`, `smriti` | Under green test harness |
| CI/CD, preview/prod deploy, alerts, rollback | `pravaha` | `pariksha`, `kavach`, `vega` | Sequential release wave |

## Parallel vs. Sequential Rules

- **Run Sequentially** when one lane's output defines another lane's contract:
  - `smriti` → `anveshana` (if gap found) → `sanrachana` → implementation waves.
  - Implementation → `pariksha` final gate → `kavach` security gate → `pravaha` release.
- **Run in Parallel** when file ownership sets are strictly disjoint:
  - `nirmana` editing `src/api/**` and `migrations/**` alongside `sarvocchata` editing `src/ui/**` and `styles/**`.
  - `pariksha` authoring failing test contracts in `tests/**` alongside `sanrachana` finalizing ADR notes in `docs/**`.
- **Serialize Shared Files**: Lockfiles (`package.json`, `Cargo.toml`, `pyproject.toml`), root configs, and global semantic token files allow **one writer per wave**.

## Dynamic Manifest Reload Loop

Whenever `anveshana` installs a new skill into the project:

1. Confirm `python3 scripts/sync_skills.py` completed with zero errors and `0 missing links` (pass `--extra-dir` when installing into a project-local folder).
2. Confirm `python3 scripts/validate_repo.py` exited `0` (for core repo additions) and `kavach` approved the candidate skill.
3. Re-read `skills-manifest.json` from disk—match the new task against the updated `triggers`, `consumes`, and `produces` fields.
4. Dispatch the newly wired skill immediately using the standard handoff payload without asking for manual wiring edits.

## Escalation Rules

- **Missing Contract**: Route back to `sanrachana` instead of letting `nirmana` and `sarvocchata` guess field shapes.
- **Flaky or Red Test**: Block `pravaha` release; route back to `pariksha` + owning implementer.
- **High/Critical CVE or Leaked Secret**: Block merge/deploy immediately; route to `kavach` for upgrade/rotation.
- **Budget Breach**: Route LCP/INP/CLS/query regressions to `vega` before adding caching hacks.
