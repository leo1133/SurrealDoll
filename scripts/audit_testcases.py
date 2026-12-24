#!/usr/bin/env python3
"""
Automated Quality Gate (3-Gate Audit) for SurrealDoll UI & API Testcase Markdown files.
Detects bundled/compressed testcases (violating Atomic Test Case rule), header count mismatches,
missing required columns, automation ratio violations, and dynamically verifies UI_controls/ loading
against the screen's Spec JSON.
Usage:
    python3 scripts/audit_testcases.py <file1.md> [file2.md ...]
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
UI_CONTROLS_DIR = ROOT_DIR / "UI_controls"
TEST_SPECS_DIR = ROOT_DIR / "test_specs"

TC_ROW_RE = re.compile(r"^\|\s*`?\[([A-Za-z0-9_\s-]+)\]`?\s*\|")
RANGE_BUNDLING_RE = re.compile(
    r"(?:[A-Z]+-\d{2,3}\.\.(?:[A-Z]+-)?\d{2,3}|Viewpoint\s+\d+-\d+)", re.IGNORECASE
)
MULTI_BOUNDARY_RE = re.compile(
    r"(?:0,\s*-1|-\d+,\s*\d+\.\d+,\s*['\"]?abc|999999.*abc|\?page=-1.*99999.*abc|0B,\s*5MB,\s*>\s*5MB)",
    re.IGNORECASE,
)
MULTI_ERROR_RE = re.compile(r"(\bCMMSG8\b.*\bCMMSG1\b|\bCMMSG1\b.*\bCMMSG10\b|\bCMMSG43\b.*\bCMMSG45\b)")
RANGE_TITLE_RE = re.compile(r"\[\d+\s*[〜~-]\s*\d+\]|\[\d+\]\s*&\s*\[\d+\]")
MULTI_COL_BUNDLING_RE = re.compile(
    r"(?:hiển thị\s+\d+\s+cột|tất cả\s+\d*\s*cột|(?:header|căn lề).*#\d+\s*[〜~]\s*#?\d+)", re.IGNORECASE
)
MULTI_METHOD_RE = re.compile(r"\b(?:POST|PUT|PATCH|DELETE)\s*/\s*(?:POST|PUT|PATCH|DELETE)\b", re.IGNORECASE)
MULTI_SCREEN_RE = re.compile(r"\b[A-Z]{2}\d{3}\s*/\s*[A-Z]{2}\d{3}\s*/\s*[A-Z]{2}\d{3}\b")
UI_CONTROLS_HEADER_RE = re.compile(r"UI\s*Controls\s*Loaded\s*:\s*(.+)$", re.IGNORECASE)
TEST_DATA_SECTION_RE = re.compile(
    r"(?:Test\s*Data\s*&\s*Preconditions|Dữ\s*liệu\s*kiểm\s*thử\s*cần\s*chuẩn\s*bị)",
    re.IGNORECASE,
)
VALID_AUTO_TAGS = ("Auto-UI", "Auto-API", "Auto-Data", "Manual-Only")


def parse_cells(line: str) -> list[str]:
    # Tách cột theo | nhưng không tách dấu \| được escape
    raw_cells = re.split(r"(?<!\\)\|", line.strip().strip("|"))
    parts = [c.replace(r"\|", "|").strip() for c in raw_cells]
    return parts


def discover_ui_control_dirs() -> dict[str, set[str]]:
    """Quét động toàn bộ thư mục con & token từ khóa ngay từ cây UI_controls/ hiện tại."""
    if not UI_CONTROLS_DIR.exists():
        return {}
    dir_tokens: dict[str, set[str]] = {}
    for sub in sorted(UI_CONTROLS_DIR.iterdir()):
        if not sub.is_dir():
            continue
        tokens: set[str] = set()
        # Lấy token từ tên thư mục và tên các file .md bên trong
        for name in [sub.name] + [p.stem for p in sub.glob("*.md")]:
            for tok in re.split(r"[^a-zA-Z0-9]+", name.lower()):
                if len(tok) >= 3 and not tok.isdigit() and tok not in ("control", "controls", "tong", "quan", "file"):
                    tokens.add(tok)
        dir_tokens[sub.name] = tokens
    return dir_tokens


def find_spec_json(tc_path: Path) -> Path | None:
    """Tìm file test_specs/[MÃ]_online.json hoặc [MÃ].json tương ứng với [MÃ]_testcase.md."""
    code = tc_path.name.replace("_testcase.md", "").strip()
    for candidate in (
        TEST_SPECS_DIR / f"{code}_online.json",
        TEST_SPECS_DIR / f"{code}.json",
    ):
        if candidate.exists():
            return candidate
    return None


def audit_dynamic_ui_controls(path: Path, lines: list[str]) -> list[str]:
    """
    Cổng kiểm định nạp động UI_controls/ (2 lớp):
      Lớp 1: Bắt buộc khai báo 'UI Controls Loaded:' trên Header & 100% file phải tồn tại thật trong UI_controls/.
      Lớp 2: Nếu có test_specs/[MÃ]_online.json, đối chiếu động loại control trong Spec với các thư mục UI_controls/ đang có.
    """
    errors: list[str] = []
    loaded_raw: str | None = None
    for line in lines[:25]:
        m = UI_CONTROLS_HEADER_RE.search(line)
        if m:
            loaded_raw = m.group(1).strip()
            break

    if not loaded_raw:
        errors.append(
            "[UI_controls Gate]: Thiếu dòng khai báo 'UI Controls Loaded: ...' ở phần Header (25 dòng đầu) theo Rule 02 Mục 2.1."
        )
        return errors

    declared_files = [
        p.strip().strip("`").removeprefix("UI_controls/")
        for p in re.split(r"[,;·]+", loaded_raw)
        if p.strip().strip("`")
    ]
    if not declared_files:
        errors.append("[UI_controls Gate]: Danh sách 'UI Controls Loaded' đang trống.")
        return errors

    loaded_dirs: set[str] = set()
    for rel in declared_files:
        full = UI_CONTROLS_DIR / rel
        if not full.exists() or not full.is_file():
            errors.append(f"[UI_controls Gate]: File khai báo không tồn tại trong UI_controls/: '{rel}'")
        else:
            if len(Path(rel).parts) >= 2:
                loaded_dirs.add(Path(rel).parts[0])

    # Lớp 2: Đối chiếu động với test_specs/[MÃ]_online.json (nếu có)
    spec_path = find_spec_json(path)
    if spec_path:
        try:
            spec_data = json.loads(spec_path.read_text(encoding="utf-8"))
        except Exception:
            spec_data = None
        if isinstance(spec_data, dict) and isinstance(spec_data.get("items"), list):
            spec_types = {
                str(it.get("type", "")).lower().strip()
                for it in spec_data["items"]
                if isinstance(it, dict) and str(it.get("type", "")).strip() not in ("", "-")
            }
            spec_text = " ".join(
                f"{it.get('value_jp', '')} {it.get('type', '')}"
                for it in spec_data["items"]
                if isinstance(it, dict)
            ).lower()

            # Quét động các thư mục có sẵn trong UI_controls/
            available_dirs = discover_ui_control_dirs()
            # Khớp động nhóm chính dựa trên token từ Spec với cây UI_controls/ thực tế
            spec_signals: set[str] = set()
            for t in spec_types:
                for tok in re.split(r"[^a-zA-Z0-9]+", t):
                    if tok:
                        spec_signals.add(tok)
            if "pulldown" in spec_signals or "select" in spec_signals:
                spec_signals.add("dropdown")
            if "datepicker" in spec_signals:
                spec_signals.add("date")
            if "csv" in spec_text or "export" in spec_text or "download" in spec_text:
                spec_signals.update({"csv", "export", "download"})

            # Kiểm tra các thư mục cốt lõi có token khớp trực tiếp với Spec
            for dname, dtokens in available_dirs.items():
                if dname in loaded_dirs:
                    continue
                # Chỉ yêu cầu nếu có tín hiệu mạnh từ Spec khớp chính xác với nhóm thư mục
                strong_match = False
                if dname == "download_export" and ({"csv", "export", "download"} & spec_signals):
                    strong_match = True
                elif dname == "navigation_control" and ({"pagination", "breadcrumb", "breadcrumbs"} & spec_signals):
                    strong_match = True
                elif dname == "input_control" and ({"input", "textbox", "dropdown", "date", "checkbox", "radio"} & spec_signals):
                    strong_match = True
                elif dname == "action_control" and ("button" in spec_signals):
                    strong_match = True
                elif dname == "display_control" and ({"table", "grid", "card", "badge"} & spec_signals):
                    strong_match = True

                if strong_match:
                    errors.append(
                        f"[UI_controls Dynamic Coverage]: Spec ({spec_path.name}) có control thuộc nhóm '{dname}/' nhưng chưa nạp file nào từ '{dname}/' trong 'UI Controls Loaded'."
                    )

    return errors


def audit_file(path: Path) -> list[str]:
    errors: list[str] = []
    if not path.exists():
        return [f"File not found: {path}"]

    lines = path.read_text(encoding="utf-8").splitlines()
    is_ui = path.name.endswith("_testcase.md")
    is_api = path.name.endswith("_api.md")

    tc_rows: list[tuple[int, str, list[str]]] = []
    for idx, line in enumerate(lines, start=1):
        m = TC_ROW_RE.match(line)
        if m:
            tc_rows.append((idx, m.group(1), parse_cells(line)))

    if not tc_rows:
        errors.append("No testcase rows found matching `| [ID] | ...`")
        return errors

    # 1. Check Dashboard Total Testcases & Dynamic UI_controls Gate for UI
    if is_ui:
        for line in lines[:25]:
            m = re.search(r"\*\*Total Testcases\*\*\s*\|\s*\*\*(\d+)\*\*", line)
            if m:
                declared = int(m.group(1))
                if declared != len(tc_rows):
                    errors.append(
                        f"Dashboard Total Testcases ({declared}) != actual rows ({len(tc_rows)})"
                    )
                break
        errors.extend(audit_dynamic_ui_controls(path, lines))

    # 1b. Check mandatory Test Data & Preconditions Checklist (Ranh giới đỏ số 14)
    if (is_ui or is_api) and not any(TEST_DATA_SECTION_RE.search(line) for line in lines):
        errors.append(
            "[Test Data Gate]: Thiếu mục 'Test Data & Preconditions cần chuẩn bị' theo Ranh giới đỏ số 14 (GEMINI.md)."
        )

    # 2. Check each row for bundling & required columns
    auto_count = 0
    manual_count = 0

    for line_no, tc_id, cells in tc_rows:
        row_text = " | ".join(cells)

        if RANGE_BUNDLING_RE.search(row_text):
            errors.append(f"Line {line_no} [{tc_id}]: Range bundling detected ({RANGE_BUNDLING_RE.search(row_text).group(0)})")

        if MULTI_BOUNDARY_RE.search(row_text):
            errors.append(f"Line {line_no} [{tc_id}]: Multiple boundary values bundled in 1 row")

        if MULTI_ERROR_RE.search(row_text):
            errors.append(f"Line {line_no} [{tc_id}]: Multiple CMMSG error codes bundled in 1 row")

        if is_ui:
            if len(cells) < 8:
                errors.append(f"Line {line_no} [{tc_id}]: Expected 8 columns, got {len(cells)}")
                continue
            title, big_item, feasibility = cells[1], cells[2], cells[7]
            if not title or not big_item:
                errors.append(f"Line {line_no} [{tc_id}]: Blank Title or Big item")
            if RANGE_TITLE_RE.search(title):
                errors.append(f"Line {line_no} [{tc_id}]: Range/Combined Title forbidden ('{RANGE_TITLE_RE.search(title).group(0)}' in Title)")
            if MULTI_COL_BUNDLING_RE.search(big_item):
                errors.append(f"Line {line_no} [{tc_id}]: Multiple table columns bundled in Big item ('{MULTI_COL_BUNDLING_RE.search(big_item).group(0)}')")
            if MULTI_METHOD_RE.search(big_item):
                errors.append(f"Line {line_no} [{tc_id}]: Multiple HTTP methods bundled in Big item ('{MULTI_METHOD_RE.search(big_item).group(0)}')")
            if MULTI_SCREEN_RE.search(big_item):
                errors.append(f"Line {line_no} [{tc_id}]: >= 3 source screens bundled in Big item ('{MULTI_SCREEN_RE.search(big_item).group(0)}')")
            if not any(feasibility.startswith(tag) for tag in VALID_AUTO_TAGS):
                errors.append(f"Line {line_no} [{tc_id}]: Invalid Automation Feasibility '{feasibility}'")
            elif feasibility.startswith("Manual-Only"):
                manual_count += 1
                if "(" not in feasibility:
                    errors.append(f"Line {line_no} [{tc_id}]: Manual-Only missing reason in parentheses")
            else:
                auto_count += 1

        elif is_api:
            if len(cells) < 14:
                errors.append(f"Line {line_no} [{tc_id}]: Expected >= 14 columns (with VP ID & Test Type), got {len(cells)}")
                continue
            vp_id, test_type, r1, r2 = cells[1], cells[10], cells[12], cells[13]
            if not vp_id:
                errors.append(f"Line {line_no} [{tc_id}]: Missing VP ID")
            if test_type not in ("Positive", "Negative", "Boundary", "Security", "Performance"):
                errors.append(f"Line {line_no} [{tc_id}]: Invalid Test Type '{test_type}'")
            if r1 or r2:
                errors.append(f"Line {line_no} [{tc_id}]: R1/R2 must be empty on design handover")

    # 3. Check Automation Feasibility golden ratio (70-85% Auto / 15-30% Manual) & Minimum Depth
    if is_ui and tc_rows:
        # 3a. Anti-fragmented Table Column Titles (>= 5 consecutive 1-row "[x.y] Cột ..." Titles)
        consec_col_titles = 0
        prev_title = ""
        for line_no, tc_id, cells in tc_rows:
            t_cur = cells[1] if len(cells) > 1 else ""
            if re.match(r"^\[\d+\.\d+\]\s*Cột\s+", t_cur) and t_cur != prev_title:
                consec_col_titles += 1
                if consec_col_titles == 5:
                    errors.append(
                        f"[Table Title Grouping Gate] Line {line_no} [{tc_id}]: Phát hiện >= 5 dòng liên tiếp tách Title riêng từng cột ('{t_cur}'). Hãy gom chung về 1 Title cấp Bảng (VD: '[9] Bảng ...') và đưa tên cột vào 'Big item'."
                    )
            else:
                consec_col_titles = 0
            prev_title = t_cur

        if len(tc_rows) < 15:
            errors.append(
                f"[Anti-Scaffolding Violation]: Số lượng ca kiểm thử ({len(tc_rows)} TCs) quá ít, vi phạm Ranh giới đỏ số 7 (tối thiểu >= 15 TCs cho 1 màn hình/tính năng)."
            )
        auto_pct = (auto_count / len(tc_rows)) * 100
        if auto_pct < 65 or auto_pct > 90:
            errors.append(
                f"Automation ratio out of range: {auto_pct:.1f}% Auto ({auto_count}/{len(tc_rows)}). Target ~70-85%."
            )

        # 4. Spec 1:1 Item Coverage Gate (hỗ trợ cả 2D array từ gsheets và dict items)
        spec_path = find_spec_json(path)
        if spec_path:
            try:
                spec_data = json.loads(spec_path.read_text(encoding="utf-8"))
            except Exception:
                spec_data = None
            required_nos: list[str] = []
            if isinstance(spec_data, list) and spec_data and isinstance(spec_data[0], list):
                h_idx = col_no = col_type = None
                for idx, r in enumerate(spec_data):
                    if not isinstance(r, list):
                        continue
                    norm = [str(c).strip().lower() if c is not None else "" for c in r]
                    if "no" in norm and "type" in norm:
                        h_idx, col_no, col_type = idx, norm.index("no"), norm.index("type")
                        break
                if h_idx is not None:
                    for r in spec_data[h_idx + 1:]:
                        if not isinstance(r, list) or len(r) <= max(col_no, col_type):
                            continue
                        no_v = str(r[col_no]).strip() if r[col_no] is not None else ""
                        tp_v = str(r[col_type]).strip().lower() if r[col_type] is not None else ""
                        if re.match(r"^(E\d+|B\d+)$", no_v):
                            break
                        if not no_v or no_v in ("-", "—", "No") or not tp_v or tp_v in ("-", "—"):
                            continue
                        if any(k in tp_v for k in ("button", "textbox", "dropdown", "date", "toggle", "link", "pager", "progress", "tab", "menu", "breadcrumb", "banner", "alert", "pattern", "state")):
                            required_nos.append(no_v)
            if required_nos:
                full_tc_text = "\n".join(lines)
                missing_nos = [
                    n for n in required_nos
                    if f"[{n}]" not in full_tc_text and f"({n})" not in full_tc_text and f"`{n}`" not in full_tc_text
                ]
                cov_pct = ((len(required_nos) - len(missing_nos)) / len(required_nos)) * 100
                if cov_pct < 85.0:
                    sample = ", ".join(missing_nos[:15])
                    more = f" (+{len(missing_nos) - 15} more)" if len(missing_nos) > 15 else ""
                    errors.append(
                        f"[Spec 1:1 Coverage Gate]: Độ phủ control Spec mới đạt {cov_pct:.1f}% ({len(required_nos) - len(missing_nos)}/{len(required_nos)}). Thiếu: {sample}{more}"
                    )

    return errors


def main() -> int:
    if len(sys.argv) < 2:
        print("Usage: python3 scripts/audit_testcases.py <file1.md> [file2.md ...]")
        return 2

    all_passed = True
    for arg in sys.argv[1:]:
        p = Path(arg)
        errs = audit_file(p)
        if errs:
            all_passed = False
            print(f"[FAIL] {p} ({len(errs)} issues):")
            for e in errs:
                print(f"  - {e}")
        else:
            lines = p.read_text(encoding="utf-8").splitlines()
            cnt = sum(1 for l in lines if TC_ROW_RE.match(l))
            print(f"[PASS] {p} ({cnt} atomic testcases, 0 violations)")

    return 0 if all_passed else 1


if __name__ == "__main__":
    sys.exit(main())
