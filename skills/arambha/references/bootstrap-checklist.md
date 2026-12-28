# Project Bootstrap Checklist

Stack-specific defaults for zero-to-one solo repositories. Use current stable LTS releases; confirm latest versions before pinning.

## Common Baseline (Every Repo)

- Initialize Git on `main` with clean `.gitignore` covering OS files, build outputs, dependencies, `.env*`, and `.agent-cache/`.
- Add `.env.example` listing every required environment variable name with non-secret example formats and startup validation rules.
- Add `AGENTS.md` (cold-start steps + dev/test/build commands) and link agent skills via `python3 scripts/sync_skills.py --link-to .agents/skills`.
- Add lightweight git hooks (e.g., Lefthook or pre-commit) running formatter check, fast lint, and secret scan on staged files.
- Add starter CI (`.github/workflows/ci.yml`) with pinned immutable commit SHAs running lint → typecheck → tests → `kavach` scan.

## Web / TypeScript (`pnpm` + Strict TS)

- Runtime: current Node.js LTS (pin in `.nvmrc` / `package.json` `engines`) + `pnpm` (`packageManager` field).
- TypeScript: `"strict": true`, `"noUncheckedIndexedAccess": true`, `"exactOptionalPropertyTypes": true`, `"verbatimModuleSyntax": true`.
- Quality: Biome (or ESLint flat config + Prettier) for fast lint/format; Vitest for unit/component tests; Playwright + `@axe-core/playwright` ready for E2E/a11y.
- Scripts: `dev`, `build`, `typecheck`, `lint`, `test`, `test:e2e`, `check` (runs all gates).

## Python / FastAPI (`uv` + Ruff + Pytest)

- Toolchain: `uv` with `pyproject.toml` and committed `uv.lock`; pin supported Python version in `.python-version`.
- Quality: `ruff check` + `ruff format --check`, strict `pyright` or `mypy --strict`, `pytest` + `pytest-asyncio` + `httpx` test client.
- Validation: Pydantic v2 models at every API/config boundary (`pydantic-settings` for typed env loading).
- Scripts/tasks: Document reproducible `uv run ...` commands in `AGENTS.md` and CI.

## Rust (`cargo` + Clippy + Nextest/Test)

- Toolchain: Pin channel in `rust-toolchain.toml`; commit `Cargo.lock` for binaries/services.
- Quality: `cargo fmt --check`, `cargo clippy --all-targets -- -D warnings`, `cargo test` (or `cargo nextest run`).
- Security: Configure `cargo-audit` / `cargo-deny` rules early; keep `unsafe_code = "forbid"` unless explicitly justified.

## Mobile / Kotlin (Gradle Version Catalog)

- Manage all dependency and plugin versions centrally in `gradle/libs.versions.toml` (never scatter hardcoded versions across modules).
- Enable Kotlin compiler warnings-as-errors, ktlint/detekt formatting & static checks, Compose compiler metrics where relevant, and release shrinking (R8) rules.
- Keep signing keystores out of git; read CI signing values strictly from encrypted secret storage.
- Pair UI screens with Maestro declarative smoke flows.

## Full-Stack Monorepo (Keep It Simple)

- Prefer a single workspace (`pnpm` workspaces or Cargo workspace) with clear vertical directories (`apps/web`, `apps/api`, `packages/contracts`, `tests/e2e`).
- Share API schemas/types from `packages/contracts` so frontend and backend never drift.
- Only add Turborepo/Nx caching once cold builds actually exceed ~30s—avoid premature orchestration overhead.
- Run `python3 scripts/build_repomap.py` and `kavach` baseline scan immediately after the first clean build.
