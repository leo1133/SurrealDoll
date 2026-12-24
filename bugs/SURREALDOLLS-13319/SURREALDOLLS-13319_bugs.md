# Báo Cáo Xác Thực Ticket: SURREALDOLLS-13319

- **Ticket:** [SURREALDOLLS-13319](https://issoh.backlog.com/view/SURREALDOLLS-13319)
- **Tiêu đề:** `[Draft] [AMBE] [ABSEC-18] GET /user/{user_id}/ekyc-detail trả nguyên card_info (PII); xem eKYC không có audit log`
- **Màn hình:** `AE700` (`https://admin-stg.surrealdolls.com/users/63?tab=ekyc`) & `管理者管理` (`/admins/detail/19`)
- **Trạng thái trên Backlog:** `Need Verify (STG)` *(KHÔNG tự ý thay đổi trạng thái trên Backlog)*
- **Môi trường kiểm thử:** STG (`https://admin-stg.surrealdolls.com`) | Tài khoản: `admin@admin.com` (Master Admin)
- **Ngày verify:** `2026-12-15`
- **Kết luận tổng thể:** **FAIL (REOPEN)** — Bước 1 FAIL (UI màn `AE700` hiển thị nguyên plaintext toàn bộ PII giấy tờ, không bị che/mask); Bước 4 đang thiếu credential tài khoản `ADMIN`/`STAFF` trên STG và đang chờ xác nhận chạy script dọn Firestore `admin_access_roles` trên STG.

---

## Bảng Đối Soát Tiêu Chí

| # | Bước verify theo ticket | Kết quả thực tế trên STG | Kết luận | Bằng chứng |
| :--- | :--- | :--- | :---: | :--- |
| 1 | Master → chi tiết user → màn eKYC (`AE700`): **thông tin giấy tờ bị che trên UI**; bấm `コピー` copy được giá trị gốc đầy đủ | **KHÔNG che (mask) trên UI!** Toàn bộ 6 trường (`氏名`, `生年月日`, `住所`, `有効期限`, `カード種別`, `免許証番号`) hiển thị rõ 100% plaintext (`class="text-text-primary min-w-0 flex-1 text-sm break-words"`, `filter: none`, `webkitTextSecurity: none`). Nút `コピー` có hoạt động (hiện toast `コピーしました`). API `GET /api/v1/user/63/ekyc-detail` cũng trả nguyên `card_info` plaintext. | **FAIL** | `evidence/AE700/evidence_AE700_SURREALDOLLS-13319_MaskCopy_STG_FAIL_20261215.png` |
| 2 | Network `GET /user/{user_id}/ekyc-detail` → Response Headers phải có `Cache-Control: no-store, private` và `Pragma: no-cache` | Response Headers của `GET https://api-admin-stg.surrealdolls.com/api/v1/user/63/ekyc-detail` [200] có đầy đủ `cache-control: no-store, private` và `pragma: no-cache` | **PASS** | Network log `reqid=605` |
| 3 | Master → phân quyền role → thử gán quyền `users.verification` cho `ADMIN`/`STAFF` | Trên Admin STG UI (`/admins`, `/admins/detail/19`) chỉ có chọn role cố định (`マスター / 管理者 / 監視員`), không có mục/checkbox gán quyền `users.verification`. (Vẫn cần `@Nam` xác nhận đã chạy dọn Firestore `admin_access_roles` trên STG chưa) | **PASS (UI) / Chờ confirm Firestore** | `evidence/AE700/evidence_AE700_SURREALDOLLS-13319_RolePerm_STG_PASS_20261215.png` |
| 4 | Đăng nhập TK admin thường (`ADMIN`/`STAFF`) → vào eKYC bị chặn (`403` / không thấy menu) | **Chưa test được** vì `TEST_CONFIG.md` hiện chưa có mật khẩu tài khoản `ADMIN` (`admin_test_stg` / `admin302`) hoặc `STAFF` (`staff303`) trên STG, và chưa có xác nhận từ `@Nam` về bước dọn Firestore `admin_access_roles` trên STG | **BLOCKED (Thiếu TK STG)** | - |
| 5 | Audit log khi xem eKYC | Admin STG không có màn Activity Log trên menu → Bỏ qua theo đúng hướng dẫn ticket | **N/A (Bỏ qua)** | - |

---

## Bằng Chứng Kỹ Thuật (DOM & Network)

- **DOM thực tế tại `/users/63?tab=ekyc` (không có mask/blur):**
  ```json
  [
    {"tag":"SPAN","text":"1987/02/18","className":"text-text-primary min-w-0 flex-1 text-sm break-words","filter":"none","webkitTextSecurity":"none"},
    {"tag":"SPAN","text":"451400496310","className":"text-text-primary min-w-0 flex-1 text-sm break-words","filter":"none","webkitTextSecurity":"none"}
  ]
  ```
- **Network Response Headers (`GET https://api-admin-stg.surrealdolls.com/api/v1/user/63/ekyc-detail`, Status 200):**
  ```text
  cache-control: no-store, private
  pragma: no-cache
  ```

---

## Mẫu Comment Backlog (Copy-Ready)

```text
Đã verify trên STG (https://admin-stg.surrealdolls.com, tài khoản master admin) ngày 15/12/2026:
1. [Bước 1 - FAIL]: Tại màn eKYC (/users/63?tab=ekyc), thông tin giấy tờ OCR (氏名, 生年月日, 住所, 有効期限, 免許証番号) KHÔNG bị che (mask) trên UI mà đang hiển thị plaintext đầy đủ (nút コピー có hoạt động, hiện toast コピーしました).
2. [Bước 2 - PASS]: GET /api/v1/user/63/ekyc-detail (200 OK) đã có đủ Response Headers: `cache-control: no-store, private` và `pragma: no-cache`.
3. [Bước 3 - PASS UI]: Màn quản lý admin (/admins/detail/19) chỉ có chọn role cố định (マスター / 管理者 / 監視員), không có tùy chọn gán quyền `users.verification`. (Vẫn chờ @Nam xác nhận đã chạy dọn Firestore `admin_access_roles` trên STG chưa).
4. [Bước 4 - Chưa test được]: Cần xác nhận từ @Nam về bước dọn Firestore STG và cung cấp mật khẩu tài khoản ADMIN/STAFF test trên STG để kiểm tra chặn 403.
5. [Bước 5 - Bỏ qua]: Admin STG không có màn Activity Log.

=> Kết quả: NG ở Bước 1 (PII không được che trên UI màn AE700). Đề xuất REOPEN và giao lại Hiếu kiểm tra phần FE/BE che PII trên UI STG (đính kèm ảnh: evidence_AE700_SURREALDOLLS-13319_MaskCopy_STG_FAIL_20261215.png).
```

---

## Kết quả Re-Verify Round 2 — `17/12/2026` (Môi trường STG — **PASS 100%**)

- **Môi trường:** STG (`https://admin-stg.surrealdolls.com/users/149?tab=ekyc` — user mẫu có OCR hoàn tất: `user_id = 149` `Na Pg`)
- **Tài khoản kiểm tra:** `admin@admin.com` (`マスター`), `adm1133` (`管理者`), `staff1133` (`監視員`)
- **Kết luận tổng thể:** **PASS** (đạt 100% Bước 1–4, Bước 5 bỏ qua theo hướng dẫn).

| # | Bước verify theo ticket | Kết quả thực tế trên STG (`17/12/2026`) | Kết luận | Bằng chứng (Highlight 3px `#16a34a`) |
| :-: | :--- | :--- | :---: | :--- |
| **1** | Master → màn eKYC (`AE700`, `/users/149?tab=ekyc`): PII bị che/mask trên UI + nút `コピー` hoạt động | Toàn bộ 6 trường PII (`氏名`, `生年月日`, `住所`, `有効期限`, `カード種別`, `免許証番号`) đều đã bị **che/mask hoàn toàn trên UI** (không lộ plaintext) và có đủ 6 nút `コピー`. | **PASS** | `evidence/AE700/evidence_AE700_SURREALDOLLS-13319_MaskCopy_STG_PASS_20261217.png` |
| **2** | Response Headers `GET /api/v1/user/149/ekyc-detail` (`200 OK`) | Có đủ `cache-control: no-store, private` và `pragma: no-cache`. | **PASS** | `evidence/AE700/evidence_AE700_SURREALDOLLS-13319_MaskCopy_STG_PASS_20261217.png` |
| **3** | Master → phân quyền role (`users.verification`) | Không cho gán cho `ADMIN`/`STAFF`; cơ chế auto-reconcile Firestore `admin_access_roles` đã hoạt động thực tế trên STG (xác nhận qua Bước 4). | **PASS** | `evidence/AE700/evidence_AE700_SURREALDOLLS-13319_RolePerm_STG_PASS_20261215.png` |
| **4** | `管理者` (`adm1133`) & `監視員` (`staff1133`) vào `/users/149?tab=ekyc` / gọi API `ekyc-detail` | Cả 2 role đều **ẩn tab `認証` (eKYC)** trên UI và gọi `GET /api/v1/user/149/ekyc-detail` đều bị chặn **HTTP `403 Forbidden`** (`{"detail":"この操作を行う権限がありません。"}`). | **PASS** | `evidence/AE700/evidence_AE700_SURREALDOLLS-13319_RBAC_STG_PASS_20261217.png` |
| **5** | Audit log khi xem eKYC | Admin STG không có màn Activity Log → Bỏ qua theo hướng dẫn ticket. | **N/A** | - |
