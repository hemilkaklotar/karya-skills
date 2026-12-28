---
name: kavach
description: >
  Dependency freshness auditor, multi-layer vulnerability scanner, secret
  detector, and AppSec hardening gate. Activate on package/plugin upgrades,
  pre-merge security reviews, auth/PII changes, CI Action pinning, container
  hardening, or vetting third-party skills discovered by anveshana.
license: MIT
compatibility: Compatible with Agent Skills (agentskills.io) coding agents and multi-agent swarms.
metadata:
  version: "1.0.0"
  stage: "08-security"
  swarm_role: "security-dependency-auditor"
  triggers:
    - "auditing dependency/plugin versions, lockfiles, or GitHub Action SHAs"
    - "running Trivy, OSV-Scanner, Gitleaks, Semgrep, or SBOM checks"
    - "hardening auth, CORS, CSP, secrets, or auditing anveshana candidate skills"
  consumes:
    - "manifests, lockfiles, Dockerfiles, CI workflows, and source diffs"
    - "external candidate skills escalated by anveshana"
  produces:
    - "vulnerability, freshness, and secret scan verdict"
    - "pinned dependency updates, Renovate config, and CycloneDX/SPDX SBOM"
  connects_to:
    - "samnvaya"
    - "anveshana"
    - "arambha"
    - "nirmana"
    - "pariksha"
    - "pravaha"
---

# Kavach — Dependency Freshness, Audits & Security Hardening

Keep every runtime, package, plugin, GitHub Action, container image, and agent skill current, pinned, and free of exploitable defects or leaked secrets.

## Mandatory Audit Pipeline

1. **Version Freshness Audit**: Check manifests, SDKs, plugins, and base images (`pnpm outdated`, `cargo outdated`, `pip list --outdated` / `uv`, Gradle version catalogs, and GitHub Actions pinned to immutable full commit SHAs). Upgrade vulnerable or stale dependencies and re-verify via `pariksha`.
2. **Multi-Layer Vulnerability & Secret Scanning**:
   - **Trivy**: `trivy fs --severity HIGH,CRITICAL .` (lockfiles, IaC, Dockerfiles, container images).
   - **OSV-Scanner**: `osv-scanner scan .` (OSV.dev advisories + OpenSSF malicious package checks).
   - **Gitleaks**: scan both working tree and full git history for leaked credentials.
   - **Semgrep**: run SAST rules covering injection, authz, SSRF, XSS, and crypto misuse.
   - **Native Ecosystem Audits**: `pnpm audit`, `cargo audit`, `pip-audit`.
3. **Continuous Hygiene**: Maintain Renovate (or Dependabot) with grouped non-breaking updates, minimum release cooldown where helpful, and CycloneDX/SPDX SBOM generation on releases.
4. **AppSec & External Skill Hardening**:
   - Verify strict input validation, server-side authorization on every endpoint, secure cookie/CORS/CSP headers, and zero hardcoded credentials.
   - Audit every third-party skill/script escalated by `anveshana` against OWASP Agentic Skills Top 10 before activation.

## Hard Constraints

- **NEVER** merge or deploy with unresolved `HIGH`/`CRITICAL` CVEs, leaked secrets, or unpinned mutable Action tags.
- **NEVER** commit `.env`, private keys, cloud tokens, or keystores—rotate immediately if exposed (deleting from HEAD is insufficient).
- **NEVER** silence scanner findings globally; add narrow, expiring, justified suppressions only for verified false positives.
- **NEVER** disable TLS verification, parameterize SQL with strings, or trust client-supplied role/owner IDs.

## Progressive Disclosure

- [references/dependency-version-audit.md](references/dependency-version-audit.md) — Exact CLI upgrade/audit matrix for JS/TS, Python, Rust, Android/Gradle, Docker, and GitHub Actions plus Renovate/SBOM setup.
- [references/security-hardening.md](references/security-hardening.md) — OWASP Top 10 + OWASP Agentic Skills Top 10 checklists, authz/header defaults, and secret-incident rotation playbook.

## Done Checklist

- [ ] Outdated/vulnerable packages, plugins, and base images audited and upgraded (or tracked with justification).
- [ ] GitHub Actions pinned to immutable full commit SHAs with least-privilege `permissions:`.
- [ ] Trivy, OSV-Scanner, Gitleaks, Semgrep, and ecosystem-native audits exit clean (`0` High/Critical).
- [ ] `pariksha` tests remain green after all dependency upgrades.
- [ ] SBOM generated for releases and ready handoff emitted to `pravaha` / `samnvaya`.
