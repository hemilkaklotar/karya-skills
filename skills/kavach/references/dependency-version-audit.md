# Dependency & Version Audit Matrix

CLI commands and upgrade hygiene across every ecosystem used in solo projects.

## Ecosystem Audit & Upgrade Commands

| Ecosystem | Outdated Check | Vulnerability Audit | Safe Upgrade / Pin Practice |
| --- | --- | --- | --- |
| **JS / TS (`pnpm` / `npm`)** | `pnpm outdated` / `npm outdated` | `pnpm audit --audit-level=high` / `npm audit` | Update lockfile, enforce `ignore-scripts` review for new deps, re-run `pariksha` |
| **Python (`uv` / `pip`)** | `uv tree --outdated` / `pip list --outdated` | `pip-audit` | Regenerate `uv.lock`, pin runtime in `.python-version`, verify `pytest` |
| **Rust (`cargo`)** | `cargo outdated` | `cargo audit` & `cargo deny check` | Commit `Cargo.lock` for binaries/apps, review `RUSTSEC` advisories |
| **Android / Kotlin (Gradle)** | Gradle Versions Plugin (`dependencyUpdates`) | OWASP Dependency-Check / OSV-Scanner | Centralize versions in `gradle/libs.versions.toml`; verify R8 release build |
| **Containers & IaC** | `trivy image <ref>` | `trivy fs --severity HIGH,CRITICAL .` / `trivy config .` | Pin base images by immutable digest (`@sha256:...`), run as non-root user |
| **GitHub Actions** | Renovate / `pinact` check | `zizmor` / `actionlint` | Pin every `uses:` to full 40-char commit SHA with version comment |

## Multi-Layer Cross-Ecosystem Scanners

```bash
# Lockfiles, IaC, containers (fail CI on HIGH/CRITICAL)
trivy fs --severity HIGH,CRITICAL --exit-code 1 .

# OSV.dev advisories + OpenSSF malicious package intelligence
osv-scanner scan source -r .

# Working tree + full git history secret scan
gitleaks detect --source . --redact

# Static application security testing (SAST)
semgrep scan --config auto --error
```

- Run native audits AND `osv-scanner` / `trivy` in CI because advisory databases lag unevenly across ecosystems.
- Always pass `--redact` in CI secret-scan logs so a leaked token is never echoed back into build logs.

## Continuous Hygiene (Renovate / Dependabot)

- Group non-major patch/minor updates into weekly PRs to avoid alert fatigue for a solo operator.
- Schedule major upgrades individually with full `pariksha` E2E + `vega` checks before merging.
- Enable a short **minimum release age / cooldown** (e.g., 3–7 days for non-security patches) to dodge freshly poisoned npm/PyPI releases.
- Auto-pin GitHub Actions and Docker digests via Renovate (`helpers:pinGitHubActionDigests`, `pinDigests`).

## SBOM Export (Release Artifact)

Generate a CycloneDX or SPDX Software Bill of Materials on every production release:

```bash
trivy fs --format cyclonedx --output sbom.cdx.json .
```

Attach `sbom.cdx.json` to the release artifact in `pravaha` for fast post-disclosure blast-radius lookups.
