#!/usr/bin/env python3
"""Trigger evaluation runner for karya-skills auto-activation.

Zero external dependencies (Python 3 standard library only).
Modes:
  --mode rules   Deterministic offline evaluation against routing/claude-hook/skill-rules.json
  --mode claude  Optional live test invoking `claude -p "<prompt>" --output-format stream-json --verbose`
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any

ROOT_DIR = Path(__file__).resolve().parent.parent
DEFAULT_EVALS = ROOT_DIR / "evals" / "trigger-tests.json"
DEFAULT_RULES = ROOT_DIR / "routing" / "claude-hook" / "skill-rules.json"
HOOK_SCRIPT = ROOT_DIR / "routing" / "claude-hook" / "skill-activation-prompt.py"


def load_hook_module(script_path: Path) -> Any:
    spec = importlib.util.spec_from_file_location("skill_activation_prompt", script_path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Could not load hook module from {script_path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def evaluate_rules_mode(
    evals_path: Path,
    rules_path: Path,
    min_precision: float,
    min_recall: float,
    as_json: bool,
) -> int:
    data = json.loads(evals_path.read_text(encoding="utf-8"))
    tests = data.get("tests", [])
    hook = load_hook_module(HOOK_SCRIPT)
    rules_data = hook.load_rules(rules_path)

    tp = 0
    fp = 0
    fn = 0
    exact_passes = 0
    failures: list[dict[str, Any]] = []

    for case in tests:
        cid = case["id"]
        kind = case.get("kind", "positive")
        prompt = case["prompt"]
        expected = set(case.get("expected", []))
        forbidden = set(case.get("forbidden", []))

        matches = hook.match_skills(prompt, rules_data)
        predicted = {m["name"] for m in matches}

        missing = sorted(expected - predicted)
        bad_forbidden = sorted(forbidden & predicted)
        extra_unexpected = sorted(predicted - expected) if kind == "positive" else []

        # Count global precision/recall across expected positive & negative/forbidden assertions
        case_tp = len(expected & predicted)
        case_fn = len(missing)
        case_fp = len(bad_forbidden)
        tp += case_tp
        fn += case_fn
        fp += case_fp

        passed = (not missing) and (not bad_forbidden)
        if passed:
            exact_passes += 1
        else:
            failures.append(
                {
                    "id": cid,
                    "kind": kind,
                    "prompt": prompt,
                    "expected": sorted(expected),
                    "forbidden": sorted(forbidden),
                    "predicted": sorted(predicted),
                    "missing": missing,
                    "forbidden_hit": bad_forbidden,
                    "extra": extra_unexpected,
                }
            )

    precision = tp / (tp + fp) if (tp + fp) else 1.0
    recall = tp / (tp + fn) if (tp + fn) else 1.0
    f1 = (2 * precision * recall / (precision + recall)) if (precision + recall) else 0.0
    total = len(tests)
    ok = precision >= min_precision and recall >= min_recall and len(failures) == 0

    summary = {
        "mode": "rules",
        "total_prompts": total,
        "passed_prompts": exact_passes,
        "failed_prompts": len(failures),
        "tp": tp,
        "fp": fp,
        "fn": fn,
        "precision": round(precision, 4),
        "recall": round(recall, 4),
        "f1": round(f1, 4),
        "failures": failures,
    }

    if as_json:
        print(json.dumps(summary, indent=2))
        return 0 if ok else 1

    print(
        f"[EVAL rules] prompts={exact_passes}/{total} "
        f"precision={precision * 100:.2f}% recall={recall * 100:.2f}% f1={f1 * 100:.2f}% "
        f"(TP={tp} FP={fp} FN={fn})"
    )
    for fail in failures:
        print(
            f"[FAIL] {fail['id']} ({fail['kind']}): predicted={fail['predicted']} "
            f"missing={fail['missing']} forbidden_hit={fail['forbidden_hit']}"
        )
        print(f"       prompt: {fail['prompt']}")

    if ok:
        print("RESULT: PASS")
        return 0
    print(f"RESULT: FAIL ({len(failures)} prompt(s) failed)")
    return 1


def _extract_claude_skill_calls(stream_output: str) -> set[str]:
    called: set[str] = set()
    for line in stream_output.splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            evt = json.loads(line)
        except json.JSONDecodeError:
            continue
        content = evt.get("message", {}).get("content", [])
        if not isinstance(content, list):
            continue
        for block in content:
            if isinstance(block, dict) and block.get("type") == "tool_use" and block.get("name") == "Skill":
                inp = block.get("input", {})
                if isinstance(inp, dict) and inp.get("skill"):
                    called.add(str(inp["skill"]).strip())
    return called


def evaluate_claude_mode(evals_path: Path, limit: int | None, timeout_sec: int, as_json: bool) -> int:
    claude_bin = shutil.which("claude")
    if not claude_bin:
        print(
            "[ERROR] 'claude' CLI not found on PATH. Install Claude Code CLI or run with --mode rules.",
            file=sys.stderr,
        )
        return 1

    data = json.loads(evals_path.read_text(encoding="utf-8"))
    tests = data.get("tests", [])
    if limit is not None and limit > 0:
        tests = tests[:limit]

    passed = 0
    failures: list[dict[str, Any]] = []

    for case in tests:
        prompt = case["prompt"]
        expected = set(case.get("expected", []))
        forbidden = set(case.get("forbidden", []))
        proc = subprocess.run(
            [claude_bin, "-p", prompt, "--output-format", "stream-json", "--verbose"],
            capture_output=True,
            text=True,
            timeout=timeout_sec,
            check=False,
        )
        called = _extract_claude_skill_calls(proc.stdout)
        missing = sorted(expected - called)
        bad_forbidden = sorted(forbidden & called)
        if proc.returncode == 0 and not missing and not bad_forbidden:
            passed += 1
        else:
            failures.append(
                {
                    "id": case["id"],
                    "returncode": proc.returncode,
                    "called": sorted(called),
                    "missing": missing,
                    "forbidden_hit": bad_forbidden,
                }
            )

    summary = {
        "mode": "claude",
        "total_prompts": len(tests),
        "passed_prompts": passed,
        "failed_prompts": len(failures),
        "failures": failures,
    }
    if as_json:
        print(json.dumps(summary, indent=2))
    else:
        print(f"[EVAL claude] prompts={passed}/{len(tests)}")
        for f in failures:
            print(f"[FAIL] {f['id']}: called={f['called']} missing={f['missing']} forbidden_hit={f['forbidden_hit']}")
    return 0 if not failures else 1


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Run trigger evaluations for karya-skills routing rules or live Claude Code."
    )
    parser.add_argument(
        "--mode",
        choices=("rules", "claude"),
        default="rules",
        help="Evaluation mode: 'rules' (offline deterministic) or 'claude' (live CLI).",
    )
    parser.add_argument("--evals", default=str(DEFAULT_EVALS), help="Path to trigger-tests.json.")
    parser.add_argument("--rules", default=str(DEFAULT_RULES), help="Path to skill-rules.json (rules mode).")
    parser.add_argument("--min-precision", type=float, default=0.95, help="Minimum precision threshold (default: 0.95).")
    parser.add_argument("--min-recall", type=float, default=0.95, help="Minimum recall threshold (default: 0.95).")
    parser.add_argument("--limit", type=int, default=None, help="Limit prompts executed in --mode claude.")
    parser.add_argument("--timeout", type=int, default=90, help="Per-prompt timeout seconds in --mode claude.")
    parser.add_argument("--json", action="store_true", help="Output JSON summary.")
    args = parser.parse_args()

    evals_path = Path(args.evals)
    if not evals_path.is_file():
        print(f"[ERROR] Evals file not found: {evals_path}", file=sys.stderr)
        return 1

    if args.mode == "rules":
        rules_path = Path(args.rules)
        if not rules_path.is_file():
            print(f"[ERROR] Rules file not found: {rules_path}", file=sys.stderr)
            return 1
        return evaluate_rules_mode(evals_path, rules_path, args.min_precision, args.min_recall, args.json)

    return evaluate_claude_mode(evals_path, args.limit, args.timeout, args.json)


if __name__ == "__main__":
    sys.exit(main())
