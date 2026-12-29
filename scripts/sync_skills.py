#!/usr/bin/env python3
"""Autonomous skill discovery, manifest generation, and symlink/copy sync script.

Standard library only. Works on Linux, macOS, and Windows.
Supports:
  --skills-dir   Primary repository skills directory (default: skills)
  --extra-dir    Optional project-local skills directory (repeatable)
  --manifest     Output manifest path (default: skills-manifest.json)
  --link-to      Optional agent discovery target directory (symlink with copy fallback)
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shutil
import sys
from pathlib import Path
from typing import Any

SCHEMA_VERSION = "1.0.0"
REF_PATTERN = re.compile(r"references/[A-Za-z0-9._/-]+\.md")


def strip_quotes(value: str) -> str:
    val = value.strip()
    if len(val) >= 2 and val[0] == val[-1] and val[0] in {'"', "'"}:
        return val[1:-1].strip()
    return val


def extract_frontmatter(text: str) -> tuple[str | None, str | None]:
    """Extract raw YAML frontmatter block between leading '---' delimiters."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None, "SKILL.md must begin with '---' YAML frontmatter on line 1."
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            return "\n".join(lines[1:idx]), None
    return None, "SKILL.md frontmatter is missing closing '---' delimiter."


def _parse_block_scalar(lines: list[str], start: int, indicator: str, base_indent: int) -> tuple[str, int, str | None]:
    parts: list[str] = []
    i = start
    while i < len(lines):
        raw = lines[i]
        if not raw.strip():
            parts.append("")
            i += 1
            continue
        if "\t" in raw[: len(raw) - len(raw.lstrip())]:
            return "", i, f"Tab indentation forbidden at frontmatter line {i + 2}."
        indent = len(raw) - len(raw.lstrip(" "))
        if indent <= base_indent:
            break
        parts.append(raw.strip())
        i += 1
    joiner = " " if indicator.startswith(">") else "\n"
    cleaned = [p for p in parts if p] if indicator.startswith(">") else parts
    result = joiner.join(cleaned).strip()
    return result, i, None


def _parse_list(lines: list[str], start: int, list_indent: int) -> tuple[list[str], int, str | None]:
    items: list[str] = []
    i = start
    while i < len(lines):
        raw = lines[i]
        stripped = raw.strip()
        if not stripped or stripped.startswith("#"):
            i += 1
            continue
        if "\t" in raw[: len(raw) - len(raw.lstrip())]:
            return [], i, f"Tab indentation forbidden at frontmatter line {i + 2}."
        indent = len(raw) - len(raw.lstrip(" "))
        if indent < list_indent:
            break
        if indent == list_indent and stripped.startswith("- "):
            items.append(strip_quotes(stripped[2:]))
            i += 1
            continue
        break
    return items, i, None


def parse_mapping(lines: list[str], start: int, base_indent: int) -> tuple[dict[str, Any], int, str | None]:
    """Safe subset YAML parser supporting scalars, block scalars, nested dicts, and lists."""
    data: dict[str, Any] = {}
    i = start

    while i < len(lines):
        raw = lines[i]
        stripped = raw.strip()
        if not stripped or stripped.startswith("#"):
            i += 1
            continue
        if "\t" in raw[: len(raw) - len(raw.lstrip())]:
            return {}, i, f"Tab indentation forbidden at frontmatter line {i + 2}."
        indent = len(raw) - len(raw.lstrip(" "))
        if indent < base_indent:
            break
        if indent > base_indent:
            return {}, i, f"Unexpected indentation at frontmatter line {i + 2}: {raw!r}"
        if ":" not in stripped:
            return {}, i, f"Missing ':' at frontmatter line {i + 2}: {raw!r}"

        key, value = stripped.split(":", 1)
        key = key.strip()
        if not key or not re.match(r"^[A-Za-z_][A-Za-z0-9_-]*$", key):
            return {}, i, f"Invalid key at frontmatter line {i + 2}: {key!r}"
        val = value.strip()

        if val in {">", ">-", ">+", "|", "|-", "|+"}:
            parsed, i, err = _parse_block_scalar(lines, i + 1, val, base_indent)
            if err:
                return {}, i, err
            data[key] = parsed
            continue

        if val == "":
            # Peek next non-blank, non-comment line to decide list vs nested mapping
            j = i + 1
            while j < len(lines) and (not lines[j].strip() or lines[j].strip().startswith("#")):
                j += 1
            if j >= len(lines):
                data[key] = {}
                i = j
                continue
            nxt = lines[j]
            if "\t" in nxt[: len(nxt) - len(nxt.lstrip())]:
                return {}, j, f"Tab indentation forbidden at frontmatter line {j + 2}."
            nxt_indent = len(nxt) - len(nxt.lstrip(" "))
            if nxt_indent <= base_indent:
                data[key] = ""
                i = j
                continue
            if nxt.strip().startswith("- "):
                items, i, err = _parse_list(lines, j, nxt_indent)
                if err:
                    return {}, i, err
                data[key] = items
            else:
                nested, i, err = parse_mapping(lines, j, nxt_indent)
                if err:
                    return {}, i, err
                data[key] = nested
            continue

        if val.startswith("[") and val.endswith("]"):
            inner = val[1:-1].strip()
            data[key] = [strip_quotes(item) for item in inner.split(",") if item.strip()] if inner else []
            i += 1
            continue

        data[key] = strip_quotes(val)
        i += 1

    return data, i, None


def parse_frontmatter(text: str) -> tuple[dict[str, Any], str | None]:
    raw_fm, err = extract_frontmatter(text)
    if err is not None or raw_fm is None:
        return {}, err or "Invalid frontmatter."
    parsed, _, parse_err = parse_mapping(raw_fm.splitlines(), 0, 0)
    if parse_err:
        return {}, parse_err
    return parsed, None


def discover_skill_dirs(base_dir: Path) -> list[Path]:
    if not base_dir.exists() or not base_dir.is_dir():
        return []
    found: list[Path] = []
    seen: set[Path] = set()
    for candidate in sorted(base_dir.rglob("SKILL.md")):
        rel_parts = candidate.relative_to(base_dir).parts
        if len(rel_parts) > 3:
            continue
        skill_dir = candidate.parent.resolve()
        if skill_dir not in seen:
            seen.add(skill_dir)
            found.append(skill_dir)
    return found


def _display_path(skill_dir: Path, root: Path) -> str:
    resolved = skill_dir.resolve()
    root_resolved = root.resolve()
    if resolved.is_relative_to(root_resolved):
        return resolved.relative_to(root_resolved).as_posix()
    return resolved.as_posix()


def build_manifest(
    root: Path,
    skills_dir: Path,
    extra_dirs: list[Path],
) -> tuple[dict[str, Any], list[str], dict[str, Path]]:
    """Build deterministic manifest dictionary, errors list, and {name: path} map."""
    errors: list[str] = []
    entries: list[dict[str, Any]] = []
    name_to_dir: dict[str, Path] = {}

    sources: list[tuple[str, Path]] = [("core", skills_dir)]
    for ext in extra_dirs:
        sources.append(("extra", ext))

    for source_label, base in sources:
        for sdir in discover_skill_dirs(base):
            skill_md = sdir / "SKILL.md"
            try:
                raw_bytes = skill_md.read_bytes()
                text = raw_bytes.decode("utf-8")
            except (OSError, UnicodeDecodeError) as exc:
                errors.append(f"Cannot read {skill_md}: {exc}")
                continue

            fm, fm_err = parse_frontmatter(text)
            if fm_err:
                errors.append(f"{sdir.name}: {fm_err}")
                continue

            name = str(fm.get("name") or sdir.name).strip()
            if name in name_to_dir:
                errors.append(f"Duplicate skill identifier detected: '{name}' ({sdir})")
                continue
            name_to_dir[name] = sdir

            meta = fm.get("metadata") if isinstance(fm.get("metadata"), dict) else {}
            triggers = meta.get("triggers") if isinstance(meta.get("triggers"), list) else []
            consumes = meta.get("consumes") if isinstance(meta.get("consumes"), list) else []
            produces = meta.get("produces") if isinstance(meta.get("produces"), list) else []
            connects_to = meta.get("connects_to") if isinstance(meta.get("connects_to"), list) else []

            refs = sorted(
                {
                    ref
                    for ref in REF_PATTERN.findall(text)
                    if (sdir / ref).resolve().is_relative_to(sdir.resolve()) and (sdir / ref).is_file()
                }
            )

            entries.append(
                {
                    "name": name,
                    "stage": str(meta.get("stage", "99-extension")).strip(),
                    "swarm_role": str(meta.get("swarm_role", "")).strip(),
                    "version": str(meta.get("version", "0.1.0")).strip(),
                    "description": str(fm.get("description", "")).strip(),
                    "path": _display_path(sdir, root),
                    "source": source_label,
                    "triggers": [str(x).strip() for x in triggers if str(x).strip()],
                    "consumes": [str(x).strip() for x in consumes if str(x).strip()],
                    "produces": [str(x).strip() for x in produces if str(x).strip()],
                    "connects_to": sorted({str(x).strip() for x in connects_to if str(x).strip()}),
                    "references": refs,
                    "sha256_of_skill_md": hashlib.sha256(raw_bytes).hexdigest(),
                }
            )

    entries.sort(key=lambda item: (item["stage"], item["name"]))
    known_names = {entry["name"] for entry in entries}

    connects_map: dict[str, list[str]] = {}
    connected_from: dict[str, list[str]] = {entry["name"]: [] for entry in entries}
    missing_links: list[dict[str, str]] = []

    for entry in entries:
        src = entry["name"]
        targets = entry["connects_to"]
        connects_map[src] = targets
        for tgt in targets:
            if tgt in known_names:
                connected_from[tgt].append(src)
            else:
                missing_links.append({"from": src, "to": tgt})

    for key in connected_from:
        connected_from[key].sort()

    manifest = {
        "schema_version": SCHEMA_VERSION,
        "skill_count": len(entries),
        "skills": entries,
        "graph": {
            "connects_to": connects_map,
            "connected_from": connected_from,
            "missing_links": missing_links,
        },
    }
    return manifest, errors, name_to_dir


def link_skills(name_to_dir: dict[str, Path], target_dir: Path) -> tuple[int, int, int]:
    """Create symlinks (fallback to copy on restricted Windows) into target_dir."""
    target_dir.mkdir(parents=True, exist_ok=True)
    linked = 0
    copied = 0
    unchanged = 0

    for name, src_dir in sorted(name_to_dir.items()):
        dest = target_dir / name
        src_resolved = src_dir.resolve()

        if dest.is_symlink():
            try:
                if dest.resolve() == src_resolved:
                    unchanged += 1
                    continue
            except OSError:
                pass
            dest.unlink()
        elif dest.exists():
            if dest.is_dir():
                shutil.rmtree(dest)
            else:
                dest.unlink()

        try:
            os.symlink(src_resolved, dest, target_is_directory=True)
            linked += 1
        except (OSError, NotImplementedError):
            shutil.copytree(src_resolved, dest)
            copied += 1

    return linked, copied, unchanged


def install_routing_files(root: Path, target_dir: Path) -> list[str]:
    """Copy always-loaded routing templates into target_dir."""
    routing_dir = root / "routing"
    if not routing_dir.is_dir():
        raise FileNotFoundError(f"Routing directory not found: {routing_dir}")

    installed: list[str] = []
    target_dir.mkdir(parents=True, exist_ok=True)

    agents_src = routing_dir / "AGENTS.snippet.md"
    if agents_src.is_file():
        agents_dst = target_dir / "AGENTS.karya-skills.md"
        shutil.copy2(agents_src, agents_dst)
        installed.append(str(agents_dst))

    cursor_src = routing_dir / "karya-skills.mdc"
    if cursor_src.is_file():
        cursor_dir = target_dir / ".cursor" / "rules"
        cursor_dir.mkdir(parents=True, exist_ok=True)
        cursor_dst = cursor_dir / "karya-skills.mdc"
        shutil.copy2(cursor_src, cursor_dst)
        installed.append(str(cursor_dst))

    return installed


def install_claude_hook(root: Path, target_dir: Path) -> list[str]:
    """Copy Claude Code UserPromptSubmit hook script, rules, and settings snippet."""
    hook_src = root / "routing" / "claude-hook"
    if not hook_src.is_dir():
        raise FileNotFoundError(f"Claude hook directory not found: {hook_src}")

    hooks_dir = target_dir / "hooks"
    hooks_dir.mkdir(parents=True, exist_ok=True)
    installed: list[str] = []

    for fname in ("skill-activation-prompt.py", "skill-rules.json"):
        src = hook_src / fname
        if not src.is_file():
            raise FileNotFoundError(f"Missing hook file: {src}")
        dst = hooks_dir / fname
        shutil.copy2(src, dst)
        installed.append(str(dst))

    snippet_src = hook_src / "settings.snippet.json"
    if snippet_src.is_file():
        snippet_dst = hooks_dir / "settings.snippet.json"
        shutil.copy2(snippet_src, snippet_dst)
        installed.append(str(snippet_dst))

    return installed


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Scan skills, regenerate skills-manifest.json, link skills, and install routing helpers."
    )
    parser.add_argument("--skills-dir", default="skills", help="Primary skills directory (default: skills).")
    parser.add_argument(
        "--extra-dir",
        action="append",
        default=[],
        help="Additional project-local skills directory (may be specified multiple times).",
    )
    parser.add_argument(
        "--manifest",
        default="skills-manifest.json",
        help="Output JSON manifest path (default: skills-manifest.json).",
    )
    parser.add_argument(
        "--link-to",
        default=None,
        help="Optional agent discovery directory to symlink/copy discovered skills into.",
    )
    parser.add_argument(
        "--install-routing",
        default=None,
        metavar="DIR",
        help="Copy always-loaded AGENTS snippet and Cursor .mdc rule into DIR.",
    )
    parser.add_argument(
        "--install-claude-hook",
        default=None,
        metavar="CLAUDE_DIR",
        help="Copy Claude Code UserPromptSubmit hook files into CLAUDE_DIR/hooks/ (e.g., ~/.claude).",
    )
    args = parser.parse_args()

    root = Path.cwd().resolve()
    skills_dir = (Path(args.skills_dir) if Path(args.skills_dir).is_absolute() else root / args.skills_dir).resolve()
    extra_dirs = [
        (Path(p) if Path(p).is_absolute() else root / p).resolve()
        for p in args.extra_dir
    ]
    manifest_path = (Path(args.manifest) if Path(args.manifest).is_absolute() else root / args.manifest).resolve()

    manifest, errors, name_to_dir = build_manifest(root, skills_dir, extra_dirs)
    if errors:
        for err in errors:
            print(f"[ERROR] {err}", file=sys.stderr)
        return 1

    manifest_path.parent.mkdir(parents=True, exist_ok=True)
    manifest_path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    missing = manifest["graph"]["missing_links"]
    rel_manifest = _display_path(manifest_path, root)
    print(f"[SYNC] indexed {manifest['skill_count']} skill(s) -> {rel_manifest}")
    if missing:
        for link in missing:
            print(f"[WARN] missing connects_to target: {link['from']} -> {link['to']}")
    else:
        print("[SYNC] graph integrity: 0 missing links")

    if args.link_to:
        target_dir = Path(args.link_to).expanduser()
        if not target_dir.is_absolute():
            target_dir = root / target_dir
        linked, copied, unchanged = link_skills(name_to_dir, target_dir.resolve())
        print(
            f"[LINK] target={_display_path(target_dir, root)} "
            f"linked={linked} copied={copied} unchanged={unchanged}"
        )

    if args.install_routing:
        routing_target = Path(args.install_routing).expanduser()
        if not routing_target.is_absolute():
            routing_target = root / routing_target
        try:
            files = install_routing_files(root, routing_target.resolve())
        except FileNotFoundError as exc:
            print(f"[ERROR] {exc}", file=sys.stderr)
            return 1
        print(f"[ROUTING] installed {len(files)} file(s): {', '.join(files)}")

    if args.install_claude_hook:
        hook_target = Path(args.install_claude_hook).expanduser()
        if not hook_target.is_absolute():
            hook_target = root / hook_target
        try:
            files = install_claude_hook(root, hook_target.resolve())
        except FileNotFoundError as exc:
            print(f"[ERROR] {exc}", file=sys.stderr)
            return 1
        print(f"[HOOK] installed {len(files)} file(s): {', '.join(files)}")
        print("[HOOK] merge hooks/settings.snippet.json into settings.json to activate UserPromptSubmit.")

    return 0


if __name__ == "__main__":
    sys.exit(main())
