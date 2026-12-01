# BÁO CÁO XÁC MINH LỖI / CR TICKET SURREALDOLLS-15319
## [AD301][FE][CR] - Hiển thị label 「認証待ち：{新メールアドレス}」 khi đổi email chờ xác thực PEM4
### Áp dụng: Master Agent Policy (`GEMINI.md`) & Trụ cột 6 (`Universal_Rules/06_bug_reporting_rule.md`)

---

## 1. THÔNG TIN TỔNG QUAN

- **Ticket ID:** [SURREALDOLLS-15319](https://issoh.backlog.com/view/SURREALDOLLS-15319)
- **Ticket Phụ thuộc (BE):** [SURREALDOLLS-13245](https://issoh.backlog.com/view/SURREALDOLLS-13245) (`[AD301 / BB101 / BB300] Đổi メールアドレス phải xác thực qua mail PEM4 gửi tới email mới` — Trạng thái hiện tại: `WaitBuid(Dev)`, Assignee: `Mume_ナム（バックエンド）`)
- **Màn hình / Phân hệ:** `AD301` — Agency Manage: Agency Detail / Update (`事務所詳細`)
- **Môi trường định tuyến:** **DEV** (URL: `https://admin-dev.surrealdolls.com/agencies/detail/265?tab=detail`)
- **Tài khoản kiểm thử:** Master Admin `admin@admin.com` (HTTP Basic Auth: `suriaru` / `suriaru`)
- **Dữ liệu kiểm thử (Self-Seeded):** Agency ID `265` (`事務所名`: `QA15319_12011520` / `事務所ID`: `qa15319t12011520` / Email gốc: `qa15319.old.12011520@example.com`)
- **Trạng thái Backlog tiếp nhận:** `Need Verify (Dev)`
- **Thời lượng ước tính (Est):** `0.30h` (18 phút — Logic/CR E2E + cô lập lỗi BE)
- **Thời lượng thực tế (Actual):** `0.30h` (18 phút)
- **Tester:** `NgaDTP` / `Antigravity QA`
- **Ngày kiểm tra:** `01/12/2026`
- **Kết luận:** **BLOCKED (CHƯA THỂ VERIFY E2E TRÊN DEV — PHỤ THUỘC BE `SURREALDOLLS-13245` / CỜ `AGENCY_OWNER_EMAIL_CHANGE_ENABLED=False`)**

---

## 2. BẢNG CÁC BƯỚC TÁI HIỆN (STEPS TO REPRODUCE — SECTION 5.0)

| # | Hành động (Action) | Dữ liệu đầu vào (Input Data) | Trạng thái tiền điều kiện |
| :--- | :--- | :--- | :--- |
| **1** | Mở trình duyệt, truy cập URL đăng nhập DEV Admin | `https://admin-dev.surrealdolls.com/sign-in/` | HTTP Basic Auth: `suriaru` / `suriaru` |
| **2** | Đăng nhập bằng tài khoản Master Admin | `admin@admin.com` / `!Ch4ng3Th1sP4ssW0rd!1` | Tài khoản có quyền Master Admin (`マスター`) |
| **3** | Tạo 1 Agency test tạm qua `AD200` (`事務所登録`) | Name: `QA15319_12011520`, ID: `qa15319t12011520`, Logo: `sample_500kb.png`, Owner: `QA Tester`, Phone: `0312345678`, Email: `qa15319.old.12011520@example.com` | Không tác động đến Agency dùng chung trên DEV |
| **4** | Mở chi tiết Agency vừa tạo (`AD301`) | `https://admin-dev.surrealdolls.com/agencies/detail/265?tab=detail` | Kiểm tra Baseline (`pending_email: null`) |
| **5** | Sửa ô `メールアドレス` sang email mới chưa đăng ký | `qa15319.new1.12011520@example.com` | Email hợp lệ chuẩn CMR42 |
| **6** | Nhấn nút `保存` và quan sát Network / UI | Click button `保存` | Bắt `PATCH /api/v1/agency/265/` và `GET /api/v1/agency/265/` |
| **7** | *(Cô lập lỗi)* Reload trang, giữ nguyên email cũ, chỉ sửa `オーナー名` và nhấn `保存` | `QA Tester` → `QA Tester 2` | Xác nhận `PATCH` không đổi email hoạt động bình thường |

---

## 3. KẾT QUẢ ĐỐI SOÁT CHI TIẾT TRÊN LIVE DEV

| STT | Tiêu chí kiểm thử | Đặc tả kỳ vọng (Expected) | Thực tế trên live DEV (Actual) | Đánh giá |
| :-: | :--- | :--- | :--- | :---: |
| **1** | **Baseline khi `pending_email = null`** | `GET /api/v1/agency/265/` trả `pending_email: null`; cạnh ô `メールアドレス` **KHÔNG** hiển thị nhãn `認証待ち：` | `GET /api/v1/agency/265/` trả HTTP `200` với `"pending_email": null`; DOM không có nhãn `認証待ち：` | **PASS** |
| **2** | **Đổi `メールアドレス` trên AD301 & hiển thị label `認証待ち：{新メールアドレス}`** | `PATCH /api/v1/agency/265/` trả HTTP `200`; `GET` trả `pending_email`; cạnh ô email hiển thị `「認証待ち：qa15319.new1.12011520@example.com」`, ô input giữ nguyên email cũ | `PATCH /api/v1/agency/265/` trả **HTTP 503** (`{"detail":"サービスは一時的に利用できません。しばらくしてから再試行してください。"}`), Toast báo `サーバーエラーが発生しました。`. Không gọi lại `GET`, không tạo được trạng thái `pending_email` | **BLOCKED** |
| **3** | **Reload F5 giữ nguyên nhãn / Đổi email lần 2 / Hủy yêu cầu đổi email** | Nhãn giữ nguyên sau F5; cập nhật khi đổi sang email thứ 3; biến mất khi nhập lại email gốc | Không thể thực thi do bước 2 bị chặn bởi BE HTTP 503 | **BLOCKED** |
| **4** | **Kiểm tra cô lập (Non-email `PATCH`)** | Sửa trường khác (`オーナー名`: `QA Tester` → `QA Tester 2`) không đổi email phải lưu thành công | `PATCH /api/v1/agency/265/` trả **HTTP 200** (`{"detail":"正常に更新されました。"}`), Toast hiển thị `正常に更新されました。` | **PASS** |

---

## 4. PHÂN TÍCH NGUYÊN NHÂN KỸ THUẬT (ROOT CAUSE OF BLOCKER)

- **API Log thực tế khi đổi email trên DEV:**
  ```json
  // PATCH https://api-admin-dev.surrealdolls.com/api/v1/agency/265/
  // HTTP Status: 503 Service Unavailable
  {
    "detail": "サービスは一時的に利用できません。しばらくしてから再試行してください。"
  }
  ```
- **API Log thực tế khi tải Baseline (`GET`) & khi cập nhật không đổi email (`PATCH`):**
  ```json
  // GET https://api-admin-dev.surrealdolls.com/api/v1/agency/265/ -> HTTP 200
  {
    "id": 265,
    "name": "QA15319_12011520",
    "agency_code": "qa15319t12011520",
    "status": 1,
    "contact_name": "QA Tester",
    "contact_phone": "0312345678",
    "contact_email": "qa15319.old.12011520@example.com",
    "pending_email": null
  }
  // PATCH https://api-admin-dev.surrealdolls.com/api/v1/agency/265/ (chỉ đổi contact_name) -> HTTP 200
  { "detail": "正常に更新されました。" }
  ```
- **Nguyên nhân xác nhận qua ticket phụ thuộc [SURREALDOLLS-13245](https://issoh.backlog.com/view/SURREALDOLLS-13245):**
  - PR BE `#2592` của `SURREALDOLLS-13245` đã thêm cờ `AGENCY_OWNER_EMAIL_CHANGE_ENABLED` với giá trị mặc định **`False`** (`config.py:144`). Khi cờ này tắt, hành động đổi email tại `AD301` / `BB101` chủ động trả **HTTP 503**.
  - Hiện tại `SURREALDOLLS-13245` vẫn đang ở trạng thái **`WaitBuid(Dev)`** (chờ `Mume_ナム（バックエンド）` triển khai đầy đủ & bật cờ `AGENCY_OWNER_EMAIL_CHANGE_ENABLED=true` trên DEV).
  - Do đó, đây là **Tier 3 True Blocker (phụ thuộc cấu hình môi trường BE)** — chưa đủ điều kiện nghiệm thu E2E `SURREALDOLLS-15319` trên DEV (không được phép đánh `Pass` bằng mock theo nguyên tắc No Execution, No Pass).
- **Lưu ý dữ liệu tạm:** Agency test `265` (`QA15319_12011520`) hiện vẫn còn trên DEV (sẽ xóa dọn khi verify lại sau khi BE bật cờ).
- **Cập nhật Re-check lúc `16:03:05` (01/12/2026) sau khi BE báo đã build:**
  - Thử lại `PATCH https://api-admin-dev.surrealdolls.com/api/v1/agency/265/` với `contact_email = "qa15319.new1.12011520@example.com"` $\rightarrow$ **VẪN trả HTTP 503** (`{"detail":"サービスは一時的に利用できません。しばらくしてから再試行してください。"}`, `x-request-id: fe4ea5ae-5740-4280-b811-e9fd6f27c37f`, `date: Tue, 01 Dec 2026 09:03:05 GMT`).
  - Xác nhận BE đã build code lên DEV nhưng **chưa bật biến môi trường `AGENCY_OWNER_EMAIL_CHANGE_ENABLED=true`** trên server DEV.

---

## 5. BẰNG CHỨNG KIỂM THỬ (EVIDENCE — HIGHLIGHT 3PX)

1. **Case 1 — Baseline `pending_email: null` (PASS):**
   - [evidence_AD301_SURREALDOLLS-15319_DEV_PASS_baseline_no_pending_email.png](file:///home/nga/Documents/SurrealDoll/evidence/AD301/evidence_AD301_SURREALDOLLS-15319_DEV_PASS_baseline_no_pending_email.png)
2. **Case 2 — Đổi `メールアドレス` trên AD301 gặp HTTP 503 (BLOCKED):**
   - [evidence_AD301_SURREALDOLLS-15319_DEV_BLOCKED_email_change_http503.png](file:///home/nga/Documents/SurrealDoll/evidence/AD301/evidence_AD301_SURREALDOLLS-15319_DEV_BLOCKED_email_change_http503.png)
3. **Case 4 — Cô lập sửa `オーナー名` không đổi email thành công HTTP 200 (PASS):**
   - [evidence_AD301_SURREALDOLLS-15319_DEV_PASS_non_email_patch_200.png](file:///home/nga/Documents/SurrealDoll/evidence/AD301/evidence_AD301_SURREALDOLLS-15319_DEV_PASS_non_email_patch_200.png)

---

## 6. ĐỀ XUẤT HÀNH ĐỘNG & MẪU COMMENT BACKLOG

> [!CAUTION]
> **NGHIÊM CẤM TỰ ĐỔI TRẠNG THÁI TRÊN BACKLOG:** Agent chỉ ghi nhận báo cáo tại local & conversation để Tester chủ động cập nhật trên Backlog.

- **Đề xuất trạng thái Backlog:** Giữ nguyên **`Need Verify (Dev)`** (hoặc chuyển lại **`WaitBuid(Dev)`** chờ đồng bộ cùng `SURREALDOLLS-13245`), gắn comment báo **BLOCKED** do DEV chưa bật cờ `AGENCY_OWNER_EMAIL_CHANGE_ENABLED=true`.
- **Actual Hours đề xuất:** `+0.30h`

### Mẫu Comment Copy Lên Ticket `SURREALDOLLS-15319`:
```markdown
Đã tiến hành kiểm tra xác minh trên môi trường **DEV** (`https://admin-dev.surrealdolls.com/agencies/detail/265?tab=detail`):
- **Kết quả:** **BLOCKED (chưa thể verify E2E luồng hiển thị label `認証待ち：{新メールアドレス}` trên DEV)**
  + **Baseline (`pending_email: null`):** PASS — `GET /api/v1/agency/265/` trả HTTP 200 (`"pending_email": null`), cạnh ô `メールアドレス` không hiển thị label `認証待ち`.
  + **Đổi `メールアドレス` sang email mới (`qa15319.new1.12011520@example.com`) & bấm `保存`:** Bị chặn bởi **HTTP 503** từ BE (`PATCH /api/v1/agency/265/` → `{"detail":"サービスは一時的に利用できません。しばらくしてから再試行してください。"}`), UI báo toast `サーバーエラーが発生しました。`.
  + **Cô lập:** Cập nhật trường khác (`オーナー名`) không đổi email trả HTTP 200 (`正常に更新されました。`) bình thường → xác nhận HTTP 503 phát sinh do cờ `AGENCY_OWNER_EMAIL_CHANGE_ENABLED` đang là `False` trên DEV (đang theo dõi tại ticket phụ thuộc `SURREALDOLLS-13245`, hiện ở trạng thái `WaitBuid(Dev)`).
- **Bằng chứng đính kèm:**
  + `evidence_AD301_SURREALDOLLS-15319_DEV_PASS_baseline_no_pending_email.png`
  + `evidence_AD301_SURREALDOLLS-15319_DEV_BLOCKED_email_change_http503.png`
  + `evidence_AD301_SURREALDOLLS-15319_DEV_PASS_non_email_patch_200.png`
- **Đề xuất:** Nhờ BE hoàn tất deploy `SURREALDOLLS-13245` và bật `AGENCY_OWNER_EMAIL_CHANGE_ENABLED=true` trên DEV để QA tiếp tục verify E2E `SURREALDOLLS-15319`.
- **Actual Time:** 0.30h
```
