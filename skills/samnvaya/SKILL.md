---
name: samnvaya
description: >
  Orchestrates multi-step software engineering tasks, parallel agent lanes,
  and cross-domain feature workflows through skills-manifest.json. Use whenever
  a user asks to plan and build an end-to-end feature spanning backend, UI,
  tests, security, or deployment, coordinate multiple skills, break down a
  broad roadmap task, manage parallel file locks, or resolve cross-phase
  handoffs. Do NOT use for single-focus edits such as styling one CSS
  component, fixing one isolated bug, running a standalone test command,
  scaffolding an empty repo, or renaming one symbol.
license: MIT
compatibility: Compatible with Agent Skills (agentskills.io) coding agents and multi-agent swarms.
metadata:
  version: "1.1.0"
  stage: "00-orchestrate"
  swarm_role: "swarm-orchestrator"
  triggers:
    - "multi-step end-to-end feature spanning backend, UI, tests, and deploy"
    - "coordinating parallel lanes, file locks, or cross-skill handoffs"
    - "breaking down a broad task and routing through skills-manifest.json"
  consumes:
    - "skills-manifest.json"
    - ".agent-cache/CONTEXT.md"
    - "user task specification"
  produces:
    - ".karya/plan.md"
    - "consolidated final verification report"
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

# Samnvaya — End-to-End Task Orchestrator

Route complex engineering work to the smallest set of specialized skills using `skills-manifest.json`, disjoint file locks, and mandatory completion gates.

## When to Activate & Scope Boundaries

- Activate on multi-phase features, parallel workstreams, broad migrations, or ambiguous cross-domain goals.
- Redirect single-focus tasks immediately: repo map (`smriti`), external skill install (`anveshana`), new repo setup (`arambha`), architecture only (`sanrachana`), backend code (`nirmana`), UI/CSS (`sarvocchata`), tests (`pariksha`), security/deps (`kavach`), perf (`vega`), cleanup (`shuddhi`), deploy (`pravaha`).

## Pre-Flight Checks & Inputs

- Read `.agent-cache/CONTEXT.md` first; if missing or stale, run `python3 scripts/build_repomap.py`.
- Read `skills-manifest.json`; if missing, run `python3 scripts/sync_skills.py` before routing.
- Fallback: if running in a single-agent session without subagents, execute lanes sequentially while preserving separate `.karya/` handoffs and file boundaries.

## Execution Workflow

1. Read `references/routing-protocol.md` before decomposing phases or dispatching parallel lanes.
2. Check whether the project's stack/domain is covered in `skills-manifest.json`:
   - IF a framework, cloud provider, or domain skill is missing, invoke `anveshana`, wait for `sync_skills.py`, reload `skills-manifest.json`, and continue.
   - ELSE select the minimal ordered skill chain from the manifest's `stage`, `triggers`, `consumes`, and `produces`.
3. Write `.karya/plan.md` listing phases, assigned skill per lane, explicit disjoint `files_locked` sets, and exit gates.
4. Execute lanes:
   - IF lanes share zero writable files (for example `src/api/` vs `src/ui/`), run them in parallel.
   - ELSE serialize shared files (lockfiles, schemas, global CSS tokens, root configs) with one writer per wave.
5. Enforce gates before advancing:
   - IF a specialist returns `status: blocked`, pause only dependent lanes and route the blocker to the owning sibling skill.
   - ELSE collect handoffs matching `references/handoff-schema.md`; read `references/handoff-schema.md` before assembling the final wave merge.
6. Run mandatory closing checks: `pariksha` for code/UI changes, `kavach` before merge/deploy, and `smriti` after structural edits.

## Inter-Skill Handoff Contract

- Reads: `.agent-cache/CONTEXT.md`, `skills-manifest.json`, and `.karya/*.md` specialist reports.
- Writes: `.karya/plan.md` containing lane map, `files_locked`, gate status, and consolidated `open_risks`.
- Every lane returns the YAML payload defined in `references/handoff-schema.md` with real command outputs in `checks_passed`.

## Failure Modes & Recovery

- **Overlapping edits across parallel lanes**: Stop conflicting wave, re-partition `files_locked`, and serialize the shared file before resuming.
- **Unrouted stack gap**: Do not improvise unfamiliar SDK steps; run `anveshana`, re-sync `skills-manifest.json`, and re-plan.
- **False completion without evidence**: Reject any lane lacking command output or failing `pariksha`/`kavach`; re-dispatch the owning skill.
- **Stale manifest after adding skills**: Run `python3 scripts/sync_skills.py` and re-read `skills-manifest.json` from disk.

## Exit Evidence Gate

- [ ] `.agent-cache/CONTEXT.md` and `skills-manifest.json` loaded; `missing_links` is `0`.
- [ ] `.karya/plan.md` reflects actual executed lanes and disjoint `files_locked`.
- [ ] `pariksha` passed for code/UI edits and `kavach` cleared merges/deploys (or open tool gaps explicitly listed).
- [ ] Final summary cites exact modified files, executed commands, exit codes, and remaining risks.
