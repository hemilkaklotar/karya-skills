#!/usr/bin/env python3
"""Incremental content-addressed SHA-256 repository hashmap builder.

Standard library only. Works on Linux, macOS, and Windows.
Outputs:
  - <out>/repomap.json  Content-addressed metadata hashmap keyed by POSIX relative path.
  - <out>/CONTEXT.md    Ultra-compact (<120 lines) cold-start briefing for AI agents.
"""

from __future__ import annotations

import argparse
import ast
import hashlib
import json
import os
import re
import sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

SCHEMA_VERSION = "1.0.0"
MAX_SYMBOLS = 25
MAX_IMPORTS = 15
MAX_CONTEXT_LINES = 115

SKIP_DIRS = {
    ".git",
    "node_modules",
    "dist",
    "build",
    "target",
    ".venv",
    "__pycache__",
    ".agent-cache",
    ".next",
    ".turbo",
    "coverage",
}

SKIP_FILES = {
    "package-lock.json",
    "pnpm-lock.yaml",
    "yarn.lock",
    "bun.lock",
    "bun.lockb",
    "Cargo.lock",
    "poetry.lock",
    "uv.lock",
    "Pipfile.lock",
    "composer.lock",
    "Gemfile.lock",
    "gradle.lockfile",
}

BINARY_EXTENSIONS = {
    ".png",
    ".jpg",
    ".jpeg",
    ".gif",
    ".webp",
    ".ico",
    ".bmp",
    ".svgz",
    ".pdf",
    ".zip",
    ".tar",
    ".gz",
    ".xz",
    ".7z",
    ".rar",
    ".jar",
    ".war",
    ".apk",
    ".aab",
    ".ipa",
    ".exe",
    ".dll",
    ".so",
    ".dylib",
    ".bin",
    ".wasm",
    ".ttf",
    ".otf",
    ".woff",
    ".woff2",
    ".mp3",
    ".mp4",
    ".mov",
    ".webm",
    ".wav",
    ".sqlite",
    ".db",
    ".pyc",
    ".pyo",
}

EXT_TO_LANG = {
    ".py": "python",
    ".js": "javascript",
    ".mjs": "javascript",
    ".cjs": "javascript",
    ".jsx": "javascript",
    ".ts": "typescript",
    ".mts": "typescript",
    ".cts": "typescript",
    ".tsx": "typescript",
    ".rs": "rust",
    ".go": "go",
    ".kt": "kotlin",
    ".kts": "kotlin",
    ".java": "java",
    ".sql": "sql",
    ".yml": "yaml",
    ".yaml": "yaml",
    ".md": "markdown",
    ".json": "json",
    ".toml": "toml",
    ".sh": "shell",
    ".ps1": "powershell",
    ".css": "css",
    ".scss": "css",
    ".html": "html",
}

JS_SYMBOL_RE = re.compile(
    r"^\s*(?:export\s+(?:default\s+)?)?(?:async\s+)?(?:function\*?|class|interface|type|enum)\s+([A-Za-z_][A-Za-z0-9_]*)"
)
JS_COMP_RE = re.compile(
    r"^\s*(?:export\s+)?const\s+([A-Z][A-Za-z0-9_]*)\s*(?::[^=]+)?=\s*(?:async\s*)?(?:\(|[A-Za-z_][A-Za-z0-9_]*\s*=>)"
)
JS_IMPORT_RE = re.compile(
    r"""^\s*(?:import\s+(?:.+?\s+from\s+)?['"]([^'"]+)['"]|const\s+.*=\s*require\(\s*['"]([^'"]+)['"]\s*\))"""
)
RUST_SYMBOL_RE = re.compile(
    r"^\s*(?:pub(?:\([^)]+\))?\s+)?(?:async\s+)?(?:fn|struct|enum|trait|mod)\s+([A-Za-z_][A-Za-z0-9_]*)"
)
RUST_IMPORT_RE = re.compile(r"^\s*(?:pub\s+)?use\s+([^;]+);")
GO_SYMBOL_RE = re.compile(
    r"^\s*(?:func\s+(?:\([^)]+\)\s+)?([A-Za-z_][A-Za-z0-9_]*)|type\s+([A-Za-z_][A-Za-z0-9_]*)\s+(?:struct|interface))"
)
GO_IMPORT_RE = re.compile(r'^\s*(?:import\s+)?"([^"]+)"')
JVM_SYMBOL_RE = re.compile(
    r"^\s*(?:(?:public|private|protected|internal|open|abstract|sealed|data|suspend|override|final|static)\s+)*"
    r"(?:class|interface|object|record|enum|fun)\s+([A-Za-z_][A-Za-z0-9_]*)"
)
JVM_IMPORT_RE = re.compile(r"^\s*import\s+([A-Za-z0-9_.*]+)")
SQL_SYMBOL_RE = re.compile(
    r"^\s*CREATE\s+(?:TEMP(?:ORARY)?\s+)?(?:OR\s+REPLACE\s+)?(?:TABLE|VIEW|UNIQUE\s+INDEX|INDEX)\s+"
    r"(?:IF\s+NOT\s+EXISTS\s+)?[`\"]?([A-Za-z_][A-Za-z0-9_.]*)[`\"]?",
    re.IGNORECASE,
)
YAML_KEY_RE = re.compile(r"^([A-Za-z_][A-Za-z0-9_-]*)\s*:")
MD_HEADING_RE = re.compile(r"^(#{1,2})\s+(.+?)\s*$")


def _dedupe_cap(items: list[str], limit: int) -> list[str]:
    seen: set[str] = set()
    out: list[str] = []
    for item in items:
        clean = item.strip()
        if not clean or clean in seen:
            continue
        seen.add(clean)
        out.append(clean)
        if len(out) >= limit:
            break
    return out


def is_binary_bytes(raw: bytes) -> bool:
    return b"\x00" in raw[:2048]


def infer_language(path: Path) -> str:
    if path.name == "Dockerfile" or path.name.startswith("Dockerfile."):
        return "dockerfile"
    return EXT_TO_LANG.get(path.suffix.lower(), "text")


def infer_role(rel_posix: str, lang: str) -> str:
    name = Path(rel_posix).name.lower()
    parts = [p.lower() for p in Path(rel_posix).parts]

    if name == "skill.md":
        return "skill"
    if "references" in parts and lang == "markdown":
        return "reference"
    if any(p in {"tests", "test", "__tests__", "e2e"} for p in parts) or ".test." in name or ".spec." in name or name.startswith("test_"):
        return "test"
    if "migrations" in parts or lang == "sql":
        return "migration"
    if name in {"skills-manifest.json", "package.json", "cargo.toml", "pyproject.toml", "agents.md", "readme.md", "standards.md", "registry.md"}:
        return "manifest" if name == "skills-manifest.json" else ("doc" if lang == "markdown" else "config")
    if "scripts" in parts or lang in {"shell", "powershell"}:
        return "script"
    if any(p in {"components", "ui", "pages", "screens", "views"} for p in parts) or path_ext_ui(rel_posix):
        return "ui"
    if any(p in {"api", "routes", "controllers", "handlers", "server"} for p in parts):
        return "api"
    if lang in {"yaml", "toml", "json", "dockerfile"} or name.startswith("."):
        return "config"
    if lang == "markdown":
        return "doc"
    return "source"


def path_ext_ui(rel_posix: str) -> bool:
    return rel_posix.lower().endswith((".tsx", ".jsx", ".css", ".scss", ".html"))


def extract_python_metadata(text: str) -> tuple[list[str], list[str]]:
    symbols: list[str] = []
    imports: list[str] = []
    try:
        tree = ast.parse(text)
    except SyntaxError:
        for line in text.splitlines():
            m = re.match(r"^(?:async\s+)?(?:def|class)\s+([A-Za-z_][A-Za-z0-9_]*)", line)
            if m:
                symbols.append(m.group(1))
        return _dedupe_cap(symbols, MAX_SYMBOLS), _dedupe_cap(imports, MAX_IMPORTS)

    for node in tree.body:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            symbols.append(node.name)
        elif isinstance(node, ast.Import):
            for alias in node.names:
                imports.append(alias.name)
        elif isinstance(node, ast.ImportFrom):
            prefix = "." * node.level
            imports.append(f"{prefix}{node.module or ''}".rstrip(".") or ".")
    return _dedupe_cap(symbols, MAX_SYMBOLS), _dedupe_cap(imports, MAX_IMPORTS)


def extract_metadata(text: str, lang: str) -> tuple[list[str], list[str]]:
    if lang == "python":
        return extract_python_metadata(text)

    symbols: list[str] = []
    imports: list[str] = []
    lines = text.splitlines()

    if lang == "json":
        try:
            obj = json.loads(text)
            if isinstance(obj, dict):
                symbols.extend(str(k) for k in obj.keys())
        except json.JSONDecodeError:
            pass
        return _dedupe_cap(symbols, MAX_SYMBOLS), []

    if lang == "markdown":
        in_fence = False
        for line in lines:
            if line.strip().startswith("```"):
                in_fence = not in_fence
                continue
            if in_fence:
                continue
            m = MD_HEADING_RE.match(line)
            if m:
                symbols.append(m.group(2))
        return _dedupe_cap(symbols, MAX_SYMBOLS), []

    for line in lines:
        if lang in {"javascript", "typescript"}:
            m = JS_SYMBOL_RE.match(line) or JS_COMP_RE.match(line)
            if m:
                symbols.append(m.group(1))
            im = JS_IMPORT_RE.match(line)
            if im:
                imports.append(im.group(1) or im.group(2))
        elif lang == "rust":
            m = RUST_SYMBOL_RE.match(line)
            if m:
                symbols.append(m.group(1))
            im = RUST_IMPORT_RE.match(line)
            if im:
                imports.append(im.group(1))
        elif lang == "go":
            m = GO_SYMBOL_RE.match(line)
            if m:
                symbols.append(m.group(1) or m.group(2))
            im = GO_IMPORT_RE.match(line)
            if im:
                imports.append(im.group(1))
        elif lang in {"kotlin", "java"}:
            m = JVM_SYMBOL_RE.match(line)
            if m:
                symbols.append(m.group(1))
            im = JVM_IMPORT_RE.match(line)
            if im:
                imports.append(im.group(1))
        elif lang == "sql":
            m = SQL_SYMBOL_RE.match(line)
            if m:
                symbols.append(m.group(1))
        elif lang == "yaml":
            m = YAML_KEY_RE.match(line)
            if m:
                symbols.append(m.group(1))

    return _dedupe_cap(symbols, MAX_SYMBOLS), _dedupe_cap(imports, MAX_IMPORTS)


def should_skip_dir(dirname: str, out_name: str) -> bool:
    return dirname in SKIP_DIRS or dirname == out_name


def iter_source_files(root: Path, out_dir: Path) -> list[Path]:
    files: list[Path] = []
    out_resolved = out_dir.resolve()
    for dirpath, dirnames, filenames in os.walk(root):
        current = Path(dirpath)
        dirnames[:] = sorted(
            d
            for d in dirnames
            if not should_skip_dir(d, out_dir.name)
            and (current / d).resolve() != out_resolved
        )
        for fname in sorted(filenames):
            if fname in SKIP_FILES:
                continue
            fpath = current / fname
            if fpath.suffix.lower() in BINARY_EXTENSIONS:
                continue
            files.append(fpath)
    return files


def render_context_md(root: Path, files_map: dict[str, dict[str, Any]], stats: dict[str, int]) -> str:
    lines: list[str] = [
        "# Repository Context Briefing",
        "",
        f"- **Root**: `{root.name}`",
        f"- **Indexed files**: {stats['total_files']} (unchanged: {stats['unchanged']}, updated: {stats['updated']}, removed: {stats['removed']})",
        "- **Refresh**: `python3 scripts/build_repomap.py`",
        "",
    ]

    role_counts = Counter(entry["role"] for entry in files_map.values())
    lang_counts = Counter(entry["language"] for entry in files_map.values())
    lines.append("## Footprint")
    lines.append(
        "- **Languages**: "
        + ", ".join(f"`{k}` ({v})" for k, v in lang_counts.most_common(8))
    )
    lines.append(
        "- **Roles**: "
        + ", ".join(f"`{k}` ({v})" for k, v in role_counts.most_common(10))
    )
    lines.append("")

    # Entry points
    entry_candidates = [
        p
        for p in sorted(files_map)
        if Path(p).name in {"AGENTS.md", "README.md", "STANDARDS.md", "REGISTRY.md", "skills-manifest.json", "package.json", "pyproject.toml", "Cargo.toml"}
        and "/" not in p
    ]
    if entry_candidates:
        lines.append("## Entry Points")
        for p in entry_candidates[:12]:
            info = files_map[p]
            lines.append(f"- `{p}` ({info['role']}, {info['lines']}L)")
        lines.append("")

    # Scripts
    scripts = [p for p, info in sorted(files_map.items()) if info["role"] == "script"]
    if scripts:
        lines.append("## Automation Scripts")
        for p in scripts[:15]:
            syms = ", ".join(files_map[p]["symbols"][:5]) or "—"
            lines.append(f"- `{p}` — symbols: {syms}")
        lines.append("")

    # Skills overview if manifest exists
    manifest_path = root / "skills-manifest.json"
    if manifest_path.is_file():
        try:
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            skills = manifest.get("skills", [])
            if isinstance(skills, list) and skills:
                lines.append(f"## Active Skills ({len(skills)})")
                for skill in skills[:20]:
                    name = skill.get("name", "")
                    stage = skill.get("stage", "")
                    role = skill.get("swarm_role", "")
                    lines.append(f"- `{stage}` **`{name}`** (`{role}`) — `{skill.get('path', '')}`")
                lines.append("")
        except (OSError, json.JSONDecodeError):
            pass

    # Key non-doc/non-reference modules (capped to keep CONTEXT.md < 120 lines)
    key_modules = [
        p
        for p, info in sorted(files_map.items())
        if info["role"] in {"api", "ui", "migration", "source", "test"}
    ]
    if key_modules:
        lines.append("## Key Modules")
        remaining = max(0, MAX_CONTEXT_LINES - len(lines) - 4)
        for p in key_modules[:remaining]:
            info = files_map[p]
            syms = ", ".join(info["symbols"][:4]) or "—"
            lines.append(f"- `{p}` ({info['role']}, {info['lines']}L): {syms}")
        if len(key_modules) > remaining:
            lines.append(f"- ... ({len(key_modules) - remaining} more indexed in `.agent-cache/repomap.json`)")
        lines.append("")

    lines.append("## Reading Rule")
    lines.append("- Query `.agent-cache/repomap.json` for exact symbols/imports before opening full source files.")

    return "\n".join(lines[:MAX_CONTEXT_LINES]).rstrip() + "\n"


def build_repomap(root: Path, out_dir: Path) -> int:
    root = root.resolve()
    out_dir = (out_dir if out_dir.is_absolute() else root / out_dir).resolve()
    repomap_path = out_dir / "repomap.json"
    context_path = out_dir / "CONTEXT.md"

    cached_files: dict[str, dict[str, Any]] = {}
    if repomap_path.is_file():
        try:
            existing = json.loads(repomap_path.read_text(encoding="utf-8"))
            if isinstance(existing.get("files"), dict):
                cached_files = existing["files"]
        except (OSError, json.JSONDecodeError):
            cached_files = {}

    new_files: dict[str, dict[str, Any]] = {}
    unchanged = 0
    updated = 0

    for fpath in iter_source_files(root, out_dir):
        rel_posix = fpath.relative_to(root).as_posix()
        try:
            raw = fpath.read_bytes()
        except OSError:
            continue
        if is_binary_bytes(raw):
            continue

        digest = hashlib.sha256(raw).hexdigest()
        prev = cached_files.get(rel_posix)
        if isinstance(prev, dict) and prev.get("sha256") == digest:
            new_files[rel_posix] = prev
            unchanged += 1
            continue

        try:
            text = raw.decode("utf-8")
        except UnicodeDecodeError:
            text = raw.decode("utf-8", errors="replace")

        lang = infer_language(fpath)
        symbols, imports = extract_metadata(text, lang)
        role = infer_role(rel_posix, lang)

        new_files[rel_posix] = {
            "sha256": digest,
            "size_bytes": len(raw),
            "lines": len(text.splitlines()),
            "language": lang,
            "role": role,
            "symbols": symbols,
            "imports": imports,
        }
        updated += 1

    removed = len(set(cached_files) - set(new_files))
    stats = {
        "total_files": len(new_files),
        "unchanged": unchanged,
        "updated": updated,
        "removed": removed,
    }

    payload = {
        "schema_version": SCHEMA_VERSION,
        "generated_at": datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"),
        "root": root.name,
        "stats": stats,
        "files": dict(sorted(new_files.items())),
    }

    out_dir.mkdir(parents=True, exist_ok=True)
    repomap_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    context_md = render_context_md(root, payload["files"], stats)
    context_path.write_text(context_md, encoding="utf-8")

    print(
        f"[REPOMAP] total={stats['total_files']} unchanged={unchanged} "
        f"updated={updated} removed={removed}"
    )
    print(f"[REPOMAP] wrote {repomap_path.relative_to(root).as_posix() if repomap_path.is_relative_to(root) else repomap_path}")
    print(
        f"[REPOMAP] wrote {context_path.relative_to(root).as_posix() if context_path.is_relative_to(root) else context_path} "
        f"({len(context_md.splitlines())} lines)"
    )
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Build incremental SHA-256 repository hashmap and compact CONTEXT.md briefing."
    )
    parser.add_argument("--root", default=".", help="Repository root directory (default: .).")
    parser.add_argument("--out", default=".agent-cache", help="Output cache directory (default: .agent-cache).")
    args = parser.parse_args()
    return build_repomap(Path(args.root), Path(args.out))


if __name__ == "__main__":
    sys.exit(main())
