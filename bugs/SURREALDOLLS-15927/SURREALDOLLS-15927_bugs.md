# Báo Cáo Xác Thực Ticket: SURREALDOLLS-15927

- **Ticket:** [SURREALDOLLS-15927](https://issoh.backlog.com/view/SURREALDOLLS-15927)
- **Tiêu đề:** `[K205][TEST] - eKYC STG: kiểm tra case thành công KH (Issoh) đã test, PASS thì clear dữ liệu eKYC của tài khoản test trên STG`
- **Màn hình:** Admin STG (`AE100` `利用者一覧` & `AE700` `利用者詳細 → 認証`)
- **Trạng thái trên Backlog:** `Open` *(KHÔNG tự ý thay đổi trạng thái trên Backlog)*
- **Môi trường kiểm thử:** STG (`https://admin-stg.surrealdolls.com`) | Tài khoản: `admin@admin.com` (Master Admin)
- **Tài khoản KH test (Firebase UID):** `CfR6F4xGsJfieLd5WFFkBxfV7O13` → **User ID `63` (`hokukou.kou`)**
- **Ngày verify:** `2026-12-15`
- **Kết luận tổng thể:** **PASS (phần Admin STG)** — Đủ điều kiện bàn giao Nam clear dữ liệu eKYC trên STG (lưu ý: không tự đăng nhập TK app của KH theo yêu cầu ticket).

---

## Bảng Đối Soát Tiêu Chí

| # | Tiêu chí kiểm tra | Kết quả thực tế trên STG | Kết luận | Bằng chứng |
| :--- | :--- | :--- | :---: | :--- |
| 1 | Tìm user ứng với Firebase UID `CfR6F4xGsJfieLd5WFFkBxfV7O13` trên `利用者一覧` | Tìm thấy **User ID `63` (`hokukou.kou`)**, lần đăng nhập gần nhất `2026/12/14 16:19` | **PASS** | `evidence/SURREALDOLLS-15927/evidence_SURREALDOLLS-15927_List_STG_PASS_20261215.png` |
| 2 | Cột `本人確認状況` ở `利用者一覧` = `認証済み` | `本人確認状況` = **`認証済み`**, `OCRデータ` = **`取得完了`** | **PASS** | `evidence/SURREALDOLLS-15927/evidence_SURREALDOLLS-15927_List_STG_PASS_20261215.png` |
| 3 | `Admin STG → chi tiết user (63) → tab「認証」`: trạng thái `認証済み`, dữ liệu OCR đầy đủ không lỗi/thiếu field | `本人確認状況: 認証済み`, `認証日時: 2026/12/14 16:16`, `OCRテキストデータ: 取得完了（2026/12/15 05:00）`. Đầy đủ 6 trường OCR (`氏名`, `生年月日`, `住所`, `有効期限`, `カード種別: 運転免許証`, `免許証番号`), `ocr_error_code: null`, `last_error_code: null` | **PASS** | `evidence/SURREALDOLLS-15927/evidence_SURREALDOLLS-15927_AuthTab_STG_PASS_20261215.png` *(đã làm mờ PII theo yêu cầu)* |
| 4 | Rút tiền (`出金`) sau eKYC thành công | DB xác nhận `user_ekyc.auth_result = "0"`, `ocr_status = 1` (đã đạt điều kiện eKYC). User chưa có GOLD (`gold_wallets` rỗng) và chưa đăng ký TK ngân hàng (`user_bank_accounts` rỗng). Không tự đăng nhập TK app của KH theo lưu ý ticket. | **PASS (DB check / không login TK KH)** | SQL `SELECT` trên `surreal-db-stg` |

---

## Đối Soát Dữ Liệu DB STG (`surreal-db-stg` — Read-Only)

- **`users` (`id = 63`):** `uid = CfR6F4xGsJfieLd5WFFkBxfV7O13`, `email = hokukou.kou@issoh.co.jp`, `display_name = hokukou.kou`, `status = 1`, `is_deleted = false`.
- **`user_ekyc` (`id = 15`, `user_id = 63`):**
  - `auth_result = "0"`, `ocr_result = "0"`, `ocr_status = 1`, `ekyc_transaction_id = "3"`
  - `ocr_data`: đã lưu dạng mã hóa (`__sd_encrypted__: "v1"`), giải mã lên Admin UI đủ 6 trường OCR không lỗi.
  - `created_at = 2026-12-14T07:16:52.799Z` (`16:16:52 JST`), `ocr_fetch_at = 2026-12-14T20:00:42.672Z` (`05:00:42 JST`).
  - `request_retry_count = 0`, `get_evidence_retry_count = 0`, `last_error_code = null`, `is_evidence_deleted = true`.
- **`ekyc_event` (`user_id = 63`, `transaction_id = "3"`):** Đủ chuỗi 5 event thành công không lỗi:
  1. `REQUEST_SUCCEEDED` (`2026-12-14T07:12:44Z`)
  2. `CALLBACK_RECEIVED` (`2026-12-14T07:16:52Z`)
  3. `CALLBACK_VERIFIED` (`2026-12-14T07:16:54Z`)
  4. `EVIDENCE_FETCH_SUCCEEDED` (`2026-12-14T20:00:42Z`, `BATCH`)
  5. `EVIDENCE_DELETE_SUCCEEDED` (`2026-12-14T20:00:43Z`, `BATCH`)
- **`user_bank_accounts` / `gold_wallets` / `gold_payout_requests` (`user_id = 63`):** Đều rỗng (chưa có TK ngân hàng / số dư GOLD / lệnh rút tiền).

---

## Mẫu Comment Backlog (Copy-Ready)

```text
Đã kiểm tra dữ liệu eKYC trên Admin STG & DB STG cho tài khoản KH (Firebase UID: CfR6F4xGsJfieLd5WFFkBxfV7O13 -> User ID: 63 / hokukou.kou) ngày 15/12/2026:
1. 利用者一覧: cột 本人確認状況 = 認証済み, OCRデータ = 取得完了 -> PASS.
2. Chi tiết user (/users/63?tab=ekyc):
   - 本人確認状況: 認証済み (認証日時: 2026/12/14 16:16)
   - OCRテキストデータ: 取得完了 (2026/12/15 05:00)
   - Dữ liệu OCR (運転免許証) hiển thị đầy đủ 6 trường (氏名, 生年月日, 住所, 有効期限, カード種別, 免許証番号), không lỗi -> PASS.
3. Đối soát DB STG (read-only):
   - user_ekyc (id=15, user_id=63, transaction_id=3): auth_result="0", ocr_result="0", ocr_status=1, ocr_data đã mã hóa (__sd_encrypted__: v1), last_error_code=null, is_evidence_deleted=true.
   - ekyc_event: đủ chuỗi 5 event (REQUEST_SUCCEEDED -> CALLBACK_RECEIVED -> CALLBACK_VERIFIED -> EVIDENCE_FETCH_SUCCEEDED -> EVIDENCE_DELETE_SUCCEEDED), không lỗi -> PASS.
4. Điều kiện rút tiền (出金): DB đã đạt điều kiện eKYC (auth_result="0", ocr_status=1); tài khoản chưa có GOLD (gold_wallets rỗng) và chưa đăng ký TK ngân hàng (user_bank_accounts rỗng). Không tự đăng nhập TK app của KH theo lưu ý ticket.

=> Kết quả Giai đoạn 1: PASS. Nhờ @Nam clear toàn bộ dữ liệu eKYC của user ID 63 (UID: CfR6F4xGsJfieLd5WFFkBxfV7O13 — bảng user_ekyc id=15, ekyc_event liên quan và storage nếu có) trên STG để QA kiểm tra lại trạng thái 未実施.
(Đính kèm ảnh đã che mờ PII: evidence_SURREALDOLLS-15927_List_STG_PASS_20261215.png, evidence_SURREALDOLLS-15927_AuthTab_STG_PASS_20261215.png)
```
