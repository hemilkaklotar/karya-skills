# Changelog

All notable changes to `karya-skills` are documented in this file.
This project adheres to [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- `skills.sh` (`npx skills`) one-line install UX across `README.md`, hero install bar, per-agent tabs, and per-skill drawer (`--skill <name>` and `npx skills use`).
- `scripts/build_pages.py` generating the static Pages bundle plus `/.well-known/agent-skills/index.json` (v0.2.0 discovery schema with `sha256:` digests).
- Open-source community documentation: `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `SECURITY.md`, `SUPPORT.md`, and `CHANGELOG.md`.
- Structured `.github/ISSUE_TEMPLATE/` YAML forms (`bug_report.yml`, `new_skill.yml`, `config.yml`) and `.github/PULL_REQUEST_TEMPLATE.md`.
- Interactive, build-free GitHub Pages explorer under `site/` featuring live search, stage filters, dependency graph, skill detail drawer, copyable agent install commands, dark/light theme tokens, WCAG 2.2 AA accessibility, and safe in-page Markdown reader for every `SKILL.md` and `references/*.md`.
- SHA-pinned `.github/workflows/ci.yml` and `.github/workflows/pages.yml` automation pipelines.

### Changed
- Updated `README.md` with GitHub Pages live-explorer link and community file links.

## [1.0.0] - 2026-12-29

### Added
- Complete 12-skill end-to-end engineering suite (`samnvaya`, `smriti`, `anveshana`, `arambha`, `sanrachana`, `nirmana`, `sarvocchata`, `pariksha`, `kavach`, `vega`, `shuddhi`, `pravaha`).
- Zero-dependency Python 3 automation suite: `scripts/build_repomap.py`, `scripts/sync_skills.py`, and `scripts/validate_repo.py`.
- Deterministic `skills-manifest.json` routing graph, `AGENTS.md` cold-start entry guide, `STANDARDS.md`, and `REGISTRY.md`.
- Root MIT `LICENSE` file and README license notice.
