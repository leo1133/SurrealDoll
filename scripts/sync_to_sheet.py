#!/usr/bin/env python3
"""
SYNC TO SHEET WITH AUTOMATED QUALITY GATES (scripts/sync_to_sheet.py)
Cổng kiểm duyệt tự động ngăn chặn hoàn toàn việc:
1. Gán trùng ảnh giữa các testcase (Zero Duplication Gate).
2. Ảnh không tồn tại hoặc rỗng (File Integrity Gate).
3. Ghi đè vào các ca Mobile App bị loại trừ (Blacklist Gate).
4. Tính toán sai offset dòng (Auto-Discovery Row Mapping Gate).
"""

import os
import re
import sys
import json
import hashlib
import tempfile
import subprocess
import argparse
from datetime import datetime

# Nạp động cấu hình từ TEST_CONFIG.md
sys.path.append(os.path.abspath(os.path.dirname(__file__)))
from config_loader import load_global_config

GLOBAL_CFG = load_global_config()
VALID_RESULTS = {"Pass", "Fail", "Blocked", "Impact"}


def resolve_spreadsheet_id(sheet_name, portal="auto"):
    """Chọn Spreadsheet ID theo portal (auto: đầu B -> Agency, còn lại -> Admin)."""
    p = portal.lower()
    if p == "agency":
        return GLOBAL_CFG["agency_spreadsheet_id"]
    if p == "admin":
        return GLOBAL_CFG["admin_spreadsheet_id"]
    if sheet_name.strip().upper().startswith("B"):
        return GLOBAL_CFG["agency_spreadsheet_id"]
    return GLOBAL_CFG["admin_spreadsheet_id"]


def calculate_file_hash(filepath):
    hasher = hashlib.sha256()
    with open(filepath, 'rb') as f:
        while chunk := f.read(8192):
            hasher.update(chunk)
    return hasher.hexdigest()


def run_quality_gate(sheet_name, execution_data, skip_patterns=None):
    print(f"\n==========================================")
    print(f"🔒 RUNNING QUALITY GATE FOR: {sheet_name}")
    print(f"==========================================")

    if skip_patterns is None:
        skip_patterns = ['Mobile App', 'trên Mobile App']

    used_evidence_paths = {}
    used_hashes = {}
    errors = []

    for item in execution_data:
        tc_id = item.get('tc_id', '').strip()
        result = item.get('result', '').strip()
        evidence_path = item.get('evidence_path', '').strip()
        note = item.get('note', '').strip()

        # Check skip blacklist (explicit flag or Mobile App-only patterns)
        is_skip = bool(item.get('blacklist')) or any(
            re.search(re.escape(pattern), tc_id, re.IGNORECASE)
            or re.search(re.escape(pattern), item.get('title', ''), re.IGNORECASE)
            for pattern in skip_patterns
        )
        if is_skip:
            if result or evidence_path:
                errors.append(f"Gate Blacklist Violation: TC {tc_id} belongs to Mobile App and MUST remain blank!")
            continue

        if not result:
            continue

        if result not in VALID_RESULTS:
            errors.append(f"Gate Enum Violation: TC {tc_id} has invalid result '{result}' (allowed: {sorted(VALID_RESULTS)})")
            continue

        if result == 'Blocked' and not note:
            errors.append(f"Gate Blocker Violation: TC {tc_id} is Blocked without a technical reason in 'note'!")

        if result in ('Pass', 'Fail') and not evidence_path:
            errors.append(f"Gate Evidence Violation: TC {tc_id} ({result}) is missing mandatory 'evidence_path'!")
            continue

        if not evidence_path:
            continue

        # 1. Check path collision (Zero Duplication)
        if evidence_path in used_evidence_paths:
            errors.append(f"Gate 1 Failed (Duplicate Path): TC {tc_id} reuses evidence of {used_evidence_paths[evidence_path]} -> {evidence_path}")
        else:
            used_evidence_paths[evidence_path] = tc_id

        # 2. Check file existence
        if not os.path.exists(evidence_path):
            errors.append(f"Gate 2 Failed (File Missing): TC {tc_id} file not found: {evidence_path}")
            continue

        # 3. Check file size
        size = os.path.getsize(evidence_path)
        if size < 10240:  # < 10KB
            errors.append(f"Gate 2 Failed (File Too Small/Empty): TC {tc_id} file size is only {size} bytes: {evidence_path}")

        # 4. Check file hash collision (Anti-Shortcut Zero Identical Images)
        f_hash = calculate_file_hash(evidence_path)
        if f_hash in used_hashes:
            errors.append(f"Gate 4 Failed (Duplicate Image Content): TC {tc_id} has identical SHA256 image as {used_hashes[f_hash]}")
        else:
            used_hashes[f_hash] = tc_id

    if errors:
        print("\n❌ QUALITY GATE REJECTED! Found violations:")
        for err in errors:
            print(f"  • {err}")
        print("\n🚫 ABORTING SYNC TO GOOGLE SHEET. Fix all violations before retrying.\n")
        sys.exit(1)

    print(f"✅ 100% Quality Gates Passed! ({len(used_evidence_paths)} unique atomic evidence files verified)")


def sync_to_sheet(sheet_name, execution_data, dry_run=False, portal="auto", round_num=1):
    spreadsheet_id = resolve_spreadsheet_id(sheet_name, portal)
    start_col, end_col = ("H", "L") if round_num == 1 else ("M", "Q")

    env = os.environ.copy()
    env['HOME'] = GLOBAL_CFG["home_dir"]
    env['AGY_ACCOUNT'] = GLOBAL_CFG["agy_account"]

    print(f"\n📡 Querying Google Sheet '{sheet_name}' ({spreadsheet_id}, Round {round_num} {start_col}:{end_col}) for exact row mapping...")
    cmd = ['gsheets', 'readonly', 'read', spreadsheet_id, f'{sheet_name}!A1:A300', '--json']
    res = subprocess.run(cmd, env=env, capture_output=True, text=True)
    if res.returncode != 0:
        print("Error reading Google Sheet:", res.stderr)
        sys.exit(1)

    sheet_rows = json.loads(res.stdout)
    mapping = {}
    for idx, row in enumerate(sheet_rows, start=1):
        if not row or len(row) == 0:
            continue
        first_col = str(row[0]).strip()
        # Nhận diện mọi dòng bắt đầu bằng mã testcase [MÃ-X]
        if first_col.startswith('[') and ('-' in first_col or ']' in first_col):
            clean_id = first_col.replace('[', '').replace(']', '').strip()
            mapping[clean_id] = idx
            mapping[first_col] = idx

    print(f"Found {len(mapping)} testcase row mappings on Sheet '{sheet_name}'.")

    # Build row writes
    updates_by_row = {}
    current_date = datetime.now().strftime("%d/%m/%Y")
    for item in execution_data:
        tc_id = item.get('tc_id', '').strip()
        clean_id = tc_id.replace('[', '').replace(']', '').strip()
        row_num = mapping.get(clean_id) or mapping.get(tc_id)
        if not row_num:
            print(f"⚠️ Warning: Could not find row for {tc_id} on Sheet '{sheet_name}'")
            continue

        result = item.get('result', '').strip()
        bug_id = item.get('bug_id', '').strip()
        note = item.get('note', '').strip()
        ev_path = item.get('evidence_path', '').strip()

        if not result:
            if item.get('clear_existing'):
                updates_by_row[row_num] = ["", "", "", "", note]
            continue

        tester = item.get('tester', '').strip() or GLOBAL_CFG["creator"]
        date_str = item.get('test_date', '').strip() or current_date
        if not note and ev_path:
            note = ev_path
        elif note and ev_path and ev_path not in note:
            note = f"{note} | {ev_path}"

        updates_by_row[row_num] = [result, bug_id, tester, date_str, note]

    if dry_run:
        print(f"DRY RUN: Prepared {len(updates_by_row)} batch updates for {start_col}:{end_col}. No changes written.")
        return

    batch_ops = [
        {
            "op": "write",
            "range": f"{sheet_name}!{start_col}{row_num}:{end_col}{row_num}",
            "data": [updates_by_row[row_num]]
        }
        for row_num in sorted(updates_by_row.keys())
    ]

    if not batch_ops:
        print(f"ℹ️ No rows to update on '{sheet_name}'.")
        return

    print(f"Writing {len(batch_ops)} rows to '{sheet_name}' via gsheets mutate batch...")
    with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False, encoding='utf-8') as tf:
        json.dump(batch_ops, tf, ensure_ascii=False, indent=2)
        batch_path = tf.name

    try:
        cmd_w = ['gsheets', 'mutate', 'batch', spreadsheet_id, '-f', batch_path]
        res_w = subprocess.run(cmd_w, env=env, capture_output=True, text=True)
        if res_w.returncode != 0:
            print(f"❌ Error running batch write: {res_w.stderr or res_w.stdout}")
            sys.exit(1)
    finally:
        if os.path.exists(batch_path):
            os.remove(batch_path)

    print(f"🎉 Successfully synchronized {len(batch_ops)} test results to '{sheet_name}'!")


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description="Sync Test Results to Google Sheet with Quality Gates")
    parser.add_argument('--sheet', required=True, help="Sheet name (e.g. BX100, BY100, BY300, AP213)")
    parser.add_argument('--input', required=True, help="Path to JSON file containing execution results")
    parser.add_argument('--portal', default='auto', choices=['auto', 'admin', 'agency'], help="Target spreadsheet portal")
    parser.add_argument('--round', type=int, default=1, choices=[1, 2], help="Test round column block (1=H:L, 2=M:Q)")
    parser.add_argument('--dry-run', action='store_true', help="Check gates without writing to sheet")
    args = parser.parse_args()

    with open(args.input, 'r', encoding='utf-8') as f:
        data = json.load(f)

    run_quality_gate(args.sheet, data)
    sync_to_sheet(args.sheet, data, dry_run=args.dry_run, portal=args.portal, round_num=args.round)
