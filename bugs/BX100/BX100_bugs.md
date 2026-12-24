# Bug Report — BX100 (利用者メッセージ) — Môi trường DEV

- **Màn hình:** `BX100` — `/agencies/messages`
- **Môi trường kiểm thử:** DEV Agency (`https://admin-dev.surrealdolls.com`)
- **Tài khoản thực thi:** `kimnh@mumesoft.vn` (Agency `Uy Tín Luôn`)
- **Ngày test:** `07/12/2026` (Round 1)
- **Tổng hợp kết quả BX100:** `77 Pass` | `4 Fail` | `3 Blocked` | `1 Blacklist Blank ([BX100-65])`

---

## 1. BUG-BX100-01: Nhập chuỗi dài liên tục không khoảng trắng vào modal sửa tin nhắn (`BX100-61`) gây tràn ngang màn hình, đẩy nút `キャンセル` & `更新` ra ngoài viewport

- **Test Case liên quan:** `[BX100-61]` (`[11] Chỉnh sửa tin nhắn - Validate độ dài tối đa`)
- **Mức độ nghiêm trọng (Severity):** Medium / Major (UI & Usability Blocker khi chuỗi vượt ngưỡng)
- **URL tái hiện:** `/agencies/messages/ETZu1deaFf2VXion0NNs` (nhấn icon bút chì `メッセージを編集` trên tin nhắn của Liver)
- **Các bước tái hiện:**
  1. Mở chi tiết một đoạn chat nhóm có tin nhắn văn bản của Liver (ví dụ `ETZu1deaFf2VXion0NNs`).
  2. Nhấn nút `メッセージを編集` trên tin nhắn của Liver để mở modal `[メッセージを編集]`.
  3. Nhập / dán chuỗi **5001 ký tự liền không có khoảng trắng** (ví dụ `'x'.repeat(5001)`) vào `<textarea>`.
- **Kết quả mong đợi:**
  - Giao diện modal giữ cố định chiều rộng hợp lý (`max-w-*`), text tự động ngắt dòng (`break-all` / `overflow-wrap: anywhere`) hoặc cuộn dọc trong textarea; luôn hiển thị thông báo lỗi `"メッセージは1000文字以内で入力してください。"` cùng với 2 nút `キャンセル` / `更新` trong vùng nhìn thấy được.
- **Kết quả thực tế (Observed Live):**
  - Mặc dù FE hiển thị thông báo lỗi `"メッセージは1000文字以内で入力してください。"`, thẻ `<textarea>` không giới hạn `maxLength` (`maxLength=-1`) và thiếu kiểm soát tràn ngang (`break-all` / `overflow-x-hidden`), khiến toàn bộ khung modal bị giãn ngang sang phải tới hơn **37,900px** (`button:has-text("更新")` bị đẩy tới toạ độ `x = 37979px`, nằm hoàn toàn ngoài viewport 1440px).
  - Người dùng không thể nhìn thấy hoặc click các nút `キャンセル`, `更新` hay dấu đóng `[X]`.
- **Bằng chứng (Evidence):**
  - [evidence_BX100_BX100-61_DEV_FAIL_20261207.png](file:///home/nga/Documents/SurrealDoll/evidence/BX100/evidence_BX100_BX100-61_DEV_FAIL_20261207.png)

---

## 2. BUG-BX100-02: Danh sách thành viên cột phải (`#14 会話メンバー`) không cho hover tooltip và không lọc tin nhắn khi click (`BX100-76`, `BX100-77`, `BX100-78`)

- **Test Cases liên quan:** `[BX100-76]`, `[BX100-77]`, `[BX100-78]` (`[14] Danh sách thành viên hội thoại`)
- **Mức độ nghiêm trọng (Severity):** Major (Broken Core Feature theo spec BX100 #14)
- **URL tái hiện:** `/agencies/messages` -> Chọn Liver `dev 263 Doll2 (ID: 263)` -> Chọn hội thoại nhóm `Dev ID 268のグループ` (`ETZu1deaFf2VXion0NNs`)
- **Các bước tái hiện:**
  1. Mở một đoạn hội thoại có danh sách thành viên ở cột phải `#14 会話メンバー` (3 thành viên: `Dev ID 268 (オーナー)`, `dev 263 Doll2`, `Surrealdolls Test`).
  2. Di chuột (hover) lên từng dòng thành viên (ví dụ `dev 263 Doll2`).
  3. Click chuột lên dòng thành viên `dev 263 Doll2`.
- **Kết quả mong đợi:**
  - Hover: Con trỏ chuột chuyển dạng bàn tay (`cursor: pointer`) và hiển thị tooltip `"このユーザーのメッセージで絞り込む"`.
  - Click lần 1: Lọc nội dung khung chat ở giữa chỉ hiển thị tin nhắn của thành viên được chọn; click lần 2 bỏ lọc và hiển thị lại toàn bộ tin nhắn.
- **Kết quả thực tế (Observed Live):**
  - Toàn bộ các dòng thành viên trong `会話メンバー` được render bằng thẻ `<div>` thuần với `cursor: auto` (không phải `<button>` hay phần tử tương tác), `role=null`.
  - Khi hover không hiển thị bất kỳ tooltip `[role="tooltip"]` nào (`tooltip = []`).
  - Khi click vào `Dev ID 268`, `dev 263 Doll2` hay `Surrealdolls Test`, không có sự kiện lọc nào xảy ra (URL không đổi, tin nhắn của đối phương `'uuhg'` vẫn hiển thị nguyên vẹn), làm tính năng bỏ lọc (`BX100-78`) cũng không hoạt động được.
- **Bằng chứng (Evidence):**
  - [evidence_BX100_BX100-76_DEV_FAIL_20261207.png](file:///home/nga/Documents/SurrealDoll/evidence/BX100/evidence_BX100_BX100-76_DEV_FAIL_20261207.png)
  - [evidence_BX100_BX100-77_DEV_FAIL_20261207.png](file:///home/nga/Documents/SurrealDoll/evidence/BX100/evidence_BX100_BX100-77_DEV_FAIL_20261207.png)
  - [evidence_BX100_BX100-78_DEV_FAIL_20261207.png](file:///home/nga/Documents/SurrealDoll/evidence/BX100/evidence_BX100_BX100-78_DEV_FAIL_20261207.png)
