# BÁO CÁO THEO DÕI LỖI & RETEST (BUG REPORT & DEFECT VERIFICATION)
## Ticket: [SURREALDOLLS-15477](https://issoh.backlog.com/view/SURREALDOLLS-15477) - Chống quay/chụp màn hình khi phát karaoke iOS/Android
### Màn hình: `M205` / `M199` (Streamer Live Karaoke) | Môi trường: `DEV` (iOS Native App)
### Phụ thuộc: [SURREALDOLLS-14805](https://issoh.backlog.com/view/SURREALDOLLS-14805) & Sub-bug: [SURREALDOLLS-15478](https://issoh.backlog.com/view/SURREALDOLLS-15478)
### Áp dụng: Quy chuẩn Trụ cột 6 (`Universal_Rules/06_bug_reporting_rule.md`) & Master Policy (`GEMINI.md`)

---

## 1. TỔNG QUAN TÌNH TRẠNG & NGUỒN GỐC BUG

- **Mã Ticket Parent:** `[SURREALDOLLS-15477]` (Loại: `Verify Bug`)
- **Mã Sub-bug trực tiếp:** `[SURREALDOLLS-15478]` (Loại: `BUG` - `[BUG] - [IOS ] - Live karaoke vẫn đang cho phép chụp ảnh màn hình phía streamer`)
- **Task Gốc:** `[SURREALDOLLS-14805]` (`[Livestream][Test] - Chống quay/chụp màn hình phía streamer khi phát karaoke iOS/Android`)
- **Test Case phát hiện lỗi:** `[SURREALDOLLS-15259-4]` trên Master Sheet Streamer
- **Môi trường phát hiện:** `DEV` (App Native iOS trên máy thật)
- **Tester thực hiện:** `NgaDTP` (`ngadtp@mumesoft.vn`)
- **Developer phụ trách xử lý:** Anh Duy (`Mume_ズィ（モバイル）`)
- **Milestone:** `0212 (T4) - Release` | **Hạn chót:** `30/11/2026`

---

## 2. BẢNG MÔ TẢ LỖI CHI TIẾT (DEFECT DETAILS - SECTION 5.0)

| STT | Thuộc tính | Chi tiết mô tả lỗi |
| :-: | :--- | :--- |
| **1** | **Tiêu đề lỗi** | **[IOS] Streamer đang phát Karaoke nhưng hệ thống vẫn cho phép chụp ảnh màn hình (chưa chặn ra màn đen)** |
| **2** | **Các bước tái hiện (Steps)** | 1. Đăng nhập tài khoản Streamer trên iPhone thật (App Dev).<br>2. Khởi tạo một phòng Live thường (không phát karaoke) $\rightarrow$ Chụp ảnh màn hình: Chụp được bình thường (`Pass`).<br>3. Mở danh sách bài hát Karaoke và bấm **Bắt đầu phát bài hát**.<br>4. Ngay khi nhạc beat vang lên và lời bài hát hiển thị, nhấn tổ hợp phím [Nguồn + Tăng âm lượng] để chụp màn hình.<br>5. Mở Thư viện ảnh (Photos) để kiểm tra ảnh vừa chụp. |
| **3** | **Kết quả kỳ vọng (Expected)** | Cờ bảo mật phải kích hoạt ngay lập tức khi phát karaoke. Ảnh chụp màn hình lưu vào Photos **phải là MÀN HÌNH ĐEN HOÀN TOÀN** (hoặc thông báo chặn). |
| **4** | **Kết quả thực tế (Actual)** | **Hệ thống vẫn cho phép chụp ảnh bình thường 100%**. Ảnh trong Photos hiển thị rõ nét avatar Live2D, khung chat và lời bài hát karaoke (không bị đen). |
| **5** | **Mức độ nghiêm trọng** | 🔴 **High / Critical** (Vi phạm cam kết bảo vệ bản quyền âm nhạc đối tác JASRAC/Nextone). |

---

## 3. ĐỐI SOÁT TEST CASE MATRIX TRÊN TÍNH NĂNG SURREALDOLLS-15259

| ID Test Case | Tên Kịch Bản | Kết Quả R1 (iOS) | Bug ID | Ghi Chú Đối Soát |
| :---: | :--- | :---: | :---: | :--- |
| `[SURREALDOLLS-15259-1]` | Live thường - Chụp màn hình OS | 🟢 **Pass** | — | Chụp ảnh rõ nét bình thường. |
| `[SURREALDOLLS-15259-2]` | Live thường - Quay màn hình OS | 🟢 **Pass** | — | Quay video màn hình lưu đầy đủ hình và tiếng. |
| `[SURREALDOLLS-15259-3]` | Live 2-Shot thường - Chụp & Quay OS | 🟢 **Pass** | — | Chụp và quay màn hình bình thường 100%. |
| `[SURREALDOLLS-15259-4]` | **Bật Karaoke - Kích hoạt chặn tức thời** | 🔴 **Fail** | **[SURREALDOLLS-15477](https://issoh.backlog.com/view/SURREALDOLLS-15477)**<br>*(Sub-bug: [SURREALDOLLS-15478](https://issoh.backlog.com/view/SURREALDOLLS-15478))* | **Chưa chặn được chụp màn hình khi đang phát karaoke.** |
| `[SURREALDOLLS-15259-5]` $\rightarrow$ `82` | Các ca kiểm thử còn lại | ⏳ **Not Run** | — | Đang chờ bản build vá lỗi từ anh Duy để tiếp tục test. |

---

## 4. BẰNG CHỨNG XÁC THỰC & FILE ĐÍNH KÈM (EVIDENCE)

- 📸 **Google Sheet Master:** Đã cập nhật dòng 11 (`SURREALDOLLS-15259-4`) tại Sheet `1j1CtnETyAwex7lqzvuA9yzJhpDDNB2pHQ5sVRlztLNM`:
  - `Result`: `Fail`
  - `Bug ID`: `https://issoh.backlog.com/view/SURREALDOLLS-15477`
  - `Tester`: `NgaDTP` | `Date`: `2026/11/30`
  - `Note`: `Live karaoke vẫn đang cho phép chụp ảnh màn hình phía streamer`
- 📁 **File Testcase Markdown:** Đã cập nhật vào [testcase_ui/SURREALDOLLS-15259_testcase.md](file:///home/nga/Documents/SurrealDoll/testcase_ui/SURREALDOLLS-15259_testcase.md).
