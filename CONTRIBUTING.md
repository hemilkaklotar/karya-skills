# Contributing to karya-skills

Thank you for helping improve `karya-skills`. Contributions stay fast and painless when every PR follows the repository's open `SKILL.md` standard, zero-dependency script policy, and automated validation gates.

## Before You Start

1. Read [AGENTS.md](AGENTS.md) and [STANDARDS.md](STANDARDS.md).
2. Check open [Issues](https://github.com/hemilkaklotar/karya-skills/issues) and [Pull Requests](https://github.com/hemilkaklotar/karya-skills/pulls) to avoid duplicating work.
3. For substantial changes or brand-new skills, open a **New Skill / Enhancement** issue first to align on `stage`, `swarm_role`, and `connects_to` boundaries.

## Local Setup

Only **Python 3 (standard library only)** and **Git** are required—no Node, pip, or virtual environment needed for core validation.

```bash
git clone https://github.com/hemilkaklotar/karya-skills.git
cd karya-skills
python3 scripts/sync_skills.py
python3 scripts/build_repomap.py
python3 scripts/validate_repo.py
```

*(On Windows, use `python` if `python3` is unavailable.)*

## Adding or Updating a Skill

1. Place the skill at `skills/<skill-name>/` using a lowercase ASCII identifier matching `^[a-z]+(-[a-z]+)*$` (max 32 characters).
2. Author `SKILL.md` strictly **`<= 160` lines** using the required frontmatter fields in [STANDARDS.md](STANDARDS.md) (`name`, `description`, `license`, `metadata.version`, `metadata.stage`, `metadata.swarm_role`, `metadata.triggers`, `metadata.consumes`, `metadata.produces`, `metadata.connects_to`).
3. Move detailed rubrics, checklists, schemas, and CLI matrices into `references/*.md` (each `> 10` lines) and link every reference from `SKILL.md`.
4. Update [REGISTRY.md](REGISTRY.md) and [README.md](README.md) when adding or renaming a skill.
5. Keep scripts zero-dependency (Python 3 standard library only) and cross-platform (`pathlib`, UTF-8, POSIX paths in JSON).
6. Never include hardcoded secrets, piped remote shell execution patterns, safety-bypass instructions, prohibited legacy labels, or non-ASCII script ranges.

## Updating the GitHub Pages Explorer (`site/`)

- Keep `site/` build-free (plain HTML, CSS, vanilla JS) with zero external CDN runtime dependencies.
- Preserve semantic CSS tokens for dark/light parity, WCAG 2.2 AA contrast (`>= 4.5:1` text, `>= 3:1` UI), keyboard navigation (`/` search, `Escape` close), focus return, `>= 44x44px` touch targets, and `prefers-reduced-motion`.
- Never use `innerHTML` for fetched Markdown or manifest content—build DOM nodes safely via `document.createElement` and `textContent`.
- Preview locally from repo root:
  ```bash
  python3 -m http.server 8000
  ```
  Then open `http://localhost:8000/site/` (the app reads `./skills-manifest.json` on GitHub Pages and falls back to `../skills-manifest.json` during local preview).

## Mandatory Pre-PR Verification

Run these three commands in order and confirm `validate_repo.py` exits `0`:

```bash
python3 scripts/sync_skills.py
python3 scripts/build_repomap.py
python3 scripts/validate_repo.py
```

Verify `.agent-cache/` stays untracked in `git status`.

## Commit Messages & Pull Requests

Use [Conventional Commits](https://www.conventionalcommits.org/):

- `feat(skills): ...` — new skill or major capability
- `fix(<skill>): ...` — rule, reference, or script bug fix
- `docs: ...` — README, registry, or community doc updates
- `feat(site): ...` — GitHub Pages explorer improvements
- `ci: ...` — workflow updates (always pin actions to full 40-char commit SHAs)
- `chore: ...` — housekeeping

Keep PRs focused and small, fill out the PR checklist, and confirm both CI and Pages preview checks pass.

## Code of Conduct & Security

- All contributors are expected to follow our [Code of Conduct](CODE_OF_CONDUCT.md).
- Report security issues privately—never in public issues—following [SECURITY.md](SECURITY.md).
