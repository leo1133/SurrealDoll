# Bug Report — BY100 (配信コメント) — Môi trường DEV

- **Màn hình:** `BY100` — `/streams/messages`
- **Môi trường kiểm thử:** DEV Agency (`https://admin-dev.surrealdolls.com`)
- **Tài khoản thực thi:** `kimnh@mumesoft.vn` (Agency `Uy Tín Luôn`)
- **Ngày test:** `07/12/2026` (Round 1)
- **Tổng hợp kết quả BY100:** `80 Pass` | `5 Fail` | `9 Blocked`

---

## 1. BUG-BY100-01: Ô tìm kiếm `#2 キーワードで検索` chỉ tìm theo tiêu đề stream, không tìm được theo tên Liver (`BY100-27`), tên người bình luận (`BY100-28`) và nội dung bình luận (`BY100-29`)

- **Test Cases liên quan:** `[BY100-27]`, `[BY100-28]`, `[BY100-29]`
- **Mức độ nghiêm trọng (Severity):** Major (Broken Core Search Scope)
- **URL tái hiện:** `/streams/messages`
- **Các bước tái hiện:**
  1. Truy cập `/streams/messages` với toàn bộ bộ lọc mặc định (`全て`).
  2. Thử tìm kiếm theo tên Liver sở hữu stream `31498` (`Kururin Dev 394`) bằng từ khóa `'Kururin'` (`BY100-27`).
  3. Thử tìm kiếm theo tên người bình luận trong stream `31498` bằng từ khóa `'Uyen dev'` (`BY100-28`).
  4. Thử tìm kiếm theo nội dung bình luận có trong stream `31498` bằng từ khóa `'Hi'` (`BY100-29`).
- **Kết quả mong đợi:**
  - Cả 3 lượt tìm kiếm đều phải trả về stream `31498` (`test 11923 display listener`).
- **Kết quả thực tế (Observed Live):**
  - Tìm `'Kururin'` -> trả về **`データが見つかりません`** (`0 streams`).
  - Tìm `'Uyen dev'` -> trả về **`データが見つかりません`** (`0 streams`).
  - Tìm `'Hi'` -> chỉ trả về các stream có chuỗi `hi` trong **tiêu đề stream** (`hiiiiii`, `hihi`, `say hi`, `hia`, ...), không trả về stream `31498`.
- **Bằng chứng (Evidence):**
  - [evidence_BY100_BY100-27_DEV_FAIL_20261207.png](file:///home/nga/Documents/SurrealDoll/evidence/BY100/evidence_BY100_BY100-27_DEV_FAIL_20261207.png)
  - [evidence_BY100_BY100-28_DEV_FAIL_20261207.png](file:///home/nga/Documents/SurrealDoll/evidence/BY100/evidence_BY100_BY100-28_DEV_FAIL_20261207.png)
  - [evidence_BY100_BY100-29_DEV_FAIL_20261207.png](file:///home/nga/Documents/SurrealDoll/evidence/BY100/evidence_BY100_BY100-29_DEV_FAIL_20261207.png)

---

## 2. BUG-BY100-02: Các nút lọc loại stream (`全て`, `通常`, `2ショット`...) thiếu `cursor: pointer` khi hover (`BY100-15`)

- **Test Case liên quan:** `[BY100-15]` (`[0] Kiểm tra hiệu ứng tương tác Hover và Focus`)
- **Mức độ nghiêm trọng (Severity):** Low / Minor (UI Consistency)
- **URL tái hiện:** `/streams/messages`
- **Các bước tái hiện:**
  1. Mở `/streams/messages` và di chuột lên các nút lọc loại stream (`全て`, `通常`, `2ショット`, `ファミリア限定`, `カラオケ`, `BC`, `OBS`).
  2. So sánh với các nút tương tác khác (`検索`, `クリア`).
- **Kết quả thực tế (Observed Live):**
  - Các nút lọc loại stream (`全て`, `通常`, ...) trả về `getComputedStyle(btn).cursor = "default"` (mũi tên tĩnh), trong khi các nút `検索` / `クリア` có `cursor: "pointer"`.
- **Bằng chứng (Evidence):**
  - [evidence_BY100_BY100-15_DEV_FAIL_20261207.png](file:///home/nga/Documents/SurrealDoll/evidence/BY100/evidence_BY100_BY100-15_DEV_FAIL_20261207.png)

---

## 3. BUG-BY100-03: Dòng hệ thống tặng quà (`Gift/GP`) nối dính tên người tặng với số điểm không có khoảng trắng trên stream `31498` (`BY100-68`)

- **Test Case liên quan:** `[BY100-68]` (`[12] Kiểm tra cột 投稿者 & dòng Hệ thống / Gift GP`)
- **Mức độ nghiêm trọng (Severity):** Medium (UI Text Formatting / Prior Regression `SURREALDOLLS-14793`)
- **URL tái hiện:** `/streams/messages/31498`
- **Các bước tái hiện:**
  1. Mở chi tiết stream `31498` (`test 11923 display listener`).
  2. Quan sát các dòng `システム` hiển thị thông báo tặng quà / GP ở khung bình luận `#12`.
- **Kết quả thực tế (Observed Live):**
  - Dòng `12:41`: hiển thị **`111100GPをあげました`** (không có khoảng trắng tách người gửi/giá trị).
  - Dòng `13:39`: hiển thị **`tieu tien546Pをあげました`** (nối dính trực tiếp tên `tieu tien` với `546Pをあげました` mà không có dấu cách).
- **Bằng chứng (Evidence):**
  - [evidence_BY100_BY100-68_DEV_FAIL_20261207.png](file:///home/nga/Documents/SurrealDoll/evidence/BY100/evidence_BY100_BY100-68_DEV_FAIL_20261207.png)
