## Summary

Describe the change and link the related issue (if any).

## Change Type

- [ ] New skill or skill update (`skills/`)
- [ ] Automation script (`scripts/`)
- [ ] GitHub Pages UI (`site/`)
- [ ] Open-source docs / community health files
- [ ] CI / GitHub Actions (`.github/workflows/`)

## Verification Checklist

- [ ] `python3 scripts/sync_skills.py` completed with `0 missing links`
- [ ] `python3 scripts/build_repomap.py` succeeded (`.agent-cache/` remains untracked)
- [ ] `python3 scripts/validate_repo.py` exited `0` (including naming cleanliness & static security scan)
- [ ] Every modified `SKILL.md` is `<= 160` lines with referenced `references/*.md` files `> 10` lines
- [ ] Updated `REGISTRY.md` / `README.md` / `CHANGELOG.md` if behavior or skill roster changed
- [ ] *(If `site/` changed)* Verified light/dark contrast, keyboard navigation (`/` and `Escape`), mobile layout, and reduced motion

## Notes / Risks

List any open risks or follow-up items (or `none`).
