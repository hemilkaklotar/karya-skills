# Peer Benchmark Rubric

Use this 100-point weighted rubric to compare 2–3 candidate agent skills before installing one.

## Weighted Scoring Matrix

| Criterion | Weight | 0 (Reject) | Half Credit | Full Score |
| --- | --- | --- | --- | --- |
| **Security & Trust** | 30 pts | Unverified source, opaque scripts, or any injection/exfil risk | Community repo with readable markdown; no scripts | Official vendor/org repo, permissive license, clean audit, zero risky patterns |
| **Recency & Freshness** | 25 pts | Recommends deprecated APIs/SDKs or abandoned > 18 months | Maintained within 12 months; minor version lag | Updated within 6 months; reflects current stable tool/API versions |
| **Stack Specificity** | 20 pts | Generic advice overlapping existing core skills | Covers ecosystem broadly but misses target version | Matches exact framework, runtime, config files, and idioms of the project |
| **Conciseness & Tokens** | 15 pts | Bloated single file > 300 lines with prose essays | 160–300 lines or minimal progressive disclosure | `SKILL.md <= 160` lines with modular `references/` and zero fluff |
| **Verification & Scripts** | 10 pts | No test/verify steps or "looks good" heuristics | Clear binary checklist and exact CLI verify commands | Deterministic stdlib verification script + exact CLI gate commands |

## Candidate Comparison Table Template

```markdown
| Candidate | Source / License | Sec (30) | Fresh (25) | Spec (20) | Conc (15) | Ver (10) | Total | Decision |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| candidate-a | official/repo (MIT) | 30 | 23 | 19 | 14 | 9 | 95 | Select |
| candidate-b | community/repo (Apache-2.0) | 22 | 18 | 16 | 10 | 6 | 72 | Reject (<75) |
```

## Tie-Breaking & Selection Rules

1. **Minimum Threshold**: Any candidate with total `< 75` OR **Security `< 24/30`** is disqualified.
2. **Official Origin First**: On ties within 3 points, prefer the official framework/vendor repository over third-party mirrors.
3. **Smaller Attack Surface**: Prefer pure Markdown + stdlib scripts over skills requiring `npm`/`pip` installs or live remote hooks.
4. **Build Locally When Necessary**: If no candidate clears 75 points, author a minimal focused skill directly from official documentation following `STANDARDS.md`, audit it, and wire it via `sync_skills.py`.
5. **Version Pinning**: Record upstream repo URL, commit SHA or release tag, and SPDX license in your handoff notes so `kavach` can re-audit later.
