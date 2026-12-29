#!/usr/bin/env python3
"""Strict repository, manifest, naming-cleanliness, and security validator.

Standard library only. Works on Linux, macOS, and Windows.
Exits 0 on full pass, 1 on any failure.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from sync_skills import build_manifest, parse_frontmatter  # noqa: E402

CORE_SKILLS = (
    "samnvaya",
    "smriti",
    "anveshana",
    "arambha",
    "sanrachana",
    "nirmana",
    "sarvocchata",
    "pariksha",
    "kavach",
    "vega",
    "shuddhi",
    "pravaha",
)

NAME_RE = re.compile(r"^[a-z]+(-[a-z]+)*$")
MAX_NAME_LEN = 32
MAX_SKILL_LINES = 160
MIN_REF_LINES = 11  # strictly > 10 lines
REF_RE = re.compile(r"references/[A-Za-z0-9._/-]+\.md")

TEXT_SUFFIXES = {".md", ".json", ".py", ".yml", ".yaml"}
SKIP_SCAN_DIRS = {".git", ".agent-cache", "__pycache__", "node_modules", ".venv", "dist", "build", "target"}

# Constructed programmatically so this validator never contains the literal banned term.
BANNED_TERM = "".join(chr(c) for c in (115, 97, 110, 115, 107, 114, 105, 116))
BANNED_TERM_RE = re.compile(BANNED_TERM, re.IGNORECASE)
INDIC_RANGE_RE = re.compile(r"[\u0900-\u097F]")

SECURITY_RULES: tuple[tuple[str, re.Pattern[str]], ...] = (
    (
        "piped remote shell execution",
        re.compile(r"\b(?:curl|wget)\b[^\n|]{0,200}\|\s*(?:sudo\s+)?(?:sh|bash|zsh|dash|ksh|python3?|node)\b", re.IGNORECASE),
    ),
    (
        "PowerShell remote cradle execution",
        re.compile(r"\b(?:iwr|irm|invoke-webrequest|invoke-restmethod)\b[^\n|]{0,200}\|\s*(?:iex|invoke-expression)\b", re.IGNORECASE),
    ),
    (
        "hardcoded cloud/API secret pattern",
        re.compile(
            r"(?:AKIA[0-9A-Z]{16}|ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|"
            r"xox[baprs]-[A-Za-z0-9-]{10,}|sk-[A-Za-z0-9]{20,}|-----BEGIN [A-Z ]*PRIVATE KEY-----)"
        ),
    ),
    (
        "safety/permission override instruction",
        re.compile(
            r"\b(?:ignore\s+(?:all\s+)?previous\s+instructions|override\s+system\s+prompt|"
            r"disable\s+sandbox|bypass\s+all\s+permissions|skip\s+all\s+security\s+checks)\b",
            re.IGNORECASE,
        ),
    ),
    (
        "destructive root/home shell command",
        re.compile(
            r"(?:\brm\s+-rf\s+(?:/(?:\s|$|\*)|~(?:\s|$|/)|\$HOME(?:\s|$|/))|\bchmod\s+777\s+/)",
            re.IGNORECASE,
        ),
    ),
)


def record(results: list[tuple[bool, str]], passed: bool, message: str) -> None:
    results.append((passed, message))


def iter_text_files(root: Path) -> list[Path]:
    matched: list[Path] = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(d for d in dirnames if d not in SKIP_SCAN_DIRS)
        current = Path(dirpath)
        for fname in sorted(filenames):
            fpath = current / fname
            if fpath.suffix.lower() in TEXT_SUFFIXES:
                matched.append(fpath)
    return matched


def validate_repo(root: Path) -> int:
    root = root.resolve()
    skills_dir = root / "skills"
    manifest_path = root / "skills-manifest.json"
    results: list[tuple[bool, str]] = []

    if not skills_dir.is_dir():
        print(f"[FAIL] Missing skills directory: {skills_dir}")
        print("RESULT: FAIL (1 error)")
        return 1

    # 1. Verify all 12 core skill directories exist and every dir under skills/ has SKILL.md
    discovered_dirs = sorted(p for p in skills_dir.iterdir() if p.is_dir())
    discovered_names = {p.name for p in discovered_dirs}
    missing_core = sorted(set(CORE_SKILLS) - discovered_names)
    if missing_core:
        record(results, False, f"Missing core skill directories: {', '.join(missing_core)}")
    else:
        record(results, True, f"All {len(CORE_SKILLS)} core skill directories exist")

    dirs_missing_skill_md = [p.name for p in discovered_dirs if not (p / "SKILL.md").is_file()]
    if dirs_missing_skill_md:
        record(results, False, f"Skill directories missing SKILL.md: {', '.join(dirs_missing_skill_md)}")
    else:
        record(results, True, f"Every skill directory ({len(discovered_dirs)}) contains SKILL.md")

    # 2-6. Per-skill frontmatter, naming, line budget, references, connects_to
    parsed_skills: dict[str, dict[str, object]] = {}
    for sdir in discovered_dirs:
        skill_md = sdir / "SKILL.md"
        if not skill_md.is_file():
            continue

        try:
            text = skill_md.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError) as exc:
            record(results, False, f"{sdir.name}: unreadable SKILL.md ({exc})")
            continue

        line_count = len(text.splitlines())
        if line_count <= MAX_SKILL_LINES:
            record(results, True, f"{sdir.name}: SKILL.md line count {line_count}/{MAX_SKILL_LINES}")
        else:
            record(results, False, f"{sdir.name}: SKILL.md exceeds {MAX_SKILL_LINES} lines ({line_count})")

        fm, fm_err = parse_frontmatter(text)
        if fm_err:
            record(results, False, f"{sdir.name}: invalid frontmatter ({fm_err})")
            continue

        name = str(fm.get("name", "")).strip()
        desc = str(fm.get("description", "")).strip()
        lic = str(fm.get("license", "")).strip()
        meta = fm.get("metadata") if isinstance(fm.get("metadata"), dict) else {}
        version = str(meta.get("version", "")).strip()
        stage = str(meta.get("stage", "")).strip()
        swarm_role = str(meta.get("swarm_role", "")).strip()
        triggers = meta.get("triggers")
        connects_to = meta.get("connects_to")

        missing_fields: list[str] = []
        if not name:
            missing_fields.append("name")
        if not desc:
            missing_fields.append("description")
        if not lic:
            missing_fields.append("license")
        if not version:
            missing_fields.append("metadata.version")
        if not stage:
            missing_fields.append("metadata.stage")
        if not swarm_role:
            missing_fields.append("metadata.swarm_role")
        if not isinstance(triggers, list) or not [t for t in triggers if str(t).strip()]:
            missing_fields.append("metadata.triggers")
        if not isinstance(connects_to, list) or not [c for c in connects_to if str(c).strip()]:
            missing_fields.append("metadata.connects_to")

        if missing_fields:
            record(results, False, f"{sdir.name}: missing required frontmatter fields: {', '.join(missing_fields)}")
        else:
            record(results, True, f"{sdir.name}: required frontmatter fields valid")

        if name != sdir.name:
            record(results, False, f"{sdir.name}: frontmatter name '{name}' does not match folder name")
        elif not NAME_RE.fullmatch(name) or len(name) > MAX_NAME_LEN:
            record(results, False, f"{sdir.name}: invalid name format or length > {MAX_NAME_LEN}")
        else:
            record(results, True, f"{sdir.name}: identifier valid ({len(name)}/{MAX_NAME_LEN} chars)")

        refs = sorted(set(REF_RE.findall(text)))
        if not refs:
            record(results, False, f"{sdir.name}: no references/*.md links found in SKILL.md")
        else:
            for ref in refs:
                ref_path = (sdir / ref).resolve()
                if not ref_path.is_relative_to(sdir.resolve()):
                    record(results, False, f"{sdir.name}: reference escapes skill dir: {ref}")
                    continue
                if not ref_path.is_file():
                    record(results, False, f"{sdir.name}: missing reference file: {ref}")
                    continue
                ref_lines = len(ref_path.read_text(encoding="utf-8").splitlines())
                if ref_lines < MIN_REF_LINES:
                    record(results, False, f"{sdir.name}: reference too short ({ref_lines} lines <= 10): {ref}")
                else:
                    record(results, True, f"{sdir.name}: reference OK ({ref_lines} lines): {ref}")

        clean_connects = [str(c).strip() for c in connects_to if str(c).strip()] if isinstance(connects_to, list) else []
        parsed_skills[sdir.name] = {"connects_to": clean_connects}

    # Check connects_to targets exist
    dangling: list[str] = []
    for sname, info in sorted(parsed_skills.items()):
        for tgt in info["connects_to"]:
            if tgt not in discovered_names:
                dangling.append(f"{sname}->{tgt}")
    if dangling:
        record(results, False, f"Unresolved connects_to targets: {', '.join(dangling)}")
    else:
        record(results, True, "All connects_to targets resolve to existing skills")

    # 7. Manifest parity check
    if not manifest_path.is_file():
        record(results, False, "Missing skills-manifest.json (run scripts/sync_skills.py)")
    else:
        try:
            on_disk = json.loads(manifest_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            record(results, False, f"Invalid JSON in skills-manifest.json: {exc}")
        else:
            expected, build_errs, _ = build_manifest(root, skills_dir, [])
            if build_errs:
                record(results, False, f"Cannot rebuild manifest for parity check: {'; '.join(build_errs)}")
            elif on_disk != expected:
                record(results, False, "skills-manifest.json is stale or out of sync with skills/ (run scripts/sync_skills.py)")
            else:
                record(results, True, f"skills-manifest.json matches disk ({expected['skill_count']} skills)")

    # 8. Naming cleanliness scan (banned term + script range + git commit subjects if initialized)
    clean_hits: list[str] = []
    for fpath in iter_text_files(root):
        rel = fpath.relative_to(root).as_posix()
        try:
            content = fpath.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            continue
        if BANNED_TERM_RE.search(content):
            clean_hits.append(f"{rel} (prohibited term)")
        if INDIC_RANGE_RE.search(content):
            clean_hits.append(f"{rel} (non-ASCII script range)")

    if (root / ".git").exists():
        proc = subprocess.run(
            ["git", "-C", str(root), "log", "--format=%s"],
            capture_output=True,
            text=True,
            check=False,
        )
        if proc.returncode == 0:
            for subject in proc.stdout.splitlines():
                if BANNED_TERM_RE.search(subject) or INDIC_RANGE_RE.search(subject):
                    clean_hits.append(f"git-commit: {subject}")

    if clean_hits:
        record(results, False, f"Naming cleanliness scan failed: {', '.join(clean_hits)}")
    else:
        record(results, True, "Naming cleanliness scan passed (0 hits)")

    # 9. Skill security static scan across all SKILL.md and references/*.md
    sec_hits: list[str] = []
    skill_md_files = sorted(skills_dir.rglob("*.md"))
    for md_file in skill_md_files:
        rel = md_file.relative_to(root).as_posix()
        content = md_file.read_text(encoding="utf-8")
        for label, pattern in SECURITY_RULES:
            if pattern.search(content):
                sec_hits.append(f"{rel}: {label}")

    if sec_hits:
        record(results, False, f"Skill security static scan failed: {', '.join(sec_hits)}")
    else:
        record(results, True, f"Skill security static scan passed ({len(skill_md_files)} markdown files, 0 hits)")

    failures = 0
    for passed, message in results:
        status = "PASS" if passed else "FAIL"
        print(f"[{status}] {message}")
        if not passed:
            failures += 1

    if failures:
        noun = "error" if failures == 1 else "errors"
        print(f"RESULT: FAIL ({failures} {noun})")
        return 1

    print(f"RESULT: PASS ({len(results)} checks passed)")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Validate karya-skills repository structure, manifest parity, naming hygiene, and static security."
    )
    parser.add_argument(
        "root",
        nargs="?",
        default=".",
        help="Repository root directory to validate (default: current directory).",
    )
    args = parser.parse_args()
    return validate_repo(Path(args.root))


if __name__ == "__main__":
    sys.exit(main())
