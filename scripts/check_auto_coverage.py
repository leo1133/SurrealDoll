#!/usr/bin/env python3
"""
Guardrail #7 — Automated Coverage Gate (Anti-Scaffolding >= 80% Enforcement)
Usage:
    python3 scripts/check_auto_coverage.py <SCREEN_CODE> [--min-coverage 80]

Exit codes:
    0 -> PASS (runtime tests / eligible auto TCs >= min_coverage)
    1 -> FAIL (below threshold or missing files)
"""

from __future__ import annotations

import argparse
import pathlib
import re
import sys


def count_ui_auto_tcs(ui_file: pathlib.Path) -> tuple[int, int, int]:
    if not ui_file.exists():
        return 0, 0, 0
    lines = ui_file.read_text(encoding="utf-8").splitlines()
    tc_rows = [l for l in lines if re.match(r"^\|\s*`\[[A-Z0-9]+-\d+\]`", l)]
    manual = sum(1 for l in tc_rows if "Manual-Only" in l)
    auto = sum(1 for l in tc_rows if any(t in l for t in ("Auto-UI", "Auto-API", "Auto-Data")))
    return len(tc_rows), auto, manual


def count_api_tcs(api_file: pathlib.Path) -> int:
    if not api_file.exists():
        return 0
    lines = api_file.read_text(encoding="utf-8").splitlines()
    tc_rows = [l for l in lines if re.match(r"^\|\s*`\[[A-Z0-9]+-API-\d+\]`", l)]
    return len(tc_rows)


def extract_data_array_lengths(data_dir: pathlib.Path) -> dict[str, int]:
    """Extract lengths of exported/object arrays in data/*.js or *.ts for DDT counting."""
    lengths: dict[str, int] = {}
    if not data_dir.exists():
        return lengths

    for f in list(data_dir.glob("*.js")) + list(data_dir.glob("*.ts")):
        content = f.read_text(encoding="utf-8")
        # Match property: [ ... ] (supports multi-line arrays of objects or strings)
        for m in re.finditer(r"(\w+)\s*:\s*\[(.*?)\n\s*\]", content, re.DOTALL):
            name, body = m.group(1), m.group(2)
            # Count object elements `{ ... }` or string elements `"..."`
            obj_count = len(re.findall(r"^\s*\{", body, re.MULTILINE))
            if obj_count > 0:
                lengths[name] = obj_count
            else:
                str_count = len(re.findall(r'"[^"]+"|\'[^\']+\'', body))
                if str_count > 0:
                    lengths[name] = str_count
    return lengths


def count_spec_runtime_tests(spec_file: pathlib.Path, array_lengths: dict[str, int]) -> int:
    content = spec_file.read_text(encoding="utf-8")
    lines = content.splitlines()

    total = 0
    in_loop_multiplier = 1
    brace_depth = 0
    loop_start_depth = None

    for line in lines:
        # Detect `for (const ... of ...<arrayName>) {`
        loop_match = re.search(r"for\s*\(\s*(?:const|let)\s+.*?\s+of\s+[\w.]+\.(\w+)\s*\)", line)
        if loop_match and loop_start_depth is None:
            arr_name = loop_match.group(1)
            in_loop_multiplier = array_lengths.get(arr_name, 1)
            loop_start_depth = brace_depth

        if re.search(r"\btest\s*\(", line):
            total += in_loop_multiplier

        brace_depth += line.count("{") - line.count("}")
        if loop_start_depth is not None and brace_depth <= loop_start_depth:
            loop_start_depth = None
            in_loop_multiplier = 1

    return total


def run_zero_hardcode_audit(scan_dirs: list[pathlib.Path], pages_dir: pathlib.Path | None) -> list[str]:
    """Guardrail #9 — Zero-Hardcode Audit (HTTP status, credentials, dates, raw selectors)."""
    violations: list[str] = []
    status_pat = re.compile(
        r"(?:\.status\(\)\s*(?:===?|!==?)|\)\.toBe\()\s*(200|201|204|304|400|401|403|404|405|406|409|415|422|429|500)\b"
    )
    cred_pat = re.compile(r"!Ch4ng3Th1s|admin@admin\.com")
    date_pat = re.compile(r'["\']202\d[-/]\d{2}[-/]\d{2}')
    raw_sel_pat = re.compile(r'\.locator\(\s*["\'`][^"\'`]+["\'`]\s*\)')

    for d in scan_dirs:
        if not d.exists():
            continue
        for f in sorted(list(d.rglob("*.js")) + list(d.rglob("*.ts"))):
            for i, line in enumerate(f.read_text(encoding="utf-8", errors="ignore").splitlines(), 1):
                s = line.strip()
                if s.startswith("//") or s.startswith("*"):
                    continue
                if status_pat.search(line):
                    violations.append(f"[HARDCODE-STATUS] {f.name}:{i} -> {s[:80]}")
                if cred_pat.search(line):
                    violations.append(f"[HARDCODE-CRED]   {f.name}:{i} -> {s[:80]}")
                if date_pat.search(line) and "tests" in f.parts:
                    violations.append(f"[HARDCODE-DATE]   {f.name}:{i} -> {s[:80]}")

    if pages_dir and pages_dir.exists():
        for f in sorted(list(pages_dir.glob("*.js")) + list(pages_dir.glob("*.ts"))):
            for i, line in enumerate(f.read_text(encoding="utf-8", errors="ignore").splitlines(), 1):
                s = line.strip()
                if s.startswith("//") or s.startswith("*"):
                    continue
                if raw_sel_pat.search(line):
                    violations.append(f"[RAW-SELECTOR]    {f.name}:{i} -> {s[:80]}")

    return violations


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify Automation Coverage >= 80% & Zero-Hardcode (Guardrail #7 & #9)")
    parser.add_argument("screen", help="Screen code, e.g. AS100")
    parser.add_argument("--min-coverage", type=float, default=80.0, help="Minimum coverage percentage (default: 80.0)")
    parser.add_argument("--project-dir", help="Optional external Playwright repo path (e.g. /Users/ngaphuong/projects/live2d)")
    args = parser.parse_args()

    root = pathlib.Path(__file__).resolve().parent.parent
    screen = args.screen.upper()
    screen_lower = screen.lower()

    ui_file = root / "testcase_ui" / f"{screen}_testcase.md"
    api_file = root / "testcase_api" / f"{screen}_api.md"

    if args.project_dir:
        proj = pathlib.Path(args.project_dir)
        tests_dir = proj / "tests"
        data_dir = proj / "src" / "test-data"
        pages_dir = proj / "src" / "pages"
        spec_files = sorted(tests_dir.rglob(f"{screen_lower}.*.spec.js")) + sorted(tests_dir.rglob(f"{screen_lower}.*.spec.ts"))
        audit_dirs = [proj / "tests", proj / "src"]
    else:
        auto_dir = root / "automation" / screen
        tests_dir = auto_dir / "tests"
        data_dir = auto_dir / "data"
        pages_dir = auto_dir / "pages"
        spec_files = sorted(list(tests_dir.glob("*.spec.js")) + list(tests_dir.glob("*.spec.ts"))) if tests_dir.exists() else []
        audit_dirs = [tests_dir, pages_dir]

    ui_total, ui_auto, ui_manual = count_ui_auto_tcs(ui_file)
    api_total = count_api_tcs(api_file)
    target_auto = ui_auto + api_total

    if target_auto == 0:
        print(f"[ERROR] No eligible Auto testcases found for {screen}.")
        return 1

    if not spec_files:
        print(f"[ERROR] No spec files found for {screen} in {tests_dir}")
        return 1

    array_lengths = extract_data_array_lengths(data_dir)

    total_runtime = 0
    print(f"=== AUTOMATION QUALITY GATE (COVERAGE + ZERO-HARDCODE): {screen} ===")
    print(f"UI Spec  : {ui_total} total ({ui_auto} Auto, {ui_manual} Manual-Only)")
    print(f"API Spec : {api_total} Auto-API")
    print(f"Target   : {target_auto} eligible Auto TCs (Min {args.min_coverage:.1f}% = {int(-(-target_auto * args.min_coverage // 100))} tests)")
    print("--- Spec Breakdown ---")
    for sf in spec_files:
        cnt = count_spec_runtime_tests(sf, array_lengths)
        total_runtime += cnt
        print(f"  {sf.name}: {cnt} runtime tests")

    coverage = (total_runtime / target_auto) * 100.0
    print("----------------------")
    print(f"Total Runtime Tests : {total_runtime} / {target_auto} ({coverage:.1f}%)")

    cov_ok = coverage >= args.min_coverage
    if cov_ok:
        print(f"[PASS] Coverage {coverage:.1f}% >= {args.min_coverage:.1f}% (Guardrail #7 satisfied)")
    else:
        missing = int(-(-target_auto * args.min_coverage // 100)) - total_runtime
        print(f"[FAIL] Coverage {coverage:.1f}% < {args.min_coverage:.1f}% (Missing at least {missing} runtime tests)")

    violations = run_zero_hardcode_audit(audit_dirs, pages_dir)
    if not violations:
        print("[PASS] Zero-Hardcode Audit: 0 violations (Guardrail #9 satisfied)")
    else:
        print(f"[FAIL] Zero-Hardcode Audit: {len(violations)} violation(s) found:")
        for v in violations[:20]:
            print(f"  {v}")

    return 0 if (cov_ok and not violations) else 1


if __name__ == "__main__":
    sys.exit(main())
