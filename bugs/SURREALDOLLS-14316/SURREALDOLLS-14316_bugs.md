# Báo Cáo Xác Thực Bug (STG Verify Report) — SURREALDOLLS-14316

## 1. Thông tin chung
- **Ticket:** [SURREALDOLLS-14316](https://issoh.backlog.com/view/SURREALDOLLS-14316)
- **Tiêu đề:** `[BUG] - [AL600] - Export JASRAC/NexTone: kỳ 1 tháng chọn tay bị 422 do giới hạn 31 ngày tính theo ngày UTC`
- **Màn hình / API:** `AL600` (利用楽曲の報告 — JASRAC / NEXTONE) · `POST /api/v1/karaoke-report/jasrac/export/` & `POST /api/v1/karaoke-report/nextone/export/`
- **Môi trường Verify:** **STG** (`https://admin-stg.surrealdolls.com/karaoke/reports`, API `https://api-admin-stg.surrealdolls.com`)
- **Tài khoản thực thi:** `admin@admin.com` (Admin STG)
- **Thời gian Verify:** `2026-12-10 10:40 – 10:44 (GMT+7)`
- **Kết quả tổng thể:** **PASS** ✅
- **Đề xuất trạng thái Backlog:** **Resolved / Closed** *(hoặc chuyển lại cho `Mume_ウエン` theo hướng dẫn tại comment #31; Agent không tự đổi trạng thái trên Backlog)*

---

## 2. Bảng đối soát kết quả kiểm thử (STG)

### 2.1. Kiểm thử E2E trên UI STG Admin (`AL600`)
| STT | Tab / Chức năng | Khoảng ngày chọn tay (JST) | Payload UTC tương ứng | Kết quả mong đợi | Kết quả thực tế (STG) | Trạng thái |
| :-: | :--- | :--- | :--- | :--- | :--- | :-: |
| 1 | JASRAC (`karaoke_stream`) | `2026年12月1日` 〜 `2026年12月31日` | `2026-11-30T15:00:00.000Z` → `2026-12-31T14:59:59.999Z` | HTTP `200`, tải file thành công, không toast lỗi | HTTP `200`, tải file `9041222002Y45222202612.txt`, không toast lỗi (`x-request-id: 01bddcc0-8858-4842-bd86-4e5a616041fe`) | **PASS** |
| 2 | JASRAC (`karaoke_stream`) | `2026年12月1日` 〜 `2027年1月1日` *(31 ngày JST / 32 ngày UTC)* | `2026-11-30T15:00:00.000Z` → `2027-01-01T14:59:59.999Z` | HTTP `200`, tải file thành công, không 422 / không toast lỗi | HTTP `200`, tải file `9041222002Y45222202612.txt`, không toast lỗi (`x-request-id: 59971c3d-3716-4ca0-9e56-926bf1307d06`) | **PASS** |
| 3 | NEXTONE (`type=1`) | `2026年12月1日` 〜 `2026年12月31日` | `2026-11-30T15:00:00.000Z` → `2026-12-31T14:59:59.999Z` | HTTP `200`, tải file thành công, không toast lỗi | HTTP `200`, tải file `ID000010956-202612.txt`, không toast lỗi (`x-request-id: 375d87d5-1f47-4918-b328-039eb2bbc138`) | **PASS** |
| 4 | NEXTONE (`type=1`) | `2026年12月1日` 〜 `2027年1月1日` *(31 ngày JST / 32 ngày UTC)* | `2026-11-30T15:00:00.000Z` → `2027-01-01T14:59:59.999Z` | HTTP `200`, tải file thành công, không 422 / không toast lỗi | HTTP `200`, tải file `ID000010956-202612.txt`, không toast lỗi (`x-request-id: 58fd4d9d-0200-4ab4-8b4a-079e2e58bbdd`) | **PASS** |
| 5 | UI Date Picker Lock | Chọn ngày kết thúc `2027年1月2日` khi ngày bắt đầu là `2026年12月1日` | — | UI tự điều chỉnh khóa biên 1 tháng | UI tự đổi ngày bắt đầu sang `2026年12月2日` (`2026年12月2日 〜 2027年1月2日`) | **PASS** |

> *Lưu ý dữ liệu STG:* Tháng `2026年10月` hiện có `0` bản ghi trên STG nên nút `ダウンロード` trên UI ở trạng thái disable (đúng spec khi không có dữ liệu). Tháng `2026年12月` (cũng là tháng 31 ngày) có 4 bản ghi JASRAC và 8 bản ghi NEXTONE nên đã dùng để test E2E trên UI, đồng thời đối soát bổ sung tháng `2026-10` và `2026-01` trực tiếp qua API STG ở bảng 2.2.

### 2.2. Kiểm thử trực tiếp API STG (`api-admin-stg.surrealdolls.com`) — Case biên 31 / 32 / 33 ngày & `end < start`
| Case | Endpoint | Payload (`start_time` → `end_time`) | Expected | Actual (STG Live) | Trạng thái |
| :--- | :--- | :--- | :---: | :--- | :-: |
| 31 ngày JST (`2026-12-01` → `2027-01-01`) | JASRAC & NEXTONE | `2026-11-30T15:00:00.000Z` → `2027-01-01T14:59:59.999Z` | `200` | JASRAC `200` (`48b731ef...`) · NEXTONE `200` (`303eaaf6...`) | **PASS** |
| 31 ngày JST (`2026-10-01` → `2026-11-01`) | JASRAC & NEXTONE | `2026-09-30T15:00:00.000Z` → `2026-11-01T14:59:59.999Z` | `200` | JASRAC `200` (`b6f3d94d...`) · NEXTONE `200` (`bd802a35...`) | **PASS** |
| 31 ngày JST (`2026-01-01` → `2026-02-01`) | JASRAC & NEXTONE | `2025-12-31T15:00:00.000Z` → `2026-02-01T14:59:59.999Z` | `200` | JASRAC `200` (`f780d820...`) · NEXTONE `200` (`868a21d0...`) | **PASS** |
| **32 ngày JST** (`2026-10-01` → `2026-11-02`) | JASRAC & NEXTONE | `2026-09-30T15:00:00.000Z` → `2026-11-02T14:59:59.999Z` | `422` | Cả 2 trả `422`: `Value error, The export date range cannot exceed 31 days` | **PASS** |
| **33 ngày JST** (`2026-10-01` → `2026-11-03`) | JASRAC & NEXTONE | `2026-09-30T15:00:00.000Z` → `2026-11-03T14:59:59.999Z` | `422` | Cả 2 trả `422`: `Value error, The export date range cannot exceed 31 days` | **PASS** |
| **`end < start`** (`2026-10-15` → `2026-10-01`) | JASRAC & NEXTONE | `2026-10-15T15:00:00.000Z` → `2026-10-01T14:59:59.999Z` | `422` | Cả 2 trả `422`: `Value error, end_date must be greater than or equal to start_date` | **PASS** |

---

## 3. Bằng chứng trực quan (Evidence)
- **JASRAC Export 31 ngày (JST `2026/12/01 〜 2027/01/01`):**
  [evidence_AL600_SURREALDOLLS-14316_JASRAC_STG_PASS_20261210.png](../../evidence/AL600/evidence_AL600_SURREALDOLLS-14316_JASRAC_STG_PASS_20261210.png)
- **NEXTONE Export 31 ngày (JST `2026/12/01 〜 2027/01/01`):**
  [evidence_AL600_SURREALDOLLS-14316_NEXTONE_STG_PASS_20261210.png](../../evidence/AL600/evidence_AL600_SURREALDOLLS-14316_NEXTONE_STG_PASS_20261210.png)

---

## 4. Mẫu Comment cho Backlog (Sẵn sàng copy)
```text
@Mume_ウエン Em đã verify E2E trên môi trường STG (`admin-stg.surrealdolls.com` / `api-admin-stg.surrealdolls.com`) → **PASS** ạ:

1. **E2E trên UI màn AL600 (chọn tay kỳ 1 tháng của tháng 31 ngày: `2026/12/01 〜 2027/01/01` JST — tương ứng UTC `2026-11-30T15:00:00.000Z` ~ `2027-01-01T14:59:59.999Z`):**
   - **JASRAC** (`POST /api/v1/karaoke-report/jasrac/export/`): HTTP `200 OK`, tải được file `9041222002Y45222202612.txt`, không còn lỗi 422 / không hiện toast lỗi.
   - **NEXTONE** (`POST /api/v1/karaoke-report/nextone/export/`): HTTP `200 OK`, tải được file `ID000010956-202612.txt`, không còn lỗi 422 / không hiện toast lỗi.
   *(Cũng đã kiểm tra thêm kỳ `2026/12/01 〜 2026/12/31` trên cả 2 tab đều `200 OK`.)*

2. **Kiểm tra biên API trực tiếp trên STG (JASRAC & NEXTONE):**
   - 31 ngày JST (`2026-10-01 → 2026-11-01`, `2026-01-01 → 2026-02-01`, `2026-12-01 → 2027-01-01`): đều trả HTTP `200 OK`.
   - 32 ngày JST (`2026-10-01 → 2026-11-02`) & 33 ngày JST (`2026-10-01 → 2026-11-03`): đều bị chặn HTTP `422` (`The export date range cannot exceed 31 days`).
   - `end < start`: bị chặn HTTP `422` (`end_date must be greater than or equal to start_date`).
```
