---
name: kavach
description: >
  Audits dependency freshness, scans for CVEs, leaked secrets, and SAST bugs
  using Trivy, OSV-Scanner, Gitleaks, Semgrep, and native audits, pins GitHub
  Action SHAs, hardens OWASP/auth/CORS/CSP, and generates SBOMs. Use whenever
  the user asks to check outdated or vulnerable packages, run a security scan,
  detect leaked API keys, upgrade lockfiles, pin Action commit SHAs, configure
  Renovate/Dependabot, harden auth headers, or vet a third-party agent skill.
  Do NOT use for unit/E2E functional testing, writing deploy pipelines,
  optimizing page speed/queries, or refactoring code style.
license: MIT
compatibility: Compatible with Agent Skills (agentskills.io) coding agents and multi-agent swarms.
metadata:
  version: "1.1.0"
  stage: "08-security"
  swarm_role: "security-dependency-auditor"
  triggers:
    - "auditing outdated packages, CVEs, secrets, SAST findings, or SBOMs"
    - "pinning GitHub Actions to commit SHAs or configuring Renovate/Dependabot"
    - "hardening auth/CORS/CSP/OWASP or vetting external candidate skills"
  consumes:
    - "manifests, lockfiles, Dockerfiles, CI workflows, and source diffs"
    - ".karya/skill-audit.md (when escalated by anveshana)"
  produces:
    - ".karya/security-report.md"
    - "pinned dependency updates and CycloneDX/SPDX SBOM"
  connects_to:
    - "samnvaya"
    - "anveshana"
    - "arambha"
    - "nirmana"
    - "pariksha"
    - "pravaha"
---

# Kavach — Dependency Freshness, Scans & Security Hardening

Keep every dependency, plugin, Action, container, secret store, and external skill current, pinned, and free of High/Critical exposure.

## When to Activate & Scope Boundaries

- Activate on package/plugin upgrades, pre-merge security gates, auth/PII/SQL changes, secret-leak incidents, CI Action pinning, and external skill audits.
- Redirect out-of-scope requests: functional/E2E tests (`pariksha`), CI deploy automation (`pravaha`), query/bundle tuning (`vega`), dead-code cleanup (`shuddhi`), finding new skills (`anveshana`).

## Pre-Flight Checks & Inputs

- Detect manifests (`package.json`, `uv.lock`, `Cargo.lock`, `gradle/libs.versions.toml`, `Dockerfile`, `.github/workflows/*.yml`).
- Check available scanners (`trivy`, `osv-scanner`, `gitleaks`, `semgrep`, `npm`/`pnpm audit`, `pip-audit`, `cargo audit`):
  - IF external scanners are absent locally, run native ecosystem audits, git-history secret regex checks, and `scripts/validate_repo.py` static scans, and record missing scanners explicitly as `open_risks` in `.karya/security-report.md` (never fake a clean Trivy pass).

## Execution Workflow

1. Read `references/dependency-version-audit.md` before checking outdated versions, running multi-layer scans, configuring Renovate, or exporting SBOMs.
2. Read `references/security-hardening.md` before reviewing authz/CORS/CSP/OWASP defenses, secret leaks, or third-party agent skills.
3. Run dependency freshness + vulnerability scans (`trivy fs --severity HIGH,CRITICAL`, `osv-scanner`, `gitleaks detect --redact`, `semgrep`, plus ecosystem-native audits).
4. Audit CI workflows and containers: pin every GitHub Action `uses:` to a full 40-char commit SHA with least-privilege `permissions:`, and pin Docker base images by digest.
5. Branch on findings:
   - IF a leaked credential is detected, revoke/rotate at the provider FIRST, remove from working tree, and document scrubbing steps.
   - IF vulnerable/stale packages are upgraded, hand off to `pariksha` to confirm green tests before clearing merge.
   - ELSE generate CycloneDX SBOM (`sbom.cdx.json`) for releases and write `.karya/security-report.md`.

## Inter-Skill Handoff Contract

- Reads: lockfiles, workflows, source diffs, and `.karya/skill-audit.md` (from `anveshana`).
- Writes: `.karya/security-report.md`, optional `sbom.cdx.json`, and safe dependency/workflow patches.
- Clears or blocks `pravaha` deployments and `anveshana` script-bearing skill installs.

## Failure Modes & Recovery

- **Missing local scanner treated as pass**: Forbidden—log missing CLI tool explicitly and recommend running it in CI.
- **Deleting a leaked secret from HEAD without rotating**: Always rotate at the provider first; git history retains old commits until scrubbed.
- **Global scanner suppression**: Replace broad ignores with narrow, expiring, justified exceptions only for verified false positives.
- **Breaking upgrade**: Roll back the single offending major bump and isolate it in its own PR with `pariksha` verification.

## Exit Evidence Gate

- [ ] Every available freshness, CVE, secret (`--redact`), SAST, and Action SHA-pin check executed with exact output recorded.
- [ ] Zero unresolved `HIGH`/`CRITICAL` CVEs, leaked secrets, or floating Action tags.
- [ ] `pariksha` confirmed green after any dependency upgrades.
- [ ] `.karya/security-report.md` lists executed scanners, skipped/missing tools, and `pravaha` release verdict.
