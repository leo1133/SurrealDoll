# BÁO CÁO XÁC MINH LỖI TICKET SURREALDOLLS-15240
## [BUG] - [AD302] - Sort 加入日時 không đúng: đang gửi sort_field=updated_at thay vì ngày gia nhập
### Áp dụng: Master Agent Policy (GEMINI.md) & Trụ cột 6 (06_bug_reporting_rule.md)

---

## 1. THÔNG TIN TỔNG QUAN

- **Ticket ID:** [SURREALDOLLS-15240](https://issoh.backlog.com/view/SURREALDOLLS-15240)
- **Màn hình / Phân hệ:** `AD302` - 事務所詳細 - ライバー一覧 (Agency Manage - Agency Streamer List)
- **Môi trường định tuyến:** **STG** (URL: `https://admin-stg.surrealdolls.com/agencies/detail/4?tab=list-streamer`, Agency: `Agency Huyen` / `AgencyHuyen2026`, ID: `4`)
- **Tài khoản kiểm thử:** Admin `admin@admin.com` (HTTP Basic Auth: `suriaru` / `suriaru`)
- **Trạng thái Backlog tiếp nhận:** `Need Verify (STG)`
- **Thời lượng ước tính (Est):** `0.25h` (15 phút — bug Logic + API + 2p tổng hợp báo cáo)
- **Thời lượng thực tế (Actual):** `0.20h` (12 phút)
- **Tester:** `Mume_ガー（テスター）` / `Antigravity QA`
- **Ngày kiểm tra:** `02/12/2026`
- **Kết luận:** **FAIL (CHƯA ĐƯỢC SỬA TRÊN STG / REOPEN TICKET)**

---

## 2. KẾT QUẢ ĐỐI SOÁT CHI TIẾT

| Tiêu chí | Đặc tả kỳ vọng (Expected) | Thực tế trên live STG (Actual) | Đánh giá |
| :--- | :--- | :--- | :---: |
| **API Request — Sort DESC (`↓`)** | `GET /api/v1/agency/list/4?...&sort_field=agency_join_at&sort_order=desc` (HTTP `200 OK`) | `GET https://api-admin-stg.surrealdolls.com/api/v1/agency/list/4?keyword=&items_per_page=10&page=1&sort_field=updated_at&sort_order=desc` (HTTP `200 OK`) — **vẫn gửi `sort_field=updated_at`** | **FAIL** |
| **Thứ tự UI — Sort DESC (`↓`)** | Sắp xếp đúng theo `加入日時` mới nhất → cũ nhất:<br>1. `2026/11/30 11:24` (ID 121)<br>2. `2026/11/27 15:12` (ID 98)<br>3. `2026/11/27 13:59` (ID 103)<br>4. `2026/11/27 13:48` (ID 131) | Hiển thị sai thứ tự (`申請中` bị đẩy xuống cuối / sort theo `updated_at`):<br>1. `2026/11/30 11:24` (ID 121, 所属済み)<br>2. `2026/11/27 13:59` (ID 103, 所属済み)<br>3. `2026/11/27 13:48` (ID 131, 所属済み)<br>4. **`2026/11/27 15:12` (ID 98, 申請中)** ← mới hơn dòng 2 & 3 | **FAIL** |
| **API Request — Sort ASC (`↑`)** | `GET /api/v1/agency/list/4?...&sort_field=agency_join_at&sort_order=asc` (HTTP `200 OK`) | `GET https://api-admin-stg.surrealdolls.com/api/v1/agency/list/4?keyword=&items_per_page=10&page=1&sort_field=updated_at&sort_order=asc` (HTTP `200 OK`) — **vẫn gửi `sort_field=updated_at`** | **FAIL** |
| **Thứ tự UI — Sort ASC (`↑`)** | Sắp xếp đúng theo `加入日時` cũ nhất → mới nhất:<br>1. `2026/11/27 13:48` (ID 131)<br>2. `2026/11/27 13:59` (ID 103)<br>3. `2026/11/27 15:12` (ID 98)<br>4. `2026/11/30 11:24` (ID 121) | Hiển thị sai thứ tự:<br>1. `2026/11/27 13:48` (ID 131, 所属済み)<br>2. `2026/11/27 13:59` (ID 103, 所属済み)<br>3. `2026/11/30 11:24` (ID 121, 所属済み)<br>4. **`2026/11/27 15:12` (ID 98, 申請中)** ← cũ hơn dòng 3 | **FAIL** |

---

## 3. NGUYÊN NHÂN KỸ THUẬT (ROOT CAUSE ANALYSIS)

- **Bản chất lỗi quan sát được trên live STG:**
  1. **Front-end STG (`https://admin-stg.surrealdolls.com`) vẫn đang gửi `sort_field=updated_at`** ở cả 2 chiều `desc` và `asc` khi người dùng click header cột `加入日時` (chưa lên code FE PR `#1878` đổi sang `sort_field=agency_join_at`, hoặc build/deploy STG chưa nhận bản sửa).
  2. **Thứ tự trả về vẫn đang áp dụng hành vi cũ** (sort theo `updated_at` và/hoặc ưu tiên `ACTIVE`/`所属済み` trước `PENDING`/`申請中`), khiến bản ghi `ID 98` (`munt stg`, `申請中`, `2026/11/27 15:12`) bị đẩy xuống cuối cùng ở cả chiều `↓` lẫn chiều `↑`.
- **Log Network thực tế bắt được từ trình duyệt STG:**
  ```http
  GET https://api-admin-stg.surrealdolls.com/api/v1/agency/list/4?keyword=&items_per_page=10&page=1&sort_field=updated_at&sort_order=desc
  HTTP/1.1 200 OK

  GET https://api-admin-stg.surrealdolls.com/api/v1/agency/list/4?keyword=&items_per_page=10&page=1&sort_field=updated_at&sort_order=asc
  HTTP/1.1 200 OK
  ```
- **Khuyến nghị kiểm tra deploy STG:** Dev vui lòng kiểm tra lại đợt build/deploy lên **STG** xem cả **Admin BE PR `#2613`** và **Admin FE PR `#1878`** đã thực sự được merge & deploy lên môi trường STG chưa (lưu ý BE phải lên trước hoặc cùng lúc với FE để tránh lỗi `400/422` khi FE gửi `sort_field=agency_join_at`).

---

## 4. BẰNG CHỨNG KIỂM THỬ (EVIDENCE)

- **Case 1 — Sort DESC (`↓`) FAIL (Highlight 3px đỏ `#ef4444`):**
  - File: [evidence_AD302_SURREALDOLLS-15240_STG_FAIL_sort_desc.png](file:///Users/ngaphuong/projects/SurrealDoll/evidence/AD302/evidence_AD302_SURREALDOLLS-15240_STG_FAIL_sort_desc.png)
  - SHA256: `6b7336aef354e075fc8e766b951e7ebe97336ebde49186f19acd86b1c8b2b738`
- **Case 2 — Sort ASC (`↑`) FAIL (Highlight 3px đỏ `#ef4444`):**
  - File: [evidence_AD302_SURREALDOLLS-15240_STG_FAIL_sort_asc.png](file:///Users/ngaphuong/projects/SurrealDoll/evidence/AD302/evidence_AD302_SURREALDOLLS-15240_STG_FAIL_sort_asc.png)
  - SHA256: `b3f844d6420ef1ccdcb7398756f90abda7fe7c03e075702966770817960ee303`

---

## 5. HÀNH ĐỘNG TIẾP THEO

- Báo cáo kết quả **FAIL (REOPEN)** chi tiết kèm bằng chứng tại conversation.
- **Đề xuất trạng thái ticket trên Backlog:** Chuyển sang **`Reopen`** / **`In Progress`** (hoặc **`WaitBuid(STG)-PM`** nếu lỗi do chưa deploy lên STG) để Dev kiểm tra lại bản build STG cho cả FE PR `#1878` và BE PR `#2613`.
- **Actual Time:** `+0.20h` (12 phút).
- ⚠️ **Lưu ý:** Agent **KHÔNG** tự ý thay đổi trạng thái hay comment trực tiếp trên Backlog. Tester vui lòng dùng mẫu comment bên dưới để cập nhật thủ công lên Backlog.

---

## 6. LỊCH SỬ RE-VERIFY BỔ SUNG (02/12/2026 — 16:23)

- **Môi trường:** **STG** (`https://admin-stg.surrealdolls.com/agencies/detail/4?tab=list-streamer`, Agency `Agency Huyen` ID `4`, hiện có **5** liver)
- **Trạng thái Backlog lúc kiểm tra:** `Need Verify (STG)` (Assignee đã chuyển sang `Mume_イエン（テスター）` lúc 15:05)
- **Kết quả sau khi hard-refresh:** **VẪN FAIL (CHƯA SỬA TRÊN STG)**
  - **Chiều DESC (`↓`):**
    - Request: `GET https://api-admin-stg.surrealdolls.com/api/v1/agency/list/4?keyword=&items_per_page=10&page=1&sort_field=updated_at&sort_order=desc` (`200 OK`)
    - Thứ tự hiển thị: `2026/12/02 17:55` (ID 11) → `2026/11/30 11:24` (ID 121) → `2026/11/27 13:59` (ID 103) → `2026/11/27 13:48` (ID 131) → **`2026/11/27 15:12` (ID 98, `申請中`)** ← sai thứ tự.
    - Evidence: [evidence_AD302_SURREALDOLLS-15240_STG_FAIL_1623_sort_desc.png](file:///Users/ngaphuong/projects/SurrealDoll/evidence/AD302/evidence_AD302_SURREALDOLLS-15240_STG_FAIL_1623_sort_desc.png)
  - **Chiều ASC (`↑`):**
    - Request: `GET https://api-admin-stg.surrealdolls.com/api/v1/agency/list/4?keyword=&items_per_page=10&page=1&sort_field=updated_at&sort_order=asc` (`200 OK`)
    - Thứ tự hiển thị: `2026/11/27 13:48` (ID 131) → `2026/11/27 13:59` (ID 103) → `2026/11/30 11:24` (ID 121) → `2026/12/02 17:55` (ID 11) → **`2026/11/27 15:12` (ID 98, `申請中`)** ← sai thứ tự.
    - Evidence: [evidence_AD302_SURREALDOLLS-15240_STG_FAIL_1623_sort_asc.png](file:///Users/ngaphuong/projects/SurrealDoll/evidence/AD302/evidence_AD302_SURREALDOLLS-15240_STG_FAIL_1623_sort_asc.png)

---

## 7. MẪU COMMENT CHUẨN ĐỂ COPY LÊN BACKLOG

```markdown
Đã tiến hành xác minh lại lỗi trên môi trường **STG** (URL: `https://admin-stg.surrealdolls.com/agencies/detail/4?tab=list-streamer` — Agency: `Agency Huyen`, ID: `4`):
- **Kết quả:** **FAIL** — Bug **VẪN CÒN TỒN TẠI** trên môi trường STG.
  + **Các bước tái hiện chi tiết (Steps to Reproduce):**
    1. Truy cập URL: `https://admin-stg.surrealdolls.com/sign-in` (Basic Auth: `suriaru` / `suriaru`).
    2. Đăng nhập tài khoản Admin: `admin@admin.com`.
    3. Vào menu `事務所管理` → chọn `Agency Huyen` (ID: `4`) → mở tab `ライバー一覧` (`/agencies/detail/4?tab=list-streamer`).
    4. Click header cột `加入日時` chọn giảm dần (`↓`), sau đó click tiếp chọn tăng dần (`↑`).
    5. Quan sát Network request & thứ tự danh sách hiển thị.
  + **Kết quả kỳ vọng (Expected):**
    - API gửi `sort_field=agency_join_at` (HTTP `200 OK`).
    - Giảm dần (`↓`): `2026/11/30 11:24` → `2026/11/27 15:12` → `2026/11/27 13:59` → `2026/11/27 13:48`.
    - Tăng dần (`↑`): `2026/11/27 13:48` → `2026/11/27 13:59` → `2026/11/27 15:12` → `2026/11/30 11:24`.
  + **Kết quả thực tế (Actual trên STG):**
    - FE vẫn gửi `sort_field=updated_at` ở cả 2 chiều:
      - `GET /api/v1/agency/list/4?keyword=&items_per_page=10&page=1&sort_field=updated_at&sort_order=desc` (`200 OK`)
      - `GET /api/v1/agency/list/4?keyword=&items_per_page=10&page=1&sort_field=updated_at&sort_order=asc` (`200 OK`)
    - Thứ tự cột `加入日時` bị sai ở cả 2 chiều (bản ghi ID `98` `申請中` `2026/11/27 15:12` luôn bị đẩy xuống dòng cuối):
      - Chiều `↓`: `2026/11/30 11:24` → `2026/11/27 13:59` → `2026/11/27 13:48` → `2026/11/27 15:12` (sai).
      - Chiều `↑`: `2026/11/27 13:48` → `2026/11/27 13:59` → `2026/11/30 11:24` → `2026/11/27 15:12` (sai).
- **Nhờ Dev kiểm tra:** Kiểm tra lại xem cả **Admin FE PR #1878** và **Admin BE PR #2613** đã được deploy lên STG chưa.
- **Bằng chứng lỗi:** Đính kèm 2 ảnh highlight đỏ 3px (`evidence_AD302_SURREALDOLLS-15240_STG_FAIL_sort_desc.png`, `evidence_AD302_SURREALDOLLS-15240_STG_FAIL_sort_asc.png`).
- **Trạng thái đề xuất:** **Reopen**
- **Actual Time:** 0.20h
```
