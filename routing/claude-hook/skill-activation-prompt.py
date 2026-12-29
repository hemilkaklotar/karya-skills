#!/usr/bin/env python3
"""Claude Code UserPromptSubmit hook for karya-skills auto-activation.

Zero external dependencies (Python 3 standard library only).
Reads Claude Code hook JSON from stdin (or --prompt for CLI testing), scores
matching rules in skill-rules.json, and prints a concise reminder naming the
exact Skill tool invocation(s) to trigger before responding.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

DEFAULT_RULES_PATH = Path(__file__).resolve().parent / "skill-rules.json"


def load_rules(rules_path: Path) -> dict[str, Any]:
    return json.loads(rules_path.read_text(encoding="utf-8"))


def _matches_any(patterns: list[str], text: str) -> list[str]:
    hits: list[str] = []
    for pat in patterns:
        if re.search(pat, text, re.IGNORECASE):
            hits.append(pat)
    return hits


CLAUSE_SPLIT_RE = re.compile(
    r"(?:;\s+|:\s+|\?\s+|\s+—\s+|\s*,?\s+\band then\b\s+|\s*,?\s+\band also\b\s+|\s*,\s+\bthen\b\s+|\s+\bthen\b\s+|\s*,\s+(?=(?:implement|design|style|run|deploy|audit|refactor|fix|optimize|draft|add)\b)|\s+\band\s+(?=(?:design|implement|style|run|deploy|audit|refactor|optimize|draft|check if)\b))",
    re.IGNORECASE,
)


def _score_rule(rule: dict[str, Any], text: str) -> tuple[int, list[str]]:
    excludes = rule.get("exclude_patterns", [])
    if excludes and _matches_any(excludes, text):
        return 0, []

    score = 0
    reasons: list[str] = []

    strong_hits = _matches_any(rule.get("strong_patterns", []), text)
    if strong_hits:
        score += 3 * len(strong_hits)
        reasons.extend(strong_hits[:2])

    pat_hits = _matches_any(rule.get("patterns", []), text)
    if pat_hits:
        score += 2 * len(pat_hits)
        reasons.extend(pat_hits[:2])

    low = text.lower()
    for kw in rule.get("keywords", []):
        kw_low = str(kw).lower()
        if kw_low and re.search(r"(?<![a-z0-9_])" + re.escape(kw_low) + r"(?![a-z0-9_])", low):
            score += 1
            reasons.append(kw_low)

    return score, reasons


def match_skills(prompt: str, rules_data: dict[str, Any]) -> list[dict[str, Any]]:
    """Return matched skills sorted by descending score across full prompt and clauses."""
    cleaned = prompt.strip()
    if not cleaned:
        return []

    max_results = int(rules_data.get("max_suggestions", 5))
    global_excludes = rules_data.get("global_exclude_patterns", [])
    if global_excludes and _matches_any(global_excludes, cleaned):
        return []

    # Score full prompt and independent clauses so multi-phase requests trigger every relevant skill
    clauses = [c.strip() for c in CLAUSE_SPLIT_RE.split(cleaned) if c.strip()]
    spans = [cleaned] + (clauses if len(clauses) > 1 else [])

    matches: list[dict[str, Any]] = []
    for rule in rules_data.get("skills", []):
        name = str(rule.get("name", "")).strip()
        if not name:
            continue

        best_score = 0
        best_reasons: list[str] = []
        for span in spans:
            span_score, span_reasons = _score_rule(rule, span)
            if span_score > best_score:
                best_score = span_score
                best_reasons = span_reasons

        min_score = int(rule.get("min_score", 2))
        if best_score >= min_score:
            matches.append(
                {
                    "name": name,
                    "score": best_score,
                    "priority": int(rule.get("priority", 50)),
                    "stage": rule.get("stage", ""),
                    "reasons": best_reasons[:3],
                }
            )

    matches.sort(key=lambda item: (-item["score"], item["priority"], item["name"]))
    return matches[:max_results]


def format_reminder(matches: list[dict[str, Any]]) -> str:
    if not matches:
        return ""
    names = ", ".join(m["name"] for m in matches)
    lines = [
        "karya-skills auto-router matched this prompt:",
        f"Invoke matching skill(s) via the Skill tool BEFORE planning or editing: {names}.",
    ]
    if len(matches) > 1:
        ordered = sorted(matches, key=lambda m: (m["stage"], m["name"]))
        chain = " -> ".join(m["name"] for m in ordered)
        lines.append(f"Suggested phase order: {chain}.")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Match a user prompt against karya-skills rules for Claude Code UserPromptSubmit."
    )
    parser.add_argument(
        "--rules",
        default=str(DEFAULT_RULES_PATH),
        help="Path to skill-rules.json (default: sibling skill-rules.json).",
    )
    parser.add_argument(
        "--prompt",
        default=None,
        help="Optional prompt string for CLI testing (otherwise reads hook JSON from stdin).",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Print structured JSON matches instead of plain-text reminder.",
    )
    args = parser.parse_args()

    rules_path = Path(args.rules)
    if not rules_path.is_file():
        print(f"[ERROR] Rules file not found: {rules_path}", file=sys.stderr)
        return 1

    rules_data = load_rules(rules_path)
    if args.prompt is not None:
        prompt = args.prompt
    else:
        raw_stdin = sys.stdin.read().strip()
        if not raw_stdin:
            return 0
        try:
            payload = json.loads(raw_stdin)
            prompt = str(payload.get("prompt", ""))
        except json.JSONDecodeError:
            prompt = raw_stdin

    matches = match_skills(prompt, rules_data)
    if args.json:
        print(json.dumps({"prompt": prompt, "matches": matches}, indent=2))
        return 0

    reminder = format_reminder(matches)
    if reminder:
        print(reminder)
    return 0


if __name__ == "__main__":
    sys.exit(main())
