# CI/CD & Deployment Automation Reference

Deterministic, SHA-pinned pipeline templates and target-specific release checklists for solo operators.

## Hardened GitHub Actions Defaults

- Set top-level `permissions: contents: read` and grant write scopes (`packages: write`, `id-token: write`, `contents: write`) strictly per job.
- Pin every third-party `uses:` action to its immutable **40-character commit SHA** with a trailing `# vX.Y.Z` version comment.
- Enable `concurrency` groups with `cancel-in-progress: true` on PR workflows (never cancel in-flight production deploys).
- Cache package downloads by lockfile hash (`pnpm`, `uv`, `cargo`, `gradle`) for fast solo feedback loops.
- Upload Playwright traces, coverage summaries, and `sbom.cdx.json` as retained build artifacts.
- Prefer OIDC federated credentials over long-lived cloud API keys whenever supported by the host.

## Release Flow Stages

```text
PR opened / updated:
  lint + format -> typecheck -> unit/contract tests -> Playwright + axe -> Trivy/OSV/Gitleaks/Semgrep -> preview deploy

Tag / merge to main:
  full gate -> version & changelog -> SBOM export -> expand DB migration -> prod deploy -> /health + smoke check
```

## Platform-Specific Release Checklists

### Edge / Serverless (e.g., Cloudflare Workers / Pages / D1)
- Bind secrets via platform secret manager (`wrangler secret put`), never inside `wrangler.toml`.
- Preview deployments run isolated preview DB/KV bindings—never touch production D1/KV from PR branches.
- Run forward-compatible D1 migrations before promoting Worker traffic; verify rollback version ID with `wrangler deployments list`.

### Containers & VPS / PaaS
- Use multi-stage Dockerfiles producing minimal non-root images pinned by `@sha256:` base digest.
- Pass Trivy image scan (`HIGH,CRITICAL`) before pushing to registry.
- Tag images immutably with git commit SHA (never rely only on `:latest`) so rollback is an exact re-pin.
- Include explicit `HEALTHCHECK` and graceful `SIGTERM` shutdown draining in-flight requests.

### Mobile Releases (Android APK / AAB & iOS)
- Build signed release artifacts strictly inside CI from encrypted keystore secrets (never commit `.jks` or `.p12`).
- Run R8/ProGuard shrinking + Maestro critical smoke flow against the release/staging build before store promotion.
- Use staged rollout (e.g., 5% → 25% → 100%) on Play Store / TestFlight to catch crashes early.

## Versioning & Release Notes

- Use Conventional Commits (`feat:`, `fix:`, `perf:`, `refactor:`, `ci:`, `docs:`) so semantic versions (`MAJOR.MINOR.PATCH`) and changelogs generate automatically (`release-please` or git tags).
- Keep release artifacts reproducible and tied to an exact commit SHA + SBOM.
