# BÁO CÁO LỖI KIỂM THỬ THỦ CÔNG (ROUND 1 - DEV) — MÀN HÌNH `AS300` (`交換レート`)

- **Môi trường kiểm thử:** DEV Admin (`https://admin-dev.surrealdolls.com/exchange-rate`) & DEV Admin API (`https://api-admin-dev.surrealdolls.com/api/v1/exchange/`)
- **Ticket Test tham chiếu:** [`SURREALDOLLS-15166`](https://issoh.backlog.com/view/SURREALDOLLS-15166) (`[AS300] Exchange Rate - Test`)
- **Ngày thực thi:** `2026/12/01` · **Tester:** `NgaDTP` (AI QA Agent)
- **Tổng hợp kết quả Round 1 (DEV):** **53 TCs** | **`47 Pass`** | **`5 Fail`** | **`1 Blocked / Not Run`** *(52/52 ảnh bằng chứng độc lập 1-to-1 đã vượt qua Gate 4 SHA256)*

---

## 1. BẢNG TỔNG HỢP LỖI PHÁT HIỆN (FAIL SUMMARY TABLE)

| STT | Mã Bug | Mã Test Case | Phân Vùng | Tiêu Đề Lỗi | Mức Độ (Severity) | Trạng Thái | Ngày Phát Hiện |
| :---: | :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| 1 | [`SURREALDOLLS-15400`](https://issoh.backlog.com/view/SURREALDOLLS-15400) *(BE CR)*<br>[`SURREALDOLLS-15401`](https://issoh.backlog.com/view/SURREALDOLLS-15401) *(FE CR)* | `[AS300-28]`, `[AS300-29]`, `[AS300-30]`, `[AS300-39]` | DB + BE + FE (Spec 27/11) | Thiếu dòng 4 `ファミリア売上報酬分配率 70%` (`exchange_type = 3`) trên API/UI và bảng `exchange_settings` DEV đang lưu `value = 1` (100%) thay vì `0.7` (70%) | **Major** | Open | 2026/12/01 |
| 2 | [`SURREALDOLLS-15472`](https://issoh.backlog.com/view/SURREALDOLLS-15472) *(Đã log trên Backlog)* | `[AS300-42]` | Backend API (Security) | API `PUT /api/v1/exchange/` với role `マスター` chưa bị khoá trả `403` (thực tế trả `422` khi gửi `{}`) | **Major** | Open | 2026/12/01 |

---

## 2. CHI TIẾT BÁO CÁO LỖI (DETAILED BUG REPORTS)

### `[BUG-1]` [AS300] [DB+BE+FE] Thiếu dòng 4 `ファミリア売上報酬分配率 70%` (`exchange_type = 3`) theo cập nhật Spec ngày 27/11/2026

- **Mã Test Case liên quan:** `[AS300-28]`, `[AS300-29]`, `[AS300-30]`, `[AS300-39]`
- **Mức độ nghiêm trọng (Severity):** Major
- **Môi trường:** DEV (`https://admin-dev.surrealdolls.com/exchange-rate`, `https://api-admin-dev.surrealdolls.com/api/v1/exchange/`)
- **Các bước tái hiện:**
  1. Đăng nhập Admin DEV (`admin@admin.com`).
  2. Truy cập Sidebar `売上管理 › 交換レート` (`/exchange-rate`).
  3. Quan sát danh sách các dòng tỉ giá trong card `GOLD 交換レート` và kiểm tra response của API `GET /api/v1/exchange/`.
  4. (Kiểm tra phía FE): Mock response `GET /api/v1/exchange/` bổ sung `{"id": 3, "exchange_type": 3, "value": 0.725}` và reload trang.
- **Kết quả kỳ vọng (theo Spec Tab `AS300` cập nhật 27/11/2026):**
  - API `GET /api/v1/exchange/` trả về đủ 4 tỉ giá gồm `exchange_type = 1, 2, 6` và `exchange_type = 3` (`0.7` → `70%`).
  - UI hiển thị đủ 4 dòng, trong đó Dòng 4 là `ファミリア売上報酬分配率` | `70%` | `ファミリア売上のうちライバー報酬とする割合（固定）` (chỉ 1 dòng, không tách `日本 / 日本外`, không cho sửa).
- **Kết quả thực tế:**
  - **BE:** `GET /api/v1/exchange/` chỉ trả về 3 phần tử:
    ```json
    [
      {"id":1,"exchange_type":1,"value":1},
      {"id":2,"exchange_type":2,"value":1},
      {"id":6,"exchange_type":6,"value":1}
    ]
    ```
  - **FE:** Chỉ render đúng 3 dòng (`P/GP → G`, `G → P`, `G → 円`). Kể cả khi mock API trả kèm `exchange_type = 3` (`value: 0.725`), FE vẫn không hiển thị Dòng 4.
  - **Nguyên nhân gốc (Root Cause):** Cả BE (`SURREALDOLLS-15164`) và FE (`SURREALDOLLS-15165`) đã hoàn thành ngày 26/11 theo bản Spec ngày 24/11 (3 dòng) trước khi Kou bổ sung yêu cầu Dòng 4 ngày 27/11/2026. Cần PM/BA xác nhận phạm vi đưa vào release `0212` hay tách phase sau.
- **Bằng chứng đính kèm (Highlight 3px đỏ):**
  - `[AS300-28]` (UI thiếu dòng 4): [evidence_AS300_AS300-28_DEV_FAIL_20261201.png](../../evidence/AS300/evidence_AS300_AS300-28_DEV_FAIL_20261201.png)
  - `[AS300-29]` (API thiếu `exchange_type = 3`): [evidence_AS300_AS300-29_DEV_FAIL_20261201.png](../../evidence/AS300/evidence_AS300_AS300-29_DEV_FAIL_20261201.png)
  - `[AS300-30]` (FE không render kể cả khi mock `type = 3`): [evidence_AS300_AS300-30_DEV_FAIL_20261201.png](../../evidence/AS300/evidence_AS300_AS300-30_DEV_FAIL_20261201.png)
  - `[AS300-39]` (Đối soát trực tiếp PostgreSQL DEV `exchange_settings`): [evidence_AS300_AS300-39_DEV_FAIL_20261201.png](../../evidence/AS300/evidence_AS300_AS300-39_DEV_FAIL_20261201.png)
  - **Kết quả truy vấn SQL Read-Only (`SELECT * FROM exchange_settings ORDER BY exchange_type;`):**
    - **DEV (`surreal` / `15432`):** `type=1: 1` (OK), `type=2: 1` (OK), **`type=3: 1` (LỆCH — Spec chốt `0.7` = `70%`)**, `type=6: 1` (OK); các loại ẩn `type=4: 1`, `type=5: 2`, `type=7: 1`, `type=8: 1`.
    - **Cảnh báo bổ sung STG (`surreal_stg` / `15433`):** `type=1: 1`, **`type=2: 0`**, **`type=3: 0`**, `type=6: 1` → khi BE `SURREALDOLLS-15164` deploy STG bắt buộc chạy seed `1/1/1` (và `0.7` cho `type=3`)!

---

### `[SURREALDOLLS-15472]` [AS300] [BE Security] API `PUT /api/v1/exchange/` chưa bị khoá trả `403` cho role `マスター`

- **Mã Test Case liên quan:** `[AS300-42]`
- **Ticket Backlog đã tồn tại:** [`SURREALDOLLS-15472`](https://issoh.backlog.com/view/SURREALDOLLS-15472) (`Open`)
- **Mức độ nghiêm trọng (Severity):** Major
- **Môi trường:** DEV Admin API (`https://api-admin-dev.surrealdolls.com/api/v1/exchange/`)
- **Các bước tái hiện:**
  1. Đăng nhập tài khoản Master Admin (`admin@admin.com`) lấy Bearer token hợp lệ.
  2. Gửi request an toàn `PUT https://api-admin-dev.surrealdolls.com/api/v1/exchange/` kèm `Authorization: Bearer <token>` và body rỗng `{}` (không làm thay đổi dữ liệu DB).
- **Kết quả kỳ vọng (theo Spec Mục 4 & `SURREALDOLLS-14408` chốt 27/11/2026):**
  - BE khoá hoàn toàn endpoint `PUT /api/v1/exchange/` và trả về HTTP **`403 Forbidden`** (`CMMSG5: この操作を行う権限がありません。`) cho mọi vai trò kể cả `マスター`.
- **Kết quả thực tế:**
  - Endpoint vẫn đi qua bước kiểm tra quyền và vào tầng Pydantic schema validation, trả về **HTTP `422 Unprocessable Entity`**:
    ```json
    {"detail":[{"type":"missing","loc":["body","settings"],"msg":"ExchangeUpdateRequest.settingsは空欄にできません。","input":{}}]}
    ```
- **Bằng chứng đính kèm (Highlight 3px đỏ):**
  - `[AS300-42]`: [evidence_AS300_AS300-42_DEV_FAIL_20261201.png](../../evidence/AS300/evidence_AS300_AS300-42_DEV_FAIL_20261201.png)

---

## 3. DANH SÁCH 1 CA `BLOCKED` CÒN LẠI (TIER 3 TRUE BLOCKER — CẦN HỖ TRỢ TIỀN ĐỀ)

| Mã TC | Lý do kỹ thuật bị chặn (Blocked) | Đề xuất xử lý |
| :---: | :--- | :--- |
| `[AS300-38]` *(Row 46 trên Sheet)* | Cần Dev cập nhật tạm giá trị bảng `exchange_settings` trên Master DB DEV (QA chỉ dùng quyền Read-Only theo Guardrail #8). | Phối hợp Dev kiểm chứng 1 lần trên DEV rồi trả seed `1/1/1` (hoặc xác nhận chạy qua `PUT /api/v1/exchange/` tạm thời). |

---

## 4. GHI CHÚ QUAN SÁT THÊM (UI MINOR OBSERVATION)

- Ở màn hình chuẩn Desktop (`1280x800` / `1366x768` / `1920x1080`), Dòng 1 (`交換レート P/GP → G`) hiển thị **thẳng hàng ngang** với Dòng 2 & 3 (`[AS300-23]` **PASS** — xem [evidence_AS300_AS300-23_DEV_PASS_20261201.png](../../evidence/AS300/evidence_AS300_AS300-23_DEV_PASS_20261201.png)). Riêng ở độ rộng hẹp `~1024px` (khi Sidebar đang mở), câu mô tả Dòng 1 tự động xuống dòng dưới hộp `1P = 1G` do flex-wrap.

---

## 5. KẾT QUẢ RETEST ROUND 2 (DEV & STG CHECK — 2026/12/04)

- **Ngày thực thi:** `2026/12/04` · **Môi trường chính:** DEV Admin (`https://admin-dev.surrealdolls.com/exchange-rate`, `https://api-admin-dev.surrealdolls.com/api/v1/exchange/`) · **Tester:** `NgaDTP` (AI QA Agent)
- **Tổng hợp kết quả Round 2 (5 ca Fail từ Round 1):** **`0 Pass` | `5 Fail`** *(Cả 5 ảnh bằng chứng độc lập 1-to-1 highlight 3px đã vượt qua Gate 4 SHA256 và được ghi vào cột Round 2 `M:Q` trên Sheet `AS300`)*

### 5.1. Bảng kết quả chi tiết 5 Test Case Retest (DEV Live)

| Mã TC | Dòng Sheet | Kết quả R1 | Kết quả R2 (DEV) | Ticket Backlog & Trạng thái | Kết quả thực tế Live (2026/12/04) | Bằng chứng (Highlight 3px) |
| :--- | :---: | :---: | :---: | :--- | :--- | :--- |
| `[AS300-28]` | `36` | `Fail` | **`Fail`** | [`SURREALDOLLS-15401`](https://issoh.backlog.com/view/SURREALDOLLS-15401) (`Open`, FE CR, Due `Dec 8, 2026`) | UI DEV vẫn chỉ render **3 dòng** (`P/GP → G`, `G → P`, `G → 円`), thiếu dòng 4 `ファミリア売上報酬分配率 70%`. | [evidence_AS300_AS300-28_DEV_R2_FAIL_20261204.png](../../evidence/AS300/evidence_AS300_AS300-28_DEV_R2_FAIL_20261204.png) |
| `[AS300-29]` | `37` | `Fail` | **`Fail`** | [`SURREALDOLLS-15400`](https://issoh.backlog.com/view/SURREALDOLLS-15400) (`Open`, BE CR, Milestone `1612 (T4) - Release`) | `GET /api/v1/exchange/` trả HTTP `200` nhưng vẫn chỉ có 3 phần tử (`exchange_type`: `1, 2, 6` đều `value: 1`), thiếu `exchange_type = 3`. | [evidence_AS300_AS300-29_DEV_R2_FAIL_20261204.png](../../evidence/AS300/evidence_AS300_AS300-29_DEV_R2_FAIL_20261204.png) |
| `[AS300-30]` | `38` | `Fail` | **`Fail`** | [`SURREALDOLLS-15401`](https://issoh.backlog.com/view/SURREALDOLLS-15401) (`Open`, FE CR, Due `Dec 8, 2026`) | Khi mock `GET /api/v1/exchange/` trả thêm `{"id":3,"exchange_type":3,"value":0.725}`, FE DEV vẫn chỉ render 3 dòng, không hiển thị `72.5%`. | [evidence_AS300_AS300-30_DEV_R2_FAIL_20261204.png](../../evidence/AS300/evidence_AS300_AS300-30_DEV_R2_FAIL_20261204.png) |
| `[AS300-39]` | `47` | `Fail` | **`Fail`** | [`SURREALDOLLS-15400`](https://issoh.backlog.com/view/SURREALDOLLS-15400) (`Open`, BE CR, Milestone `1612 (T4) - Release`) | API DEV vẫn thiếu `exchange_type = 3`. **SQL Read-Only đã chạy lại (09:33, tunnel đã mở):** DEV `type=1:1, 2:1, 3:1 (Spec 0.7 → LỆCH), 4:1, 5:2, 6:1, 7:1, 8:1`; STG `type=1:1, 2:1 (đã fix theo 15553), 3:0 (LỆCH), 4:0, 5:0, 6:1, 7:0, 8:0`. | [evidence_AS300_AS300-39_DEV_R2_FAIL_20261204.png](../../evidence/AS300/evidence_AS300_AS300-39_DEV_R2_FAIL_20261204.png) |
| `[AS300-42]` | `51` | `Fail` | **`Fail`** | [`SURREALDOLLS-15472`](https://issoh.backlog.com/view/SURREALDOLLS-15472) (`Open`, BE Bug, Due `Dec 7, 2026`) | Master Admin (`admin@admin.com`, role `マスター`) gọi an toàn `PUT /api/v1/exchange/` với body `{}` vẫn trả **HTTP `422`** (`ExchangeUpdateRequest.settingsは空欄にできません。`) thay vì **`403 Forbidden`**. | [evidence_AS300_AS300-42_DEV_R2_FAIL_20261204.png](../../evidence/AS300/evidence_AS300_AS300-42_DEV_R2_FAIL_20261204.png) |

### 5.2. Chi tiết Log API DEV & Trạng thái kiểm tra STG (2026/12/04)

- **DEV Live `GET https://api-admin-dev.surrealdolls.com/api/v1/exchange/` (`HTTP 200`):**
  ```json
  [{"id":1,"exchange_type":1,"value":1},{"id":2,"exchange_type":2,"value":1},{"id":6,"exchange_type":6,"value":1}]
  ```
- **DEV Live Safe `PUT https://api-admin-dev.surrealdolls.com/api/v1/exchange/` với `{}` (`HTTP 422`):**
  ```json
  {"detail":[{"type":"missing","loc":["body","settings"],"msg":"ExchangeUpdateRequest.settingsは空欄にできません。","input":{}}]}
  ```
- **Kiểm tra Read-Only STG (`https://admin-stg.surrealdolls.com/sign-in`):**
  - Tài khoản cấu hình trong `TEST_CONFIG.md` (`admin@admin.com` / `!Ch4ng3Th1sP4ssW0rd!1`) khi gọi `POST https://api-admin-stg.surrealdolls.com/api/v1/auth/login/` ngày `2026/12/04` trả **HTTP `401`** (`メールアドレス・IDまたはパスワードが一致しません。もう一度入力してください。`).
  - Ticket liên quan trên STG [`SURREALDOLLS-15553`](https://issoh.backlog.com/view/SURREALDOLLS-15553) (`[BUG] - [K601 GOLD][BE][STG]`, DB STG trước đó có `exchange_type=2 = 0.0`) hiện ở trạng thái **`Need Verify (STG)`**, cần cập nhật mật khẩu STG Admin mới (hoặc mở SSM Tunnel `15433`) để xác thực trực tiếp trên STG.
