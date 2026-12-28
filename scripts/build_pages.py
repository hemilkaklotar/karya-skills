#!/usr/bin/env python3
"""Assemble the static GitHub Pages bundle with Agent Skills discovery metadata.

Standard library only. Works on Linux, macOS, and Windows.
Outputs into --out (default: _site):
  - site/* (HTML, CSS, JS, favicon)
  - skills-manifest.json
  - skills/*
  - .well-known/agent-skills/index.json (v0.2.0 discovery schema with sha256 digests)
  - .nojekyll
"""

from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import sys
from pathlib import Path

DEFAULT_BASE_URL = "https://hemilkaklotar.github.io/karya-skills"
DISCOVERY_SCHEMA = "https://schemas.agentskills.io/discovery/0.2.0/schema.json"


def build_pages(root: Path, out_dir: Path, base_url: str) -> int:
    root = root.resolve()
    out_dir = (out_dir if out_dir.is_absolute() else root / out_dir).resolve()
    site_dir = root / "site"
    skills_dir = root / "skills"
    manifest_path = root / "skills-manifest.json"

    if not site_dir.is_dir():
        print(f"[ERROR] Missing site directory: {site_dir}", file=sys.stderr)
        return 1
    if not manifest_path.is_file():
        print(f"[ERROR] Missing manifest: {manifest_path} (run scripts/sync_skills.py)", file=sys.stderr)
        return 1

    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    base = base_url.rstrip("/")

    if out_dir.exists():
        shutil.rmtree(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    # Copy static explorer assets, manifest, and full skills directory
    shutil.copytree(site_dir, out_dir, dirs_exist_ok=True)
    shutil.copy2(manifest_path, out_dir / "skills-manifest.json")
    shutil.copytree(skills_dir, out_dir / "skills")
    (out_dir / ".nojekyll").write_text("", encoding="utf-8")

    # Build /.well-known/agent-skills/index.json (v0.2.0 discovery schema)
    discovery_skills = []
    for skill in manifest.get("skills", []):
        name = skill["name"]
        skill_md_path = skills_dir / name / "SKILL.md"
        if not skill_md_path.is_file():
            continue
        digest = hashlib.sha256(skill_md_path.read_bytes()).hexdigest()
        discovery_skills.append(
            {
                "name": name,
                "type": "skill-md",
                "description": skill["description"],
                "url": f"{base}/skills/{name}/SKILL.md",
                "digest": f"sha256:{digest}",
            }
        )

    well_known_dir = out_dir / ".well-known" / "agent-skills"
    well_known_dir.mkdir(parents=True, exist_ok=True)
    index_payload = {
        "$schema": DISCOVERY_SCHEMA,
        "skills": discovery_skills,
    }
    (well_known_dir / "index.json").write_text(
        json.dumps(index_payload, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )

    print(
        f"[PAGES] built {out_dir.relative_to(root).as_posix() if out_dir.is_relative_to(root) else out_dir} "
        f"({len(discovery_skills)} discoverable skills)"
    )
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Assemble static GitHub Pages bundle with .well-known/agent-skills/index.json."
    )
    parser.add_argument("--root", default=".", help="Repository root directory (default: .).")
    parser.add_argument("--out", default="_site", help="Output directory (default: _site).")
    parser.add_argument(
        "--base-url",
        default=DEFAULT_BASE_URL,
        help=f"Public Pages base URL (default: {DEFAULT_BASE_URL}).",
    )
    args = parser.parse_args()
    return build_pages(Path(args.root), Path(args.out), args.base_url)


if __name__ == "__main__":
    sys.exit(main())
