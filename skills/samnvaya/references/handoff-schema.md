# Swarm Handoff Schema

Every specialist MUST emit this compact YAML block when completing a lane, raising a blocker, or handing work to a peer skill.

## Standard Payload

```yaml
from_skill: nirmana
to_skill: pariksha
status: ready # ready | blocked | needs_review
files_locked:
  - src/api/orders.ts
  - migrations/0003_orders.sql
files_touched:
  - src/api/orders.ts
  - migrations/0003_orders.sql
checks_passed:
  - "tsc --noEmit (0 errors)"
  - "vitest run tests/api/orders.test.ts (8/8 passed)"
open_risks:
  - "none"
next_action: "Run Playwright checkout journey and @axe-core/playwright WCAG gate."
```

## Field Definitions

| Field | Required | Contract |
| --- | --- | --- |
| `from_skill` | Yes | Exact skill identifier emitting the handoff |
| `to_skill` | Yes | Exact target skill identifier (or `samnvaya` for final rollup) |
| `status` | Yes | `ready` (done & verified), `blocked` (cannot proceed without peer), or `needs_review` (pending gate approval) |
| `files_locked` | Yes | Repo-relative paths/globs claimed exclusively for the active wave |
| `files_touched` | Yes | Exact repo-relative paths created, edited, or deleted (empty list if read-only) |
| `checks_passed` | Yes | Exact commands executed and pass counts/exit codes (never write "should pass") |
| `open_risks` | Yes | Remaining gaps, untested viewports/environments, or `["none"]` |
| `next_action` | Yes | Single imperative action naming the expected output from `to_skill` |

## Blocker Handling Rules

- Emit `status: blocked` immediately when progress requires editing a file outside the skill's owned scope.
- Include the exact owning skill in `to_skill` and the minimal decision/contract needed in `next_action`.
- Never silently mutate lockfiles, auth internals, DB schemas, or CI configs owned by another active lane.
- On receiving a `blocked` payload, `samnvaya` pauses only dependent downstream lanes; independent lanes continue uninterrupted.

## Wave Merge Check (Orchestrator)

Before promoting any parallel wave to `pariksha` or `pravaha`:

- [ ] Intersection of `files_touched` across parallel lanes is empty.
- [ ] Every `checks_passed` entry maps to a real command output in the current session.
- [ ] Any `open_risks` item is explicitly triaged (resolved, accepted with owner, or escalated to `kavach`/`vega`).
- [ ] If files were added, renamed, or structurally reorganized, `smriti` refreshed `.agent-cache/CONTEXT.md`.
