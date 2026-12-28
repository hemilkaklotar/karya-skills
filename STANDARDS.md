# Authoring Standards

Contract for authoring, wiring, securing, and validating every skill in this repository.

## Required Folder Structure

```text
skills/<skill-name>/
├── SKILL.md          # Required: YAML frontmatter + concise procedural instructions (<= 160 lines)
├── references/       # Required: deep rubrics, checklists, schemas, CLI matrices (> 10 lines each)
├── scripts/          # Optional: deterministic zero-dependency helper scripts
└── assets/           # Optional: static templates or fixtures referenced by SKILL.md
```

- Keep all skill identifiers lowercase ASCII matching `^[a-z]+(-[a-z]+)*$` (max 32 characters).
- Folder name and frontmatter `name` MUST match verbatim.
- Exclude non-ASCII script characters and forbidden legacy labels from all file contents, paths, metadata, and commit messages.

## Required YAML Frontmatter Schema

Start every `SKILL.md` on line 1 with `---` YAML frontmatter:

```yaml
---
name: <skill-name>
description: >
  Concise 2-3 sentence trigger-rich description of what this skill owns
  and when agents must activate it.
license: MIT
compatibility: Compatible with Agent Skills (agentskills.io) coding agents and multi-agent swarms.
metadata:
  version: "1.0.0"
  stage: "<00-orchestrate .. 11-deploy>"
  swarm_role: "<kebab-case-role-id>"
  triggers:
    - "<concrete trigger 1>"
    - "<concrete trigger 2>"
    - "<concrete trigger 3>"
  consumes:
    - "<input artifact or state>"
  produces:
    - "<output artifact or state>"
  connects_to:
    - "<existing-sibling-skill>"
---
```

| Field | Required | Validation Rule |
| --- | --- | --- |
| `name` | Yes | Matches folder name, `^[a-z]+(-[a-z]+)*$`, `<= 32` chars |
| `description` | Yes | Non-empty, trigger-rich scope + activation conditions |
| `license` | Yes | SPDX identifier (`MIT`) |
| `compatibility` | Recommended | `agentskills.io` compatibility statement |
| `metadata.version` | Yes | Semantic version string |
| `metadata.stage` | Yes | Ordered lifecycle prefix (`00-orchestrate` through `11-deploy`, or `99-domain` for extensions) |
| `metadata.swarm_role` | Yes | Unique kebab-case routing role |
| `metadata.triggers` | Yes | Non-empty list of concrete activation triggers |
| `metadata.consumes` | Recommended | Input files, manifests, or states required |
| `metadata.produces` | Recommended | Output artifacts or verified gates produced |
| `metadata.connects_to` | Yes | Non-empty list; every target MUST exist in `skills/` |

## Line Budget & Progressive Disclosure

- Every `SKILL.md` MUST stay strictly **`<= 160` lines**.
- Write zero filler: every bullet MUST state an actionable rule, threshold, constraint, or verification check.
- Place detailed tables, rubrics, CLI matrices, and templates inside `references/*.md` (> 10 lines each).
- Every `references/*.md` path mentioned in `SKILL.md` MUST resolve inside that skill directory.

## Zero-Intervention Onboarding Workflow

When adding a new core or project-local skill, run these three zero-dependency commands in order:

```bash
python3 scripts/sync_skills.py
python3 scripts/validate_repo.py
python3 scripts/build_repomap.py
```

1. `sync_skills.py` discovers all skills (use `--extra-dir <dir>` for project-local installs and `--link-to <dir>` to symlink/copy into agent discovery folders), updates `skills-manifest.json`, and wires reverse graph edges automatically.
2. `validate_repo.py` verifies schema compliance, line budgets, cross-links, manifest parity, naming cleanliness, and static security rules.
3. `build_repomap.py` incrementally refreshes `.agent-cache/repomap.json` and `.agent-cache/CONTEXT.md`.

## Security & OWASP Agentic Skills Hygiene

- Never embed hardcoded secrets, tokens, or private keys in `SKILL.md`, `references/`, or `scripts/`.
- Never include piped remote shell execution patterns (fetching and immediately piping untrusted URLs into a shell interpreter) or destructive filesystem commands.
- Never instruct agents to bypass sandboxes, ignore system safety rules, disable security checks, or exfiltrate workspace data.
- Pin external tools and actions cleanly; prefer standard-library scripts inside `scripts/` to avoid supply-chain drift.
- Pass `anveshana` peer comparison + `kavach` audit before promoting any externally discovered skill.
