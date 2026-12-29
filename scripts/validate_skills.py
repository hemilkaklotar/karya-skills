#!/usr/bin/env python3
"""Spec-compliance validator for agentskills.io skills and scripts.

Zero external dependencies (Python 3 standard library only).
Exits 0 on full pass, 1 on any failure.
"""

from __future__ import annotations

import argparse
import json
import py_compile
import re
import subprocess
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from sync_skills import build_manifest, extract_frontmatter, parse_frontmatter  # noqa: E402

REQUIRED_SKILLS = (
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

NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
LOCAL_LINK_RE = re.compile(r"(?:references|scripts|assets)/[A-Za-z0-9._/-]+")
POSITIVE_TRIGGER_RE = re.compile(r"\b(?:use (?:when|whenever)|trigger)\b", re.IGNORECASE)
NEGATIVE_TRIGGER_RE = re.compile(r"\bdo not use\b", re.IGNORECASE)
MAX_NAME_LEN = 64
MIN_DESC_LEN = 100
MAX_DESC_LEN = 1024
MAX_SKILL_LINES = 499  # strictly < 500 lines


def _record(results: list[tuple[bool, str]], passed: bool, message: str) -> None:
    results.append((passed, message))


def _check_relative_links(sdir: Path, text: str, results: list[tuple[bool, str]]) -> None:
    # Match relative paths to references/, scripts/, or assets/ inside SKILL.md
    raw_links = sorted(set(re.findall(r"(?<![A-Za-z0-9_/-])(?:references|scripts|assets)/[A-Za-z0-9._/-]+\.[A-Za-z0-9]+", text)))
    sdir_resolved = sdir.resolve()
    root_resolved = sdir_resolved.parent.parent
    for link in raw_links:
        parts = Path(link).parts
        if len(parts) != 2:
            _record(results, False, f"{sdir.name}: relative link exceeds one directory level deep: {link}")
            continue

        # Allow repo-level scripts/*.py references (e.g., scripts/build_repomap.py) or skill-local files
        local_candidate = (sdir_resolved / link).resolve()
        repo_candidate = (root_resolved / link).resolve() if parts[0] == "scripts" else None
        if local_candidate.is_relative_to(sdir_resolved) and local_candidate.is_file():
            _record(results, True, f"{sdir.name}: link OK (skill-local): {link}")
        elif repo_candidate is not None and repo_candidate.is_relative_to(root_resolved) and repo_candidate.is_file():
            _record(results, True, f"{sdir.name}: link OK (repo script): {link}")
        else:
            _record(results, False, f"{sdir.name}: broken relative link: {link}")


def _check_scripts(root: Path, results: list[tuple[bool, str]]) -> None:
    py_files = sorted((root / "scripts").glob("*.py"))
    hook_py = root / "routing" / "claude-hook" / "skill-activation-prompt.py"
    if hook_py.is_file():
        py_files.append(hook_py)

    for py_file in py_files:
        try:
            py_compile.compile(str(py_file), doraise=True)
            _record(results, True, f"py_compile OK: {py_file.relative_to(root).as_posix()}")
        except py_compile.PyCompileError as exc:
            _record(results, False, f"py_compile failed ({py_file.relative_to(root).as_posix()}): {exc.msg}")

    for sh_file in sorted((root / "scripts").glob("*.sh")):
        proc = subprocess.run(["bash", "-n", str(sh_file)], capture_output=True, text=True, check=False)
        rel = sh_file.relative_to(root).as_posix()
        if proc.returncode == 0:
            _record(results, True, f"bash -n OK: {rel}")
        else:
            _record(results, False, f"bash -n failed ({rel}): {proc.stderr.strip()}")


def validate_skills(root: Path) -> int:
    root = root.resolve()
    skills_dir = root / "skills"
    manifest_path = root / "skills-manifest.json"
    results: list[tuple[bool, str]] = []

    if not skills_dir.is_dir():
        print(f"[FAIL] Missing skills directory: {skills_dir}")
        return 1

    # 1. All 12 core skill folders exist with SKILL.md
    found_dirs = sorted(p for p in skills_dir.iterdir() if p.is_dir())
    found_names = {p.name for p in found_dirs}
    missing = sorted(set(REQUIRED_SKILLS) - found_names)
    _record(
        results,
        not missing,
        f"All {len(REQUIRED_SKILLS)} skill folders exist" if not missing else f"Missing skill folders: {', '.join(missing)}",
    )

    for sdir in found_dirs:
        skill_md = sdir / "SKILL.md"
        if not skill_md.is_file():
            _record(results, False, f"{sdir.name}: missing exact case-sensitive SKILL.md")
            continue

        text = skill_md.read_text(encoding="utf-8")
        lines = len(text.splitlines())
        _record(
            results,
            lines <= MAX_SKILL_LINES,
            f"{sdir.name}: SKILL.md {lines} lines (< 500)" if lines <= MAX_SKILL_LINES else f"{sdir.name}: SKILL.md {lines} lines (>= 500)",
        )

        raw_fm, raw_err = extract_frontmatter(text)
        if raw_err or raw_fm is None:
            _record(results, False, f"{sdir.name}: frontmatter error: {raw_err}")
            continue

        has_angles = "<" in raw_fm or ">" in raw_fm.replace("description: >", "")
        if "description: >" in raw_fm:
            # Strip YAML folded block indicator token before checking raw angle brackets
            scrubbed = re.sub(r"^description:\s*>", "description:", raw_fm, count=1, flags=re.MULTILINE)
            has_angles = "<" in scrubbed or ">" in scrubbed
        _record(
            results,
            not has_angles,
            f"{sdir.name}: frontmatter has no XML angle brackets" if not has_angles else f"{sdir.name}: frontmatter contains forbidden '<' or '>'",
        )

        fm, parse_err = parse_frontmatter(text)
        if parse_err:
            _record(results, False, f"{sdir.name}: YAML parse error: {parse_err}")
            continue

        name = str(fm.get("name", "")).strip()
        name_ok = bool(name == sdir.name and 1 <= len(name) <= MAX_NAME_LEN and NAME_RE.fullmatch(name))
        _record(
            results,
            name_ok,
            f"{sdir.name}: name valid ({name})" if name_ok else f"{sdir.name}: invalid name '{name}'",
        )

        desc = str(fm.get("description", "")).strip()
        desc_len = len(desc)
        desc_len_ok = MIN_DESC_LEN <= desc_len <= MAX_DESC_LEN
        _record(
            results,
            desc_len_ok,
            f"{sdir.name}: description length {desc_len} chars (100-1024)" if desc_len_ok else f"{sdir.name}: description length {desc_len} outside 100-1024",
        )

        pos_ok = bool(POSITIVE_TRIGGER_RE.search(desc))
        neg_ok = bool(NEGATIVE_TRIGGER_RE.search(desc))
        _record(
            results,
            pos_ok and neg_ok,
            f"{sdir.name}: description has positive + negative triggers"
            if (pos_ok and neg_ok)
            else f"{sdir.name}: description missing {'Use when/Trigger' if not pos_ok else ''}{' & ' if (not pos_ok and not neg_ok) else ''}{'Do NOT use' if not neg_ok else ''}",
        )

        _check_relative_links(sdir, text, results)

    # Check scripts compile cleanly
    _check_scripts(root, results)

    # Check manifest validity, parity, and 0 missing edges
    if not manifest_path.is_file():
        _record(results, False, "Missing skills-manifest.json")
    else:
        try:
            on_disk = json.loads(manifest_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            _record(results, False, f"Invalid JSON in skills-manifest.json: {exc}")
        else:
            expected, errs, _ = build_manifest(root, skills_dir, [])
            if errs:
                _record(results, False, f"Manifest build errors: {'; '.join(errs)}")
            elif on_disk != expected:
                _record(results, False, "skills-manifest.json is out of sync with skills/ (run scripts/sync_skills.py)")
            else:
                missing_links = on_disk.get("graph", {}).get("missing_links", [])
                _record(
                    results,
                    len(missing_links) == 0,
                    f"skills-manifest.json in sync ({on_disk['skill_count']} skills, 0 missing links)"
                    if len(missing_links) == 0
                    else f"skills-manifest.json has missing links: {missing_links}",
                )

    failures = 0
    for passed, msg in results:
        print(f"[{'PASS' if passed else 'FAIL'}] {msg}")
        if not passed:
            failures += 1

    if failures:
        print(f"RESULT: FAIL ({failures} error(s))")
        return 1
    print(f"RESULT: PASS ({len(results)} checks passed)")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Validate karya-skills against agentskills.io specs, links, scripts, and manifest sync."
    )
    parser.add_argument(
        "root",
        nargs="?",
        default=".",
        help="Repository root directory (default: current directory).",
    )
    args = parser.parse_args()
    return validate_skills(Path(args.root))


if __name__ == "__main__":
    sys.exit(main())
