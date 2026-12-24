# BÁO CÁO XÁC MINH LỖI TICKET SURREALDOLLS-15223
## [BUG] [AL100 カラオケ楽曲一覧] Phân trang khi sort: cùng 1 bài xuất hiện ở 2 trang, một số bài không hiển thị
### Áp dụng: Master Agent Policy (`GEMINI.md`) & Trụ cột 6 (`Universal_Rules/06_bug_reporting_rule.md`)

---

## 1. THÔNG TIN TỔNG QUAN

- **Ticket ID:** [SURREALDOLLS-15223](https://issoh.backlog.com/view/SURREALDOLLS-15223)
- **Màn hình / Phân hệ:** `AL100` - カラオケ管理 / カラオケ楽曲一覧 (Karaoke Manage - Karaoke List)
- **Môi trường định tuyến:** **STG** (`https://admin-stg.surrealdolls.com/karaoke` | API: `https://api-admin-stg.surrealdolls.com/api/v1/karaoke-song/`)
- **Tài khoản kiểm thử:** Admin (`admin@admin.com`, HTTP Basic Auth: `suriaru` / `suriaru`)
- **Trạng thái Backlog tiếp nhận:** `Need Verify (STG)`
- **Bản sửa BE tham chiếu:** PR #2637 (`2a4377bf`, deployed `staging@190c4afa`) — bổ sung tie-breaker `KaraokeSong.id` trong `order_by`
- **Thời lượng ước tính (Est):** `0.25h` (15 phút — bug Logic phân trang + 2 phút báo cáo)
- **Thời lượng thực tế (Actual):** `0.20h` (12 phút — thực thi UI live 4 cột sort + đối soát full-scan 3,964 bài qua API STG + chụp 4 ảnh highlight)
- **Tester:** `NgaDTP` / `Antigravity QA`
- **Ngày kiểm tra:** `02/12/2026`
- **Kết luận:** **VERIFIED PASS 100% (ĐÃ SỬA XONG — ĐỀ XUẤT RESOLVED / CLOSED)**

---

## 2. BẢNG STEPS TO REPRODUCE ĐÃ THỰC THI TRÊN STG

| # | Hành động (Action) | Dữ liệu đầu vào (Input Data) | Trạng thái tiền điều kiện |
| :-: | :--- | :--- | :--- |
| 1 | Mở trình duyệt, truy cập URL STG Admin | `https://admin-stg.surrealdolls.com/sign-in` | HTTP Basic Auth `suriaru` / `suriaru` |
| 2 | Đăng nhập tài khoản Admin STG | `admin@admin.com` / `!Ch4ng3Th1sP4ssW0rd!1` | Tài khoản có quyền マスター |
| 3 | Điều hướng đến màn hình `AL100` | Menu `カラオケ管理` → `カラオケ楽曲一覧` (`/karaoke`) | Danh sách tải đủ `全 3,964 件` (397 trang, 10 bài/trang) |
| 4 | Click header cột `変更日時` (tăng dần ASC) và lật liên tiếp trang 1 → 2 → 3 → 4 → 5 | `sort_field=updated_at&sort_order=asc` | Nhiều bài có cùng `updated_at = 2026/10/19 17:16` |
| 5 | Click header cột `作成日時` (tăng dần ASC & giảm dần DESC) và lật liên tiếp trang 1 → 2 → 3 → 4 → 5 | `sort_field=created_at&sort_order=asc/desc` | Nhiều bài có cùng `created_at = 2026/01/22 18:33` và `2026/03/10 19:48` |
| 6 | Kiểm tra hồi quy 2 cột sort còn lại trên UI (`楽曲名`, `選曲番号`) cả ASC/DESC qua trang 1 → 2 → 3 | `song_title`, `song_number` | — |
| 7 | Đối soát toàn bộ 3,964 bài (40 trang × 100 bài/trang) qua API live STG cho `updated_at`, `created_at`, `song_title` | `GET /api/v1/karaoke-song/?page=1..40&items_per_page=100` | So sánh `unique_id_count == total_count (3,964)` và `symmetric_diff == 0` |

---

## 3. KẾT QUẢ ĐỐI SOÁT CHI TIẾT

### 3.1. Kết quả kiểm thử trực tiếp trên UI STG (`https://admin-stg.surrealdolls.com/karaoke`)

| Kịch bản kiểm thử | Phạm vi kiểm tra | Kỳ vọng (Expected) | Thực tế trên STG live (Actual) | Đánh giá |
| :--- | :--- | :--- | :--- | :---: |
| **1. Sort `変更日時` ASC** (Case KH báo: ID `27/40/25/58/65`) | Trang 1 → 5 (50 bài) | 0 bài trùng giữa các trang; các ID `65`, `27`, `25`... mỗi bài chỉ xuất hiện 1 lần | **50/50 unique, 0 trùng lặp.** `65` chỉ ở trang 2; `27` chỉ ở trang 3; `25` chỉ ở trang 4 | **PASS** |
| **2. Sort `変更日時` DESC** | Trang 1 → 3 (30 bài) | 0 bài trùng; tie-breaker UUID `id` giảm dần ổn định khi cùng timestamp | **30/30 unique, 0 trùng lặp.** Các bài cùng `2026-10-19T08:16:59.384166+00:00` xếp giảm dần chặt theo `id` | **PASS** |
| **3. Sort `作成日時` ASC** (Case KH báo: ID `625838/487014/26082/635027/623991/30438/428244`) | Trang 1 → 5 (50 bài) | 0 bài trùng giữa các trang; 7 ID cũ mỗi bài chỉ xuất hiện 1 lần | **50/50 unique, 0 trùng lặp.** `30438` chỉ ở trang 1; `623991`, `635027`, `428244` chỉ ở trang 2; `625838`, `487014`, `26082` chỉ ở trang 3 | **PASS** |
| **4. Sort `作成日時` DESC** | Trang 1 → 5 (50 bài) | 0 bài trùng giữa các trang | **50/50 unique, 0 trùng lặp** | **PASS** |
| **5. Sort `楽曲名` (ASC & DESC)** | Trang 1 → 3 mỗi chiều (60 bài) | 0 bài trùng giữa các trang | **30/30 unique (DESC) & 30/30 unique (ASC), 0 trùng lặp** | **PASS** |
| **6. Sort `選曲番号` (ASC & DESC)** | Trang 1 → 3 mỗi chiều (60 bài) | 0 bài trùng giữa các trang | **30/30 unique (DESC) & 30/30 unique (ASC), 0 trùng lặp** | **PASS** |

### 3.2. Kết quả đối soát toàn bộ 3,964 bài qua API STG Live

Endpoint: `GET https://api-admin-stg.surrealdolls.com/api/v1/karaoke-song/?page={1..40}&items_per_page=100&keyword=&sort_field={field}&sort_order={order}`

| `sort_field` | `sort_order` | Số trang | `total_count` | Tổng bản ghi lấy được | Số `id` duy nhất (Unique) | Số bài trùng (Dup) | Chênh lệch tập hợp so với `updated_at:asc` | Kết luận |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `updated_at` | `asc` | 40 | 3,964 | 3,964 | **3,964** | **0** | 0 | **PASS** |
| `updated_at` | `desc` | 40 | 3,964 | 3,964 | **3,964** | **0** | 0 | **PASS** |
| `created_at` | `asc` | 40 | 3,964 | 3,964 | **3,964** | **0** | 0 | **PASS** |
| `created_at` | `desc` | 40 | 3,964 | 3,964 | **3,964** | **0** | 0 | **PASS** |
| `song_title` | `asc` | 40 | 3,964 | 3,964 | **3,964** | **0** | 0 | **PASS** |

> **Xác nhận không sót bài (Zero Missing Songs):** Phép so sánh tập hợp (`symmetric_difference`) giữa tất cả 5 chiều sort toàn bộ 3,964 bài đều trả về **`0`** — chứng minh 100% không có bài nào bị lặp giữa các trang và không có bài nào bị ẩn/mất khỏi danh sách.

---

## 4. BẰNG CHỨNG KIỂM THỬ (EVIDENCE CÓ HIGHLIGHT 3PX)

- `変更日時` ASC — Page 1 (`1~10`): [evidence_AL100_SURREALDOLLS-15223_STG_PASS_updated_at_asc_p1.png](file:///home/nga/Documents/SurrealDoll/evidence/AL100/evidence_AL100_SURREALDOLLS-15223_STG_PASS_updated_at_asc_p1.png)
- `変更日時` ASC — Page 2 (`11~20`, highlight ID `65`): [evidence_AL100_SURREALDOLLS-15223_STG_PASS_updated_at_asc_p2.png](file:///home/nga/Documents/SurrealDoll/evidence/AL100/evidence_AL100_SURREALDOLLS-15223_STG_PASS_updated_at_asc_p2.png)
- `作成日時` ASC — Page 1 (`1~10`, highlight ID `30438`): [evidence_AL100_SURREALDOLLS-15223_STG_PASS_created_at_asc_p1.png](file:///home/nga/Documents/SurrealDoll/evidence/AL100/evidence_AL100_SURREALDOLLS-15223_STG_PASS_created_at_asc_p1.png)
- `作成日時` ASC — Page 2 (`11~20`, highlight ID `623991 / 635027 / 428244`): [evidence_AL100_SURREALDOLLS-15223_STG_PASS_created_at_asc_p2.png](file:///home/nga/Documents/SurrealDoll/evidence/AL100/evidence_AL100_SURREALDOLLS-15223_STG_PASS_created_at_asc_p2.png)

---

## 5. HÀNH ĐỘNG TIẾP THEO & MẪU COMMENT BACKLOG

> ⚠️ **Lưu ý tuân thủ Rule 06 / Guardrail 10:** Agent KHÔNG tự ý đổi trạng thái ticket trên Backlog. Người dùng vui lòng kiểm tra và cập nhật trạng thái thủ công sang **`Resolved`** / **`Closed`** kèm mẫu comment sau:

```markdown
Đã tiến hành xác minh lại lỗi trên môi trường **STG** (URL: `https://admin-stg.surrealdolls.com/karaoke`):
- **Kết quả:** **PASS** — Bug đã được khắc phục hoàn toàn.
  + **UI Live (`変更日時` ASC/DESC & `作成日時` ASC/DESC):** Đã kiểm tra liên tiếp trang 1 → 5 (50 bài/chiều), 0 bài trùng lặp giữa các trang. Các ID cũ bị báo trùng (`27 / 40 / 25 / 58 / 65` ở `変更日時` ASC và `625838 / 487014 / 26082 / 635027 / 623991 / 30438 / 428244` ở `作成日時` ASC) đều chỉ xuất hiện duy nhất 1 lần.
  + **UI Live hồi quy (`楽曲名`, `選曲番号` ASC/DESC):** Kiểm tra trang 1 → 3 mỗi chiều, 0 bài trùng lặp.
  + **Đối soát toàn bộ dữ liệu qua API STG (`GET /api/v1/karaoke-song/`):** Quét trọn 40/40 trang (`items_per_page=100`) cho `updated_at` (ASC/DESC), `created_at` (ASC/DESC), `song_title` (ASC) → tất cả đều trả đủ **3,964/3,964 bài duy nhất**, **0 bài trùng**, **0 bài sót** (`symmetric_difference = 0`).
- **Bằng chứng xác thực:** Đã đính kèm 4 ảnh chụp màn hình có khung highlight xác nhận tại `evidence/AL100/`.
- **Đề xuất trạng thái:** Chuyển sang **Resolved** / **Closed**.
- **Actual Time:** 0.20h
```
