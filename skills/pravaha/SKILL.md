---
name: pravaha
description: >
  Builds and hardens CI/CD pipelines, GitHub Actions workflows, preview and
  production deployments, automated releases, health endpoints, structured
  logging, SLO alerts, and one-command rollbacks. Use whenever the user asks to
  write or fix a GitHub Actions workflow, deploy to Cloudflare/Docker/Pages/VPS,
  automate Android APK/AAB releases, configure /health or /ready checks, set up
  monitoring or alerts, generate release notes, or roll back production. Do
  NOT use for bootstrapping a brand-new repo from scratch, writing app feature
  code, running local unit test suites, or auditing package CVEs directly.
license: MIT
compatibility: Compatible with Agent Skills (agentskills.io) coding agents and multi-agent swarms.
metadata:
  version: "1.1.0"
  stage: "11-deploy"
  swarm_role: "release-ops-engineer"
  triggers:
    - "creating or hardening CI/CD, GitHub Actions, and preview/prod deploys"
    - "automating releases, changelogs, mobile APK/AAB signing, or migrations"
    - "setting up /health, /ready, structured logs, SLO alerts, or rollbacks"
  consumes:
    - ".karya/qa-report.md (green pariksha verdict)"
    - ".karya/security-report.md (green kavach verdict + SBOM)"
    - "build artifacts and deployment configuration"
  produces:
    - "SHA-pinned CI/CD workflows and verified deployment"
    - ".karya/release.md (smoke check + rollback runbook)"
  connects_to:
    - "samnvaya"
    - "arambha"
    - "pariksha"
    - "kavach"
    - "vega"
---

# Pravaha — CI/CD, Release Automation & Production Ops

Automate deterministic, SHA-pinned pipelines from push to verified production release with minimal-noise observability and instant rollback.

## When to Activate & Scope Boundaries

- Activate for GitHub Actions workflows, preview/staging/prod deploys, GitHub Pages, Workers/Docker/mobile releases, health/readiness endpoints, SLO alerts, and rollback playbooks.
- Redirect out-of-scope requests: greenfield project setup (`arambha`), business logic/migrations (`nirmana`), writing local test suites (`pariksha`), CVE/secret scanning (`kavach`), latency optimization (`vega`).

## Pre-Flight Checks & Inputs

- Confirm `.karya/qa-report.md` (`pariksha`) and `.karya/security-report.md` (`kavach`) are green before any production promotion.
- Verify deployment CLI/auth (`gh`, `wrangler`, `docker`, cloud OIDC) exists:
  - IF live deploy credentials or CLI are unavailable, emit validated workflows + manual exact promotion commands in `.karya/release.md`—never claim deploy succeeded.

## Execution Workflow

1. Read `references/cicd-deployment-automation.md` before writing GitHub Actions, platform release configs, or versioning pipelines.
2. Read `references/observability-rollback.md` before adding `/health`, `/ready`, structured logs, SLO alerts, or rollback procedures.
3. Enforce strict gate order: lint/format -> typecheck/build -> `pariksha` -> `kavach` (Trivy/OSV/Gitleaks/Semgrep + SBOM) -> preview/staging -> expand DB migration -> prod deploy.
4. Pin every third-party Action `uses:` to a full 40-char commit SHA, set top-level `permissions: contents: read`, and add concurrency guards (never cancel active prod deploys).
5. Post-deploy verification:
   - IF `/health` returns the new commit SHA (`200`), `/ready` returns `200`, and `pariksha` smoke checks pass, finalize `.karya/release.md`.
   - ELSE execute immediate rollback (previous Worker version, immutable `<git-sha>` container tag, or revert commit) BEFORE debugging live.

## Inter-Skill Handoff Contract

- Reads: `.karya/qa-report.md`, `.karya/security-report.md`, `.karya/perf-report.md`, and `sbom.cdx.json`.
- Writes: `.github/workflows/*.yml`, release/ops docs, and `.karya/release.md`.
- Coordinates post-deploy smoke checks with `pariksha` and reports live URL + rollback tag to `samnvaya`.

## Failure Modes & Recovery

- **Floating Action tag or overly broad `permissions:`**: Resolve exact 40-char commit SHA and scope write permissions strictly to the job needing them.
- **Hidden files missing from Pages artifacts**: Set `include-hidden-files: true` when deploying `.well-known/` or `.nojekyll` via `actions/upload-pages-artifact`.
- **Destructive DB drop during rollback**: Keep migrations expand-migrate-contract so previous app builds run safely against the schema.
- **Secret printed into CI logs**: Rotate secret immediately (`kavach`) and mask/inject via platform secret store or OIDC.

## Exit Evidence Gate

- [ ] CI/deploy workflows pass with full 40-char SHA pins and least-privilege `permissions:`.
- [ ] `pariksha` and `kavach` gates verified green prior to production promotion.
- [ ] Live `/health` / HTTP probe and smoke checks recorded with exact status codes and URLs.
- [ ] `.karya/release.md` documents deployed commit SHA, artifact/SBOM location, and one-command rollback steps.
