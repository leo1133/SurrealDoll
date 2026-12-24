# Báo Cáo Xác Thực (STG Verify Report) — SURREALDOLLS-15536

## 1. Thông tin chung
- **Ticket:** [SURREALDOLLS-15536](https://issoh.backlog.com/view/SURREALDOLLS-15536)
- **Tiêu đề:** `[TECH DEBT] [AMBE-Agency] Đồng bộ kiểm tra trùng contact_email/pending_email cho AD200 create_agency & giới hạn độ dài token verify-email-change (Follow-up SURREALDOLLS-15016) - 1h`
- **Màn hình / API:** `AD200` (`事務所新規登録`, `POST /api/v1/agency/create/`) & `POST /api/v1/agency/auth/verify-email-change`
- **Môi trường Verify:** **STG** (`https://admin-stg.surrealdolls.com`, API `https://api-admin-stg.surrealdolls.com`)
- **Tài khoản thực thi:** `admin@admin.com` (STG Master Admin)
- **Thời gian Verify:** `2026-12-10 10:58 – 11:03 (GMT+7)`
- **Kết quả tổng thể:** **PASS** ✅
- **Đề xuất trạng thái Backlog:** **PASS → Giao lại `Mume_ウエン` / Resolved (Closed)** *(Agent không tự đổi trạng thái trên Backlog)*

---

## 2. Bảng đối soát kết quả kiểm thử (STG)

### 2.1. Giới hạn độ dài token `POST /api/v1/agency/auth/verify-email-change` (API STG)
| STT | Case kiểm thử | Expected | Actual (STG Live) | Trạng thái |
| :-: | :--- | :---: | :--- | :-: |
| 1 | `token` dài **2049 ký tự** (`"A" * 2049`) | `422 string_too_long`, KHÔNG echo token | HTTP `422`, `{"detail":[{"type":"string_too_long","loc":["body","token"],"msg":"String should have at most 2048 characters","ctx":{"max_length":2048}}]}` — **không có trường `input`**, không chứa token | **PASS** |
| 2 | `token` rỗng `""` | `422 string_too_short`, KHÔNG echo `input` | HTTP `422`, `{"detail":[{"type":"string_too_short","loc":["body","token"],"msg":"String should have at least 1 character","ctx":{"min_length":1}}]}` — **không có trường `input`** | **PASS** |

### 2.2. E2E kiểm tra trùng email & hồi quy tạo mới trên **AD200 (`事務所新規登録`)** (STG Admin)
- **Dữ liệu đối chứng ban đầu:** Danh sách 事務所 có `6` bản ghi; chọn 事務所 đang hoạt động **ID `37`** (`BA100 E2E A`, `ba100e2ea3`, email `uyentt+ba100a@mumesoft.vn`).

| STT | Kịch bản kiểm thử | Input `メールアドレス` | Expected | Actual (STG Live) | Trạng thái |
| :-: | :--- | :--- | :--- | :--- | :-: |
| 1 | Trùng `Agency.contact_email` của 事務所 đang hoạt động (ID 37) | `uyentt+ba100a@mumesoft.vn` | Báo lỗi `MSG14`, không tạo mới | `POST /api/v1/agency/create/` → **HTTP 422**, toast `このメールアドレスは登録済みです。`, không tạo mới | **PASS** |
| 2 | Trùng `Agency.contact_email` đổi chữ HOA/thường | `UYENTT+BA100A@MUMESOFT.VN` | Báo lỗi `MSG14`, không tạo mới | `POST /api/v1/agency/create/` → **HTTP 422**, toast `このメールアドレスは登録済みです。`, không tạo mới | **PASS** |
| 3 | Trùng `AdminUser.email` (Master Admin) | `admin@admin.com` | Báo lỗi `MSG14`, không tạo mới | `POST /api/v1/agency/create/` → **HTTP 422**, toast `このメールアドレスは登録済みです。`, không tạo mới | **PASS** |
| 4 | Đối soát danh sách sau bước 1–3 | — | Tổng số giữ nguyên `6` 事務所 | Danh sách vẫn là `全 6 件中 1〜6 件を表示` (không có dòng rác mới) | **PASS** |
| 5 | **(Hồi quy)** Tạo 事務所 với email mới hoàn toàn | `ngaphgg+verify15536@gmail.com` (`QA Verify 15536` / `qa15536`) | Tạo thành công, hiển thị trong danh sách | `POST /api/v1/agency/create/` → **HTTP 200** (`正常に作成されました。`), tạo thành công **ID `42`**, tổng số tăng lên `全 7 件` | **PASS** |

---

## 3. Bằng chứng trực quan (Evidence có highlight 3px)
- **Trùng `Agency.contact_email` (MSG14):**
  [evidence_AD200_SURREALDOLLS-15536_DUP_AGENCY_STG_PASS_20261210.png](../../evidence/AD200/evidence_AD200_SURREALDOLLS-15536_DUP_AGENCY_STG_PASS_20261210.png)
- **Trùng `AdminUser.email` (MSG14):**
  [evidence_AD200_SURREALDOLLS-15536_DUP_ADMIN_STG_PASS_20261210.png](../../evidence/AD200/evidence_AD200_SURREALDOLLS-15536_DUP_ADMIN_STG_PASS_20261210.png)
- **Hồi quy tạo mới thành công (ID `42`, tổng `7` 事務所):**
  [evidence_AD200_SURREALDOLLS-15536_CREATED_ID42_STG_PASS_20261210.png](../../evidence/AD200/evidence_AD200_SURREALDOLLS-15536_CREATED_ID42_STG_PASS_20261210.png)

---

## 4. Mẫu Comment cho Backlog (Sẵn sàng copy)
```text
@Mume_ウエン Em đã verify E2E + API trên môi trường STG (admin-stg.surrealdolls.com / api-admin-stg.surrealdolls.com) → PASS ạ:

1. Giới hạn độ dài token POST /api/v1/agency/auth/verify-email-change:
   - Token 2049 ký tự → HTTP 422 (string_too_long, max_length=2048), response không có trường input / không echo token.
   - Token rỗng "" → HTTP 422 (string_too_short, min_length=1), không echo input.

2. E2E AD200 (事務所新規登録) trên STG Admin (dữ liệu đối chứng: 事務所 ID 37 BA100 E2E A - uyentt+ba100a@mumesoft.vn; tổng ban đầu: 6 事務所):
   - Trùng contact_email của 事務所 đang hoạt động (uyentt+ba100a@mumesoft.vn) → HTTP 422, hiển thị lỗi MSG14 (このメールアドレスは登録済みです。), không tạo mới.
   - Đổi chữ HOA/thường (UYENTT+BA100A@MUMESOFT.VN) → HTTP 422, lỗi MSG14, không tạo mới.
   - Trùng email Master Admin (admin@admin.com) → HTTP 422, lỗi MSG14, không tạo mới.
   - Kiểm tra danh sách 事務所 sau các bước lỗi: giữ nguyên 6 事務所.
   - Hồi quy tạo mới với email mới (ngaphgg+verify15536@gmail.com, tên QA Verify 15536, mã qa15536) → HTTP 200 (正常に作成されました。), tạo thành công 事務所 ID 42 (tổng tăng lên 7 事務所).
```
