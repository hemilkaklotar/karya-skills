---
name: samnvaya
description: >
  Master swarm orchestrator and dynamic skill router for solo end-to-end
  engineering. Activate at the start of any multi-step task, cross-domain
  feature, parallel agent wave, or whenever routing, file-lock isolation,
  and completion gates must be coordinated through skills-manifest.json.
license: MIT
compatibility: Compatible with Agent Skills (agentskills.io) coding agents and multi-agent swarms.
metadata:
  version: "1.0.0"
  stage: "00-orchestrate"
  swarm_role: "swarm-orchestrator"
  triggers:
    - "new multi-step feature, bug hunt, or migration kickoff"
    - "coordinating parallel backend, UI, testing, and security lanes"
    - "resolving cross-skill blockers or reloading skills-manifest.json"
  consumes:
    - "skills-manifest.json"
    - ".agent-cache/CONTEXT.md"
    - "user task specification"
  produces:
    - "ordered execution plan with non-overlapping file locks"
    - "consolidated final verification summary"
  connects_to:
    - "smriti"
    - "anveshana"
    - "arambha"
    - "sanrachana"
    - "nirmana"
    - "sarvocchata"
    - "pariksha"
    - "kavach"
    - "vega"
    - "shuddhi"
    - "pravaha"
---

# Samnvaya — Swarm Orchestrator & Auto-Wiring Router

Route every engineering task to the smallest set of specialized skills using the live `skills-manifest.json` graph.
Preserve speed and safety by enforcing parallel file locks, automatic gap discovery, and mandatory quality gates.

## Execution Protocol

1. **Cold Start via `smriti`**: Read `.agent-cache/CONTEXT.md` before exploring source files. Run `python3 scripts/build_repomap.py` if stale.
2. **Load Live Manifest**: Read `skills-manifest.json` (never hardcode a static skill list) so any newly installed skill is immediately routable.
3. **Check Coverage Gaps**: If the stack, framework, or domain lacks a matching skill in `skills-manifest.json`, dispatch `anveshana` immediately. After `anveshana` runs `python3 scripts/sync_skills.py`, reload `skills-manifest.json` and resume without waiting for human wiring.
4. **Plan Lanes & Locks**: Split independent work into parallel lanes with mutually exclusive `files_locked` paths. Run dependent stages sequentially (`sanrachana` → `nirmana` / `sarvocchata` → `pariksha` → `kavach` → `pravaha`).
5. **Enforce Non-Negotiable Gates**:
   - **Never** close a coding task without green **`pariksha`** verification.
   - **Never** merge, publish, or deploy without green **`kavach`** dependency/security clearance.
   - Refresh **`smriti`** after structural changes or new modules.
6. **Collect Handoffs**: Require every specialist to return the YAML payload in [references/handoff-schema.md](references/handoff-schema.md). Resolve any `blocked` payload before advancing downstream lanes.

## Hard Constraints

- NEVER assign two parallel agents write ownership over the same file path.
- NEVER skip `anveshana` when facing an unfamiliar SDK/cloud target missing from `skills-manifest.json`.
- NEVER claim completion on skipped tests, failing scans, or unverified deployments.
- NEVER duplicate specialist logic inside the orchestrator—delegate to the owning skill.

## Progressive Disclosure

- [references/routing-protocol.md](references/routing-protocol.md) — Intent-to-skill routing matrix, parallel vs. sequential wave rules, and dynamic manifest reload loop.
- [references/handoff-schema.md](references/handoff-schema.md) — Standard YAML handoff contract, file-lock rules, status semantics, and escalation criteria.

## Done Checklist

- [ ] `.agent-cache/CONTEXT.md` and `skills-manifest.json` loaded at start.
- [ ] All missing domain skills discovered, audited, synced, and reloaded via `anveshana`.
- [ ] Every active lane declared non-overlapping `files_locked`.
- [ ] `pariksha` and `kavach` returned `status: ready` with recorded checks.
- [ ] Final report cites modified files, executed commands, and remaining risks (or `none`).
