---
name: pravaha
description: >
  End-to-end CI/CD, release automation, preview environments, observability,
  and one-command rollback engineering for solo operators. Activate when
  authoring GitHub Actions workflows, automating builds/deploys/migrations,
  configuring health checks and SLO alerts, or preparing production releases.
license: MIT
compatibility: Compatible with Agent Skills (agentskills.io) coding agents and multi-agent swarms.
metadata:
  version: "1.0.0"
  stage: "11-deploy"
  swarm_role: "release-ops-engineer"
  triggers:
    - "creating or hardening CI/CD pipelines and release workflows"
    - "automating preview/staging/prod deployments and DB migrations"
    - "setting up health endpoints, structured logging, alerts, or rollbacks"
  consumes:
    - "green pariksha test suite and kavach security/SBOM clearance"
    - "build artifacts, migration scripts, and deployment config"
  produces:
    - "deterministic SHA-pinned CI/CD pipeline"
    - "verified deployment, smoke check results, and rollback runbook"
  connects_to:
    - "samnvaya"
    - "arambha"
    - "pariksha"
    - "kavach"
    - "vega"
---

# Pravaha — CI/CD, Release Automation & Production Ops

Automate every step from `git push` to live production, health verification, and instant rollback so a solo developer operates calmly with zero manual deploy rituals.

## Release Pipeline Order (Strict Gate Sequence)

1. **Lint & Format**: Strict zero-warning lint and formatter checks.
2. **Typecheck & Build**: Deterministic locked install + strict compile/bundle.
3. **Verify (`pariksha`)**: Unit, API/contract, Playwright + `@axe-core/playwright`, and Maestro smoke flows (as applicable).
4. **Secure (`kavach`)**: Trivy (`HIGH,CRITICAL`), OSV-Scanner, Gitleaks (`--redact`), Semgrep, and CycloneDX SBOM export.
5. **Stage / Preview Deploy**: Deploy ephemeral preview or staging environment first; apply forward-compatible DB migrations.
6. **Promote & Smoke Test**: Deploy production artifact, verify `/health` returns `200` + expected commit SHA, and run read-only `pariksha` smoke checks.
7. **Observe & Rollback Ready**: Confirm structured logs, error-rate/latency alerts, and a tested one-command rollback path.

## Hard Constraints

- **NEVER** deploy directly from a dirty laptop without reproducible CI verification.
- **NEVER** use floating mutable GitHub Action tags (`@v4`, `@main`)—pin to full 40-char commit SHAs with minimal `permissions:`.
- **NEVER** execute destructive/irreversible DB drops inside the same deploy that stops using a column (expand → migrate → contract).
- **NEVER** print secrets or tokens into CI logs or store signing keys in git.

## Progressive Disclosure

- [references/cicd-deployment-automation.md](references/cicd-deployment-automation.md) — GitHub Actions hardening, semantic versioning/changelog automation, Cloudflare/edge, container, and Android APK release patterns.
- [references/observability-rollback.md](references/observability-rollback.md) — Health/readiness endpoints, structured logging fields, solo-operator SLO alerts, post-deploy smoke checks, and instant rollback playbook.

## Done Checklist

- [ ] CI workflow runs lint → typecheck → `pariksha` → `kavach` → build → deploy cleanly.
- [ ] All GitHub Actions pinned to full commit SHAs with explicit least-privilege `permissions:`.
- [ ] Forward-compatible DB migration order and secret-injection settings verified.
- [ ] Release tag/changelog and SBOM artifact generated cleanly.
- [ ] Post-deploy `/health` smoke check green and one-command rollback steps documented.
