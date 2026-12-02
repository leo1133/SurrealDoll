# BÁO CÁO PHÂN TÍCH TASK & PHẠM VI ẢNH HƯỞNG (TASK IMPACT ANALYSIS)
## Ticket Backlog: `SURREALDOLLS-14261`
### Tính năng: Triển khai chống quay/chụp màn hình (録画・スクショ防止) phía Viewer iOS/Android
### Áp dụng: Quy chuẩn Trụ cột 1 (`Universal_Rules/01_core_spec_analysis_rule.md` - Flow 2) & Trụ cột 8 (`Universal_Rules/08_task_estimation_rule.md`)
### Thời điểm phân tích: 2026-11-30 11:12:00

---

## 1. ĐỊNH VỊ PHẠM VI TÍNH NĂNG (FEATURE CONTEXT)

| Thuộc tính | Chi tiết Bóc tách |
| :--- | :--- |
| **Ticket ID** | `SURREALDOLLS-14261` |
| **Tên tính năng** | Chống quay màn hình & chụp màn hình phía Viewer (録画・スクショ防止 - Viewer side) |
| **Target Build / Branch** | `feature/SURREALDOLLS-13268-capture-poc` |
| **Nguồn Spec / Quản lý thay đổi** | `1-Surreal SPEC & 画面一覧_ユーザー_変更管理` (Dòng 186 - 287) |
| **Google Sheet Quản lý** | Tab `Viewer_Livestream_Security` |
| **Nền tảng mục tiêu (Device Scope)** | Mobile Client: iOS (15.6 – 18.x) & Android (10 – 15) |
| **Độ phức tạp kỹ thuật (Rule 08)** | **Complex** (Can thiệp sâu Window Manager OS, DRM Layer, AVPlayer, Agora Video/Audio Stream, PiP & Background Lifecycle) |

---

## 2. PHÂN TÍCH TÁC ĐỘNG HỆ THỐNG (IMPACT ANALYSIS)

### 2.1. Tác động Trực tiếp (Direct Scope - Phía Viewer)
1. **Khởi tạo & Thu hồi Cờ Bảo mật (Security Lifecycle Engine):**
   - **Android:** Kích hoạt `WindowManager.LayoutParams.FLAG_SECURE` trên Window khi Viewer bước vào luồng livestream; tự động xóa cờ (`clearFlags`) ngay khi Viewer thoát khỏi phòng live hoặc streamer kết thúc phát sóng.
   - **iOS:** Kích hoạt thuộc tính `preventsCapture = true` trên `AVSampleBufferDisplayLayer` (vùng video Agora/Live2D) và lắng nghe sự kiện `UIScreen.capturedDidChangeNotification` kết hợp `isCaptured` để render Black Overlay / Mute Audio khi có hành vi ghi hình / AirPlay.
2. **Cơ chế Chống Chụp màn hình (Anti-Screenshot):**
   - **Android:** Chặn phím cứng (Power + Vol-), cử chỉ vuốt 3 ngón, Quick Settings, Google Assistant, ADB `screencap`. Hiển thị Toast chặn từ OS hoặc xuất ảnh 100% màu đen.
   - **iOS:** Video Agora/Live2D bị biến thành màu đen trong ảnh chụp Photos; ghi nhận và đóng gói biên bản bàn giao giới hạn OS của Apple đối với các phần tử UI ngoài video.
3. **Cơ chế Chống Quay màn hình (Anti-Screen Recording):**
   - **Android:** Bật quay trước hoặc trong live đều bị ghi lại dưới dạng màn hình đen; chặn app bên thứ 3 (AZ Recorder, Mobizen) và ADB `screenrecord`.
   - **iOS:** Bật Screen Recording / Mac QuickTime USB Cable / AirPlay $\rightarrow$ Lập tức phủ Overlay che đen toàn màn hình live và ngắt luồng âm thanh phát ra.
4. **Bảo vệ Chế độ Thu nhỏ Hình trong hình (Picture-in-Picture - PiP):**
   - Duy trì cờ bảo mật trên PiP Window (cả in-app và ngoài OS Home) để chống quay/chụp khung hình nhỏ.
5. **Độ phủ Màn hình & Màn con (Screen Scope Coverage):**
   - Toàn bộ 8 phòng live cốt lõi: Live thường (I100), Standby (I099), Live 2shot (I303), Live Familia (I203), Live Karaoke (I501), Broadcast (I306), Đề xuất (B002/B003), và Archive (D702).
   - Toàn bộ 14 màn con/modal: Rương báu (I1021 - I1026), Gift & Gacha (I600, I602, I6021), Chat thì thầm (I402), Cài đặt (I800), Màn khóa (I202, I302), Đăng ký/Gia hạn 2shot (I301, I304, I305), Cài đặt Karaoke (I502).
   - 23 màn hình dùng chung trong live (配信共通: Tra cứu bài hát I5031-I5034, Nghệ sĩ I5041-I5042, Webview thông báo I804/I8041, Hiệu ứng gift I601, Chấm điểm I508...).

### 2.2. Tác động Hồi quy (Regression Scope)
1. **Giải phóng Cờ Bảo mật Ngoại vi (Release Gate):**
   - Bắt buộc kiểm tra gỡ bỏ cờ bảo mật khi thoát live để người dùng chụp màn hình bình thường tại:
     + Màn hình Nạp tiền Point (L100 qua cổng GMO-PG) để lưu hóa đơn/biên lai chuyển khoản.
     + Trang cá nhân (K000) để chụp mã QR chia sẻ cho bạn bè.
     + Màn hình Danh sách phòng live (B100, B101).
2. **Hiệu năng & Độ trễ (Performance & Latency):**
   - Đảm bảo việc inject cờ bảo mật và render Black Overlay không làm drop FPS của model Live2D hoặc gây giật lag luồng Agora RTC.
3. **Quản lý Vòng đời Ứng dụng (App Lifecycle):**
   - Chuyển app ra background (App Switcher / Recent Apps): Thumbnail thu nhỏ phải bị che mờ hoặc đen, không để lộ nội dung livestream.
   - Nhận cuộc gọi thoại / Notification Center / Khóa màn hình rồi mở lại: Cờ bảo mật phải được giữ nguyên vẹn sau khi resume.

### 2.3. Tác động CSDL & Backend API (Rule 03 & Rule 07)
- **Database:** Ticket thuần phía Client Mobile (Native OS & Player Layer), không yêu cầu migration CSDL mới.
- **API:** Không can thiệp thay đổi payload API nghiệp vụ hiện hữu.

---

## 3. MA TRẬN TIÊU CHÍ NGHIỆM THU (ACCEPTANCE CRITERIA CHECKLIST)

| STT | Tiêu chí Nghiệm thu (AC) | Môi trường / Nền tảng | Mức độ Ưu tiên | Phương thức Kiểm thử | Kịch bản Trọng yếu (Testsuite Map) |
| :---: | :--- | :---: | :---: | :--- | :--- |
| **AC-01** | Kích hoạt cờ bảo mật tức thời khi Viewer vào bất kỳ phòng live nào | iOS & Android | **Critical** | Thao tác Live | `SEC-001` -> `SEC-003`, `SEC-050` -> `SEC-057` |
| **AC-02** | Giải phóng cờ bảo mật 100% khi thoát phòng hoặc kết thúc live | iOS & Android | **Critical** | Thao tác Live & Chụp ảnh ngoại vi | `SEC-004`, `SEC-005`, `SEC-110` |
| **AC-03** | Chặn chụp màn hình trên Android (Toast cảnh báo hoặc ảnh đen) | Android 10 – 15 | **High** | Phím cứng, Cử chỉ, ADB, Quick Settings | `SEC-010` -> `SEC-014` |
| **AC-04** | Vùng video livestream bị đen hoàn toàn khi chụp ảnh trên iOS | iOS 15.6 – 18.x | **High** | Phím cứng, AssistiveTouch, Siri | `SEC-015` -> `SEC-017` |
| **AC-05** | Chặn quay màn hình trên Android (Video đen 100% + Silent audio) | Android 10 – 15 | **Critical** | Quay OS, AZ Recorder, Mobizen, ADB, scrcpy | `SEC-020` -> `SEC-024`, `SEC-029`, `SEC-030` |
| **AC-06** | Tự động kích hoạt Black Overlay và tắt tiếng khi quay màn hình trên iOS | iOS 15.6 – 18.x | **Critical** | Control Center Screen Recording, Cáp Mac QuickTime | `SEC-025` -> `SEC-028`, `SEC-031` |
| **AC-07** | Chặn/che đen khi phản chiếu màn hình ngoài (AirPlay, Smart View, HDMI) | iOS & Android | **High** | AirPlay TV, Mac, Smart View TV, Hub Type-C | `SEC-032` -> `SEC-034` |
| **AC-08** | Duy trì bảo mật trên cửa sổ thu nhỏ PiP (trong app & ngoài Home) | iOS & Android | **High** | Chụp/quay khi PiP đang phát | `SEC-040` -> `SEC-044` |
| **AC-09** | Che mờ/đen thẻ Thumbnail phòng live trong App Switcher / Recent Apps | iOS & Android | **High** | Vuốt đa nhiệm Recent Apps | `SEC-006` |
| **AC-10** | Lập biên bản bàn giao giới hạn OS trên iOS đối với phần UI ngoài video | iOS Spec Doc | **Critical** | Trích xuất link Apple DTS & Evidence | `SEC-019`, `SEC-109` |

---

## 4. MA TRẬN THỜI GIAN & ƯỚC LƯỢNG KIỂM THỬ (ESTIMATION MATRIX - RULE 08)

- **Phân loại Task:** `New Feature / Core Security Native Mobile` (Độ phức tạp: **Complex** - 110 Testcases).
- **Bộ Testcase chi tiết:** Đã được thiết kế chuẩn tại [SURREALDOLLS-14261_testcase.md](../testcase_ui/SURREALDOLLS-14261_testcase.md).

| Giai đoạn Thực hiện | Nội dung Công việc Chi tiết | Định mức Ước lượng | Trạng thái Thực tế |
| :--- | :--- | :---: | :---: |
| **Giai đoạn 1: Thiết kế Testcase** | • Phân tích Spec 変更管理 dòng 186-287<br>• Thiết kế 110 testcase chuẩn POM & 9 nhóm kiểm thử | **5.0h** *(~0.6 MD)* | **Đã hoàn thành 100%**<br>*(Lưu tại `testcase_ui/`)* |
| **Giai đoạn 2: Thực thi Round 1 (iOS)** | • Kiểm thử trên iPhone iOS 15.6 và iOS 17/18<br>• Verify Screen Recording, AVSampleBuffer, AirPlay, PiP, 30+ màn live | **4.0h** *(~0.5 MD)* | `Chờ Test trên Build Live` |
| **Giai đoạn 2: Thực thi Round 1 (Android)** | • Kiểm thử trên Samsung One UI và Xiaomi HyperOS<br>• Verify FLAG_SECURE, ADB screencap/record, Scrcpy, Smart View | **4.0h** *(~0.5 MD)* | `Chờ Test trên Build Live` |
| **Giai đoạn 3: Nghiệm thu & Biên bản OS** | • Bàn giao bằng chứng 4 dòng máy đại diện<br>• Soạn biên bản giải trình giới hạn Apple DTS | **1.0h** *(~0.1 MD)* | `Chờ Test trên Build Live` |
| **TỔNG ESTIMATE DỰ KIẾN** | **Toàn bộ vòng đời kiểm thử task SURREALDOLLS-14261** | **14.0h** *(~1.75 MD)* | — |

---

## 5. ĐIỂM CHỜ XÁC NHẬN VỚI BA / PO / DEV (Q&A & RISK HIGHLIGHTS)

| ID | Điểm Mờ / Rủi ro Nghiệp vụ | Hiện trạng Kỹ thuật | Giải pháp / Đề xuất Thực thi | Trạng thái |
| :---: | :--- | :--- | :--- | :---: |
| `QA-14261-01` | Chụp màn hình iOS có che được phần UI comment/header không? | Apple không có public API để che toàn bộ UI window khi chụp màn hình tĩnh (chỉ che được video layer qua `AVSampleBufferDisplayLayer`). | **Đã xác nhận:** Chấp thuận giới hạn của iOS theo tài liệu chính thức của Apple (Apple DTS thread 824922 & 838583). Nghiệm thu theo đúng tiêu chí AC-10 / SEC-109. | `Confirmed` |
| `QA-14261-02` | Rủi ro quên giải phóng cờ `FLAG_SECURE` khi thoát live trên Android | Nếu không remove cờ, toàn bộ các màn hình sau đó (Nạp tiền, QR Code) sẽ bị chặn chụp màn hình, gây khiếu nại người dùng. | Bắt buộc kiểm tra kỹ sự kiện hủy vòng đời (`onDestroy`, `onStop`, `onDismiss`) của Live Activity/Fragment. Test trọng yếu tại `SEC-004`, `SEC-005` và `SEC-110`. | `Pending Verify` |
| `QA-14261-03` | Âm thanh live có lọt vào bản ghi màn hình iOS khi không bật mic? | Khi quay màn hình iOS, nếu app không chủ động ngắt tiếng (Mute audio), video ghi lại trong Photos vẫn có thể lưu track âm thanh stream. | Yêu cầu Dev phải mute audio stream khi bắt được `isCaptured == true` (`SEC-031`). | `Pending Verify` |
