# Bug Report — BY300 (配信コメント・BAN管理) — Môi trường DEV

- **Màn hình:** `BY300` — `/agencies/streams/ban-chat-list`
- **Môi trường kiểm thử:** DEV Agency (`https://admin-dev.surrealdolls.com`)
- **Tài khoản thực thi:** `kimnh@mumesoft.vn` (Agency `Uy Tín Luôn`)
- **Ngày test:** `07/12/2026` (Round 1)
- **Tổng hợp kết quả BY300:** `54 Pass` | `4 Fail` | `7 Blocked`

---

## 1. BUG-BY300-01: Chuyển sang Trang 2 không lưu tham số trang lên URL khiến F5 Reload bị reset về Trang 1 (`BY300-8`)

- **Test Case liên quan:** `[BY300-8]` (`[Pagination] Kiểm tra F5 Reload tại Trang 2`)
- **Mức độ nghiêm trọng (Severity):** Medium (URL State & Pagination UX)
- **URL tái hiện:** `/agencies/streams/ban-chat-list`
- **Các bước tái hiện:**
  1. Truy cập `/agencies/streams/ban-chat-list` (hiển thị 13 bản ghi, chia 2 trang).
  2. Bấm nút sang Trang `2` trên thanh phân trang (`全 13 件中 11〜13 件を表示`).
  3. Quan sát URL và nhấn `F5` (reload trình duyệt).
- **Kết quả mong đợi:**
  - Tham số trang (ví dụ `?page=2`) được giữ trên URL và sau khi reload trang vẫn hiển thị dữ liệu Trang 2.
- **Kết quả thực tế (Observed Live):**
  - URL giữ nguyên `/agencies/streams/ban-chat-list` không có tham số `?page=2`. Sau khi nhấn `F5` reload, bảng bị reset về Trang 1 (`全 13 件中 1〜10 件を表示`).
- **Bằng chứng (Evidence):**
  - [evidence_BY300_BY300-8_DEV_FAIL_20261207.png](file:///home/nga/Documents/SurrealDoll/evidence/BY300/evidence_BY300_BY300-8_DEV_FAIL_20261207.png)

---

## 2. BUG-BY300-02: Thứ tự sắp xếp click lần 1 / lần 2 trên 2 cột Sort bị đảo ngược so với Spec (`ASC` <-> `DESC`) (`BY300-39`, `BY300-42`)

- **Test Cases liên quan:** `[BY300-39]` (`コメントBANされた回数`), `[BY300-42]` (`最初にコメントBANされた日時`)
- **Mức độ nghiêm trọng (Severity):** Medium (Sorting Order Mismatch vs Spec)
- **URL tái hiện:** `/agencies/streams/ban-chat-list`
- **Các bước tái hiện:**
  1. Truy cập `/agencies/streams/ban-chat-list` (trạng thái mặc định sort theo `最後にコメントBANされた日時` giảm dần).
  2. Click lần 1 vào tiêu đề cột `#9 コメントBANされた回数` (`BY300-39`), rồi click lần 2.
  3. Tương tự click lần 1 rồi lần 2 vào tiêu đề cột `#10 最初にコメントBANされた日時` (`BY300-42`).
- **Kết quả mong đợi:**
  - Theo Spec thiết kế, lần click đầu tiên vào cột chưa được kích hoạt sort sẽ sắp xếp **tăng dần (`ASC`)**, lần click thứ hai sắp xếp **giảm dần (`DESC`)**.
- **Kết quả thực tế (Observed Live):**
  - Cột `コメントBANされた回数` (`BY300-39`): lần click 1 sắp xếp **giảm dần (`DESC`: đầu bảng = `4`)**, lần click 2 sắp xếp **tăng dần (`ASC`: đầu bảng = `1`)**.
  - Cột `最初にコメントBANされた日時` (`BY300-42`): lần click 1 sắp xếp **giảm dần (`DESC`: đầu bảng = `2026/12/07 16:27`)**, lần click 2 sắp xếp **tăng dần (`ASC`: đầu bảng = `2026/02/06 17:39`)**.
- **Bằng chứng (Evidence):**
  - [evidence_BY300_BY300-39_DEV_FAIL_20261207.png](file:///home/nga/Documents/SurrealDoll/evidence/BY300/evidence_BY300_BY300-39_DEV_FAIL_20261207.png)
  - [evidence_BY300_BY300-42_DEV_FAIL_20261207.png](file:///home/nga/Documents/SurrealDoll/evidence/BY300/evidence_BY300_BY300-42_DEV_FAIL_20261207.png)

---

## 3. BUG-BY300-03: Bấm nút `解除` (Gỡ BAN) trong modal `コメントBAN詳細` hiển thị Toast `"処理が正常に完了しました。"` trái với Q&A / Spec (`BY300-56`)

- **Test Case liên quan:** `[BY300-56]` (`[Modal CMR23] Kiểm tra chức năng Gỡ BAN (解除) — Không có Toast`)
- **Mức độ nghiêm trọng (Severity):** Low / Minor (Spec Deviation — BA Q13)
- **URL tái hiện:** `/agencies/streams/ban-chat-list` -> Click vào một dòng (ví dụ `Teana` ID `290`) để mở modal `コメントBAN詳細`
- **Các bước tái hiện:**
  1. Mở modal `コメントBAN詳細` của user `Teana` (`290`).
  2. Bấm nút `解除` trên dòng BAN đang hiệu lực.
- **Kết quả mong đợi:**
  - Gỡ BAN ngay không popup confirm, ẩn nút `解除` trên dòng đó, và **KHÔNG hiển thị Toast thông báo** (theo BA Q13 & mô tả Test Case `[BY300-56]`).
- **Kết quả thực tế (Observed Live):**
  - Chức năng gỡ BAN thực thi ngay không popup confirm và nút `解除` biến mất đúng (kèm `BY100` khôi phục lại nút `BAN`), tuy nhiên hệ thống **vẫn hiển thị Toast thông báo `"処理が正常に完了しました。"`** ở góc dưới bên phải màn hình.
- **Bằng chứng (Evidence):**
  - [evidence_BY300_BY300-56_DEV_FAIL_20261207.png](file:///home/nga/Documents/SurrealDoll/evidence/BY300/evidence_BY300_BY300-56_DEV_FAIL_20261207.png)
