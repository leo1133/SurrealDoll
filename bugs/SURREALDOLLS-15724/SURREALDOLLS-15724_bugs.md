# BÁO CÁO XÁC THỰC LỖI & RETEST (BUG VERIFICATION REPORT)
## Ticket: [SURREALDOLLS-15724](https://issoh.backlog.com/view/SURREALDOLLS-15724) - Phạm vi: `BE / AdminBE (SoftDeleteMixin & session-status)`
### Môi trường xác thực: `STG` (`api-admin-stg a3841e5` / `api-stg e351cb3` / `surreal-db-stg`) | Ngày kiểm tra: 14/12/2026

---

## 1. TỔNG QUAN & KẾT LUẬN
- **Mã Ticket:** `[SURREALDOLLS-15724]` — `[BUG][BE/AdminBE] User active bị 401 tại GET /auth/session-status do SoftDeleteMixin (surreal-app-backend) ghi đè deleted_at != NULL khi update`
- **Trạng thái Backlog:** `Need Verify (STG)`
- **Kết luận thẩm định:**
  - **AC-1 (`AdminBE SoftDeleteMixin`):** <span style="color:green; font-weight:bold;">PASS (STG)</span> — Cập nhật user active (`id=156`) qua Admin STG `POST /api/v1/user/156` (`HTTP 200`), `updated_at` cập nhật mới nhưng `deleted_at` **giữ nguyên `NULL`**, không còn bị ghi đè.
  - **AC-4 (SQL Cleanup `users.deleted_at` trên STG DB):** <span style="color:#d97706; font-weight:bold;">CHƯA CHẠY (3/146 user active vẫn còn `deleted_at IS NOT NULL`)</span> — gồm `id=49` (`Miao-line1`), `id=52` (`mmdeveloperalex@gmail.com`), `id=134` (`Nga Nga`, `nga084691@gmail.com`).
  - **Steps 1, 4, 5 (Web User STG `https://stg.surrealdolls.com` + App STG `1.0.0+201`):** Cần đăng nhập bằng tài khoản Consumer User (`nga084691@gmail.com` — chính là user `id=134` đang có `deleted_at IS NOT NULL`!) để kiểm tra `GET /api/v1/auth/session-status` trả `200 OK` (AC-2) và kiểm tra App STG.
- **Đề xuất hành động:**
  1. Tester dùng tài khoản Google/Email `nga084691@gmail.com` (`id=134`) đăng nhập thử trên `https://stg.surrealdolls.com` và App STG để xác nhận AC-2 (không còn 401 dù `deleted_at` chưa dọn).
  2. Nhắc **anh Nam** chạy SQL cleanup AC-4 trên STG DB cho 3 user (`id = 49, 52, 134`) theo lưu ý của `Mume_ウエン` trước khi chuyển `完了`.
- **Actual Time:** `0.25h`

---

## 2. ĐỐI SOÁT CHI TIẾT (STG LIVE ADMIN + DB)

| STT | Tiêu chí kiểm thử | Kết quả kỳ vọng | Kết quả thực tế trên STG | Đánh giá |
| :-: | :--- | :--- | :--- | :-: |
| **1** | **AC-1:** Admin STG cập nhật user active (`id=156` `chienA4K46 05`) | `POST /api/v1/user/156` → `HTTP 200`; `users.deleted_at` giữ nguyên `NULL` | `POST /api/v1/user/156` → `HTTP 200`; DB STG sau update: `updated_at = 2026-12-14T02:07:07.039Z`, `is_deleted = false`, **`deleted_at = null`** | **PASS** |
| **2** | **AC-4:** Kiểm tra dữ liệu legacy `users.deleted_at` trên DB STG | 0 user `is_deleted = false` còn dính `deleted_at IS NOT NULL` sau khi chạy SQL cleanup | Query `surreal-db-stg`: còn **3 / 146** user `is_deleted = false` dính `deleted_at IS NOT NULL`: `id=49` (`Miao-line1`), `id=52` (`mmdeveloperalex@gmail.com`), `id=134` (`nga084691@gmail.com`) | **CHƯA CHẠY SQL** |
| **3** | **AC-2 & App (Steps 1, 4, 5):** Web STG (`stg.surrealdolls.com`) + App STG (`1.0.0+201`) | User `id=134` (`nga084691@gmail.com`) đăng nhập Web/App thành công (`session-status` 200); user đã xoá/INACTIVE bị chặn | Cần đăng nhập Consumer Account thật trên Web STG & App STG (`Manual`) | **PENDING (WEB/APP)** |

- **Bằng chứng API & DB (STG):** ![evidence_USER_SURREALDOLLS-15724_STG_PASS_20261214.png](../../evidence/USER/evidence_USER_SURREALDOLLS-15724_STG_PASS_20261214.png)
- **Bằng chứng UI (STG Admin `/users/156?tab=detail`):** ![evidence_USER_SURREALDOLLS-15724_STG_UI_PASS_20261214.png](../../evidence/USER/evidence_USER_SURREALDOLLS-15724_STG_UI_PASS_20261214.png)

---

## 3. MẪU COMMENT CHO BACKLOG
```markdown
【Retest Result (AdminBE + DB STG)】: AC-1 PASS | AC-4 CHƯA CHẠY SQL CLEANUP TRÊN STG
• Môi trường: admin-stg (api-admin-stg a3841e5) + DB STG (surreal-db-stg read-only)
• Kết quả kiểm tra:
  1. AC-1 (SoftDeleteMixin AdminBE) — PASS:
     - Mở user active ID=156 (chienA4K46 05) trên admin-stg → bấm 保存 (POST /api/v1/user/156 trả HTTP 200).
     - Kiểm tra DB STG ngay sau update: updated_at đổi sang 2026-12-14T02:07:07.039Z, is_deleted=false, deleted_at vẫn giữ nguyên NULL (không còn bị ghi đè).
  2. AC-4 (SQL cleanup users.deleted_at trên STG) — CHƯA CHẠY:
     - Query DB STG hiện vẫn còn 3/146 user active (is_deleted=false) bị dính deleted_at IS NOT NULL:
       • ID=49 (Miao-line1, status=1, deleted_at=2026-10-16T07:47:47.372Z)
       • ID=52 (mmdeveloperalex@gmail.com, status=3, deleted_at=2026-10-16T07:48:01.064Z)
       • ID=134 (Nga Nga / nga084691@gmail.com, status=1, deleted_at=2026-11-16T04:27:37.396Z)
     - @Mume_ナム（バックエンド） nhờ anh xác nhận chạy SQL cleanup AC-4 trên STG giúp em.
• Bằng chứng đính kèm:
  - UI Admin STG: evidence_USER_SURREALDOLLS-15724_STG_UI_PASS_20261214.png
  - API & DB STG: evidence_USER_SURREALDOLLS-15724_STG_PASS_20261214.png
```
