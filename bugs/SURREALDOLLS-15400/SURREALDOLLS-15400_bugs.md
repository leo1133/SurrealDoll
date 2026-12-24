# BÁO CÁO XÁC THỰC LỖI & RETEST (BUG VERIFICATION REPORT)
## Ticket: [SURREALDOLLS-15400](https://issoh.backlog.com/view/SURREALDOLLS-15400) - Màn hình: `AS300`
### Môi trường xác thực: `DEV` | Ngày kiểm tra: 14/12/2026
### Áp dụng: Quy chuẩn Trụ cột 6 (`Universal_Rules/06_bug_reporting_rule.md`) & Master Policy (`GEMINI.md`)

---

## 1. TỔNG QUAN TÌNH TRẠNG & KẾT LUẬN RETEST

- **Mã Ticket:** `[SURREALDOLLS-15400]` — `[AS300][BE][CR] - 交換レート: trả về ファミリア売上報酬分配率 70% (exchange_type 3) để hiển thị`
- **Màn hình liên quan:** `AS300` (交換レート - `https://admin-dev.surrealdolls.com/exchange-rate`)
- **Trạng thái Backlog hiện tại:** `Need Verify (Dev)`
- **Môi trường kiểm tra:** `DEV` (`https://api-admin-dev.surrealdolls.com/api/v1/exchange/` + DB DEV `surreal-db-dev` read-only)
- **Kết luận thẩm định:** <span style="color:green; font-weight:bold;">VERIFIED PASS 100% (FIXED)</span>
- **Đề xuất hành động:** Chuyển trạng thái ticket sang **`WaitBuid(STG)-PM`** giao **anh Đức** *(cần lên STG: Admin BE #2703 / Consumer BE #7010, cùng Admin FE #1940 của SURREALDOLLS-15401 — Tester cập nhật thủ công trên Backlog)*.
- **Actual Time:** `0.25h` (15 phút retest live API + đối soát DB DEV + chụp bằng chứng highlight 3px)

---

## 2. KẾT QUẢ ĐỐI SOÁT CHI TIẾT TRÊN MÔI TRƯỜNG RETEST (DEV)

| STT | Tiêu chí kiểm thử | Kết quả kỳ vọng (Expected) | Kết quả thực tế trên live (Actual) | Đánh giá | Bằng chứng (Evidence) |
| :-: | :--- | :--- | :--- | :-: | :--- |
| **1** | **GET `/api/v1/exchange/` trả thêm `exchange_type = 3`** | HTTP `200`, trả về đúng danh sách `[1, 2, 6, 3]`, trong đó `exchange_type = 3` có `value = 0.7` (70%) | HTTP `200`: `[{"id":1,"exchange_type":1,"value":1.0},{"id":2,"exchange_type":2,"value":1.0},{"id":6,"exchange_type":6,"value":1.0},{"id":3,"exchange_type":3,"value":0.7}]` | **PASS** | [evidence_AS300_SURREALDOLLS-15400_DEV_PASS_20261214.png](../../evidence/AS300/evidence_AS300_SURREALDOLLS-15400_DEV_PASS_20261214.png) |
| **2** | **Ẩn các `exchange_type` không hiển thị (`4, 5, 7, 8`)** | Không trả về `exchange_type` 4, 5, 7, 8 trong response của `GET /api/v1/exchange/` | Response chỉ chứa đúng 4 phần tử `exchange_type` `[1, 2, 6, 3]`; không có 4, 5, 7, 8 | **PASS** | [evidence_AS300_SURREALDOLLS-15400_DEV_PASS_20261214.png](../../evidence/AS300/evidence_AS300_SURREALDOLLS-15400_DEV_PASS_20261214.png) |
| **3** | **Đối soát dữ liệu master DB DEV (`exchange_settings`)** | Bản ghi `exchange_type = 3` có `value = 0.7`, `is_deleted = false` | Query read-only `SELECT * FROM exchange_settings ORDER BY id;` xác nhận: `id = 3, exchange_type = 3, value = 0.7, is_deleted = false` | **PASS** | Log SQL bên dưới |
| **4** | **Khóa ghi `PUT /api/v1/exchange/`** | Không cho phép sửa đổi tỷ giá qua API (`PUT` bị chặn HTTP `405` theo PR #2703) | Live `PUT https://api-admin-dev.surrealdolls.com/api/v1/exchange/` trả về HTTP `405` với body `{"detail":"Method Not Allowed"}` | **PASS** | [evidence_AS300_SURREALDOLLS-15400_DEV_PASS_20261214.png](../../evidence/AS300/evidence_AS300_SURREALDOLLS-15400_DEV_PASS_20261214.png) |

---

## 3. DỮ LIỆU ĐỐI SOÁT KỸ THUẬT (LIVE API & DB DEV)

### 3.1. Live API Response (`GET https://api-admin-dev.surrealdolls.com/api/v1/exchange/`)
- **HTTP Status:** `200 OK`
```json
[
  {"id": 1, "exchange_type": 1, "value": 1.0},
  {"id": 2, "exchange_type": 2, "value": 1.0},
  {"id": 6, "exchange_type": 6, "value": 1.0},
  {"id": 3, "exchange_type": 3, "value": 0.7}
]
```

### 3.2. Live API Lock Check (`PUT https://api-admin-dev.surrealdolls.com/api/v1/exchange/`)
- **HTTP Status:** `405 Method Not Allowed`
```json
{"detail": "Method Not Allowed"}
```

### 3.3. Database Read-Only Verification (`surreal-db-dev` — `exchange_settings`)
```json
{
  "exchange_type": 3,
  "value": 0.7,
  "id": 3,
  "is_deleted": false,
  "deleted_at": null,
  "created_at": "2025-12-29T01:15:27.744Z",
  "updated_at": "2026-11-26T07:30:02.320Z"
}
```

### 3.4. Ảnh bằng chứng với Viền Highlight 3px:
- ![evidence_AS300_SURREALDOLLS-15400_DEV_PASS_20261214.png](../../evidence/AS300/evidence_AS300_SURREALDOLLS-15400_DEV_PASS_20261214.png)

---

## 4. MẪU COMMENT CHUẨN SẴN SÀNG CHO BACKLOG

```markdown
【Retest Result】: PASS (DEV)
• Trạng thái đề xuất: WaitBuid(STG)-PM (giao anh Đức — cùng Admin BE #2703 / Consumer BE #7010 & Admin FE #1940 của SURREALDOLLS-15401)
• Nội dung kiểm tra trên DEV:
  1. GET /api/v1/exchange/ trả HTTP 200 với đúng 4 bản ghi theo thứ tự [1, 2, 6, 3], trong đó exchange_type=3 có value=0.7 (70%); đã ẩn exchange_type 4, 5, 7, 8.
  2. Đối soát DB DEV (bảng exchange_settings): id=3, exchange_type=3, value=0.7, is_deleted=false.
  3. PUT /api/v1/exchange/ vẫn bị khóa (HTTP 405 Method Not Allowed).
• Bằng chứng xác thực: Đính kèm ảnh chụp live AS300 + log API/DB có viền highlight.
```

> ⚠️ **LƯU Ý BẢO MẬT:** Agent TUYỆT ĐỐI không tự ý đổi trạng thái trên Backlog. Người dùng vui lòng copy mẫu comment trên và cập nhật trạng thái thủ công trên Backlog.
