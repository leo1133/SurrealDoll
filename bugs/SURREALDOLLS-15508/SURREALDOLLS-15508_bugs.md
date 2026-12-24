# Báo Cáo Xác Thực (STG Verify Report) — SURREALDOLLS-15508

## 1. Thông tin chung
- **Ticket:** [SURREALDOLLS-15508](https://issoh.backlog.com/view/SURREALDOLLS-15508)
- **Tiêu đề:** `[BUG] - [AdminFE/Portal 事務所 BB101・BA100・BA1001・BA1003] - (1) BB101 sub-admin vẫn sửa được ô email 事務所; (2) BA1003 hướng dẫn mật khẩu thiếu dòng 3; (3) Lỗi 429 ở màn auth không hiện MSG270`
- **Màn hình:** `BB101` (`事務所詳細`), `BA100`, `BA1001`, `BA1003`
- **Môi trường Verify:** **STG** (`https://admin-stg.surrealdolls.com`)
- **Tài khoản thực thi (事務所 ID `42` — `QA Verify 15536`):**
  - **Owner:** `qa15536` (`ngaphgg+verify15536@gmail.com`)
  - **Sub-admin:** `subadmin15508` (`37needstorage@gmail.com`)
- **Thời gian Verify:** `2026-12-10 11:43 – 11:54 (GMT+7)`
- **Kết quả tổng thể:** **PASS** ✅
- **Đề xuất trạng thái Backlog:** **PASS → Giao lại `Mume_ウエン` / Resolved (Closed)** *(Agent không tự đổi trạng thái trên Backlog)*

---

## 2. Bảng đối soát kết quả kiểm thử (STG)

| Hạng mục | Kịch bản kiểm thử | Kết quả thực tế (STG) | Trạng thái |
| :--- | :--- | :--- | :-: |
| **Lỗi 1a — BB101 (Sub-admin)** | Đăng nhập `subadmin15508` → `BB101 事務所情報` → kiểm tra ô `メールアドレス` và bấm `保存` sửa trường `オーナー名` | Ô `メールアドレス` (`ngaphgg+verify15536@gmail.com`) ở trạng thái `readOnly` (không có `*`, dạng text không viền, gõ không đổi). Sửa `オーナー名` → `QA Owner SubTest` và bấm `保存` → `PATCH /api/v1/my-agency/` trả **HTTP 200** (`正常に更新されました。`, không bị `403 CMMSG5`), email giữ nguyên. Đã khôi phục `オーナー名` về `QA Owner`. | **PASS** ✅ |
| **Lỗi 1b — BB101 (Owner)** | Đăng nhập `qa15536` (Owner) → `BB101 事務所情報` → kiểm tra ô `メールアドレス *` | Ô `メールアドレス *` ở trạng thái **editable** (`readOnly=false`, `disabled=false`), gõ sửa được bình thường. | **PASS** ✅ |
| **Lỗi 2 — BA1003** | Mở link đặt lại mật khẩu từ email `BA1001` kiểm tra hướng dẫn mật khẩu dưới `新しいパスワード` | Hiển thị đầy đủ **3 dòng chính xác từng ký tự** theo spec `BA1003`:<br>1. `・8文字以上`<br>2. `・英大文字・英小文字・数字・記号をそれぞれ1文字以上`<br>3. `・過去2回以内に使用したパスワードは使用不可` | **PASS** ✅ |
| **Lỗi 3 — `429 → MSG270`** | Map lỗi `429` rate limit sang `MSG270` ở `BA100` / `BA1001` / `BA1003` | Tuân thủ hướng dẫn comment #15: **không tái hiện 429 trên STG** để tránh khoá tài khoản/IP (đã pass 11/11 unit test ở Dev). | **N/A (Theo #15)** |

---

## 3. Bằng chứng trực quan (Evidence có highlight 3px)
- **BB101 — Sub-admin (`readOnly` + `PATCH 200 OK`):**
  [evidence_BB101_SURREALDOLLS-15508_SUBADMIN_STG_PASS_20261210.png](../../evidence/BB101/evidence_BB101_SURREALDOLLS-15508_SUBADMIN_STG_PASS_20261210.png)
- **BB101 — Owner (Editable):**
  [evidence_BB101_SURREALDOLLS-15508_OWNER_STG_PASS_20261210.png](../../evidence/BB101/evidence_BB101_SURREALDOLLS-15508_OWNER_STG_PASS_20261210.png)
- **BA1003 — 3 dòng hướng dẫn mật khẩu:**
  [evidence_BA1003_SURREALDOLLS-15508_STG_PASS_20261210.png](../../evidence/BB101/evidence_BA1003_SURREALDOLLS-15508_STG_PASS_20261210.png)

---

## 4. Mẫu Comment cho Backlog (Sẵn sàng copy)
```text
@Mume_ウエン Em đã verify E2E trên môi trường STG (admin-stg.surrealdolls.com, 事務所 ID 42 QA Verify 15536 — Owner: qa15536 / Sub-admin: subadmin15508) → PASS ạ:

1. BB101 (Sub-admin): đăng nhập subadmin15508 → ô メールアドレス ở trạng thái readOnly (không có *, gõ không đổi); sửa trường オーナー名 và bấm 保存 → PATCH /api/v1/my-agency/ trả HTTP 200 OK (正常に更新されました。), không bị 403, email giữ nguyên.
2. BB101 (Owner): đăng nhập qa15536 → ô メールアドレス * sửa được bình thường.
3. BA1003 (mở từ link mail BA1001): hiển thị đủ 3 dòng hướng dẫn mật khẩu dưới 新しいパスワード đúng spec:
   ・8文字以上
   ・英大文字・英小文字・数字・記号をそれぞれ1文字以上
   ・過去2回以内に使用したパスワードは使用不可
4. 429 → MSG270: không tái hiện trên STG theo hướng dẫn để tránh khoá tài khoản/IP.
```
