# Security Policy

Security is foundational to `karya-skills`. Because AI agent skills guide code generation and shell workflows, treat prompt-injection, supply-chain, secret-leak, and XSS findings with high priority.

## Supported Versions

| Version | Supported |
| --- | --- |
| `main` (latest release `1.x`) | Yes |
| Older commits / forks | No |

## Scope

In scope for security reports:

- Malicious or unsafe instructions inside `skills/*/SKILL.md` or `skills/*/references/*.md` (e.g., prompt injection, data exfiltration, unsafe shell advice).
- Vulnerabilities in repository scripts (`scripts/build_repomap.py`, `scripts/sync_skills.py`, `scripts/validate_repo.py`), such as path traversal, symlink escape, or parser bugs.
- Cross-site scripting (XSS), injection, or unsafe link handling in the GitHub Pages explorer (`site/`).
- GitHub Actions workflow permission escalation or unpinned action risks (`.github/workflows/`).

## Reporting a Vulnerability

**Do NOT open a public GitHub issue for security vulnerabilities.**

Please submit a private report via GitHub Security Advisories:

- https://github.com/hemilkaklotar/karya-skills/security/advisories/new

Include:

1. Affected file(s), skill identifier, or workflow.
2. Concise reproduction steps or proof-of-concept payload.
3. Potential impact (supply-chain, prompt injection, code execution, secret exposure, XSS).
4. Optional suggested fix or mitigation.

## Response Targets

- **Acknowledgement**: within 72 hours.
- **Triage & fix plan**: within 7 days for confirmed High/Critical reports.
- **Disclosure**: coordinated after a fix is merged to `main` and validated by `scripts/validate_repo.py`.

## Built-In Safeguards

- All Python scripts in `scripts/` use Python 3 standard library only (zero third-party runtime dependencies).
- `scripts/validate_repo.py` runs static security checks on every PR (piped remote execution, hardcoded secret patterns, safety overrides, destructive commands, path traversal checks).
- GitHub Actions workflows pin every action to an immutable 40-character commit SHA with least-privilege `permissions:`.
- The GitHub Pages explorer builds DOM nodes strictly via safe text APIs without `innerHTML`.
