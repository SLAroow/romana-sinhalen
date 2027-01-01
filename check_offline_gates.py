#!/usr/bin/env python3
"""Offline gates: A2 lessons JSON + hardcoded-color scan.

Adaptation for this repo: UI lives in index.html (no src/ tree). If the
given src dir contains no UI files, scan only the A2CHECK-V9 block of
index.html (new code; legacy CSS out of scope per DESIGN_RULES.md).
Lines tagged 'token-exception' and CSS custom-property definitions
(--token: value) are allowed.
"""
import json
import re
import sys
from pathlib import Path

EXPECTED_IDS = {
    "l1", "l2", "l3", "l4", "l5",
    "r1", "r2", "r3", "r4", "r5",
    "s1", "s2", "s3", "s4", "s5",
    "w1", "w2", "w3", "w4", "w5",
}
ALLOWED_CATEGORIES = {"Listening", "Reading", "Speaking", "Writing"}

HEX_COLOR_RE = re.compile(r"#(?:[0-9a-fA-F]{3}|[0-9a-fA-F]{4}|[0-9a-fA-F]{6}|[0-9a-fA-F]{8})\b")
RGB_RE = re.compile(r"\brgba?\s*\(", re.IGNORECASE)
UI_EXTENSIONS = {".tsx", ".jsx", ".ts", ".js", ".dart", ".css", ".scss", ".html"}
SKIP_DIRS = {"node_modules", ".git", "build", "dist", ".expo", "__pycache__"}


def validate_lessons_json(json_path: Path) -> list[str]:
    errors: list[str] = []
    if not json_path.exists():
        return [f"Missing JSON file: {json_path}"]
    try:
        data = json.loads(json_path.read_text(encoding="utf-8"))
    except Exception as exc:
        return [f"Invalid JSON in {json_path}: {exc}"]
    lessons = data.get("lessons") if isinstance(data, dict) else data
    if not isinstance(lessons, list):
        return ["JSON root or 'lessons' field must be a list."]
    seen_ids: set[str] = set()
    for idx, item in enumerate(lessons):
        if not isinstance(item, dict):
            errors.append(f"Item #{idx} is not an object.")
            continue
        item_id = item.get("id")
        category = item.get("category")
        title = item.get("title") or item.get("label")
        if not isinstance(item_id, str) or not item_id:
            errors.append(f"Item #{idx} missing valid 'id'.")
        else:
            if item_id in seen_ids:
                errors.append(f"Duplicate lesson id: '{item_id}'.")
            seen_ids.add(item_id)
        if category not in ALLOWED_CATEGORIES:
            errors.append(f"Item '{item_id}' has invalid category: '{category}'.")
        if not isinstance(title, str) or not title.strip():
            errors.append(f"Item '{item_id}' missing title/label.")
    missing = sorted(EXPECTED_IDS - seen_ids)
    extra = sorted(seen_ids - EXPECTED_IDS)
    if missing:
        errors.append(f"Missing expected A2 lesson IDs: {', '.join(missing)}")
    if extra:
        errors.append(f"Unexpected lesson IDs: {', '.join(extra)}")
    return errors


def scan_lines(name: str, lines: list[str], offset: int = 0) -> list[str]:
    findings = []
    for i, line in enumerate(lines, start=1):
        stripped = line.strip()
        if stripped.startswith(("//", "/*", "*", "#")):
            continue
        if "token-exception" in line:
            continue
        if re.match(r"--[\w-]+\s*:", stripped):  # token definition
            continue
        if HEX_COLOR_RE.search(line) or RGB_RE.search(line):
            findings.append(f"{name}:{offset + i} -> hardcoded color token violation")
    return findings


def scan_style_violations(src_root: Path) -> list[str]:
    if not src_root.exists():
        return [f"Missing source directory: {src_root}"]
    ui_files = [
        p for p in src_root.rglob("*")
        if p.is_file() and p.suffix.lower() in UI_EXTENSIONS
        and not any(part in SKIP_DIRS for part in p.parts)
    ]
    findings: list[str] = []
    if ui_files:
        for path in ui_files:
            findings += scan_lines(str(path), path.read_text(encoding="utf-8", errors="ignore").splitlines())
        return findings
    # Repo adaptation: no src UI tree; scan A2CHECK block in index.html.
    index = Path(__file__).resolve().parent / "index.html"
    if not index.exists():
        return [f"No UI files in {src_root} and no index.html fallback"]
    text = index.read_text(encoding="utf-8", errors="ignore")
    start = text.find("A2CHECK-V9")
    end = text.find('<style id="QA-V6">', start)
    if start == -1 or end == -1:
        return ["A2CHECK-V9 block not found in index.html"]
    block = text[start:end]
    offset = text[:start].count("\n")
    return scan_lines("index.html(A2CHECK-V9)", block.splitlines(), offset)


def main() -> int:
    json_path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("a2_lessons.json")
    src_root = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("src")
    json_errors = validate_lessons_json(json_path)
    style_findings = scan_style_violations(src_root)
    if json_errors:
        print("JSON VALIDATION FAILED:")
        for err in json_errors:
            print(f"  - {err}")
    if style_findings:
        print("STYLE GATE FAILED:")
        for item in style_findings:
            print(f"  - {item}")
    if json_errors or style_findings:
        return 1
    print(f"OK: {json_path} (20 A2 lessons) and {src_root} passed offline checks.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
