# DANH SÁCH TEST CASE XÁC THỰC CHI TIẾT (TEST SPECIFICATION)
## Ticket: [SURREALDOLLS-13256](https://issoh.backlog.com/view/SURREALDOLLS-13256) - [CR] iOS: Thêm tính năng Zoom In/Out & Di chuyển Model 3D
### Nền tảng: `iOS Native App` | Build: `Dev 443` | Thiết bị: `iPhone thật`
### Áp dụng: Quy chuẩn Trụ cột 2 (`Universal_Rules/02_manual_ui_test_case_rule.md`) & Master Policy (`GEMINI.md`)

---

## 1. TỔNG QUAN BỘ TEST CASE

- **Mục tiêu:** Kiểm tra toàn diện tính năng kéo 1 ngón (di chuyển model) và chụm/mở 2 ngón (pinch zoom) trên 13 màn hình, các quy tắc lưu vị trí (Persistence), điểm Focus camera, giới hạn biên (Boundary), và chống xung đột cảm ứng với các thành phần UI (Scroll/Button).
- **Phân loại Feasibility:** `Manual-Only (Device Gestures)` (Đặc thù cử chỉ cảm ứng đa điểm trên máy thật iOS).
- **Phân bổ ca kiểm thử:**
  - Nhóm 1: Thao tác cử chỉ cơ bản trên 13 màn hình (13 TCs)
  - Nhóm 2: Giới hạn biên Min/Max Zoom & Mép màn hình (3 TCs)
  - Nhóm 3: Tiêu điểm Camera Focus (Toàn thân vs Cận cảnh đầu) (2 TCs)
  - Nhóm 4: Quy tắc Lưu vị trí (Persistence) vs Hoàn nguyên (Reset) (4 TCs)
  - Nhóm 5: Không xung đột cảm ứng & Chống kẹt Scroll UI (3 TCs)
  - Nhóm 6: Hiệu ứng viền vàng & Thành phần ngoại vi (Background/Sticker) (2 TCs)
  - Nhóm 7: Độ ổn định & Hiệu năng (Stress gesture / Background switch) (2 TCs)
- **Tổng cộng:** **29 test cases**.

---

## 2. MA TRẬN TEST CASE CHI TIẾT

| TC ID | Nhóm / Màn hình | Tiêu đề ca kiểm thử | Tiền điều kiện | Các bước thực hiện (Steps) | Kết quả kỳ vọng (Expected Result) | Feasibility | Kết quả |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: | :---: |
| **TC-01** | `M0011`<br>Model Select | Kéo & Zoom model tại màn Setup Model lần đầu | TK mới C; tại Home bấm bắt đầu 配信 $\rightarrow$ vào `M0011` | 1. Dùng 1 ngón tay chạm model, kéo sang trái/phải/lên/xuống.<br>2. Dùng 2 ngón tay chụm vào / mở rộng trên model. | Model di chuyển theo hướng ngón tay mượt mà; phóng to / thu nhỏ mượt; không crash. | `Manual-Only` | |
| **TC-02** | `M00111`<br>Head Setting | Kéo & Zoom model tại màn Setup Head lần đầu | Từ `M0011` bấm `次へ` $\rightarrow$ vào `M00111` | 1. Kéo 1 ngón di chuyển model.<br>2. Pinch 2 ngón phóng to/thu nhỏ. | Model di chuyển và phóng to/thu nhỏ bình thường; camera giữ focus toàn thân. | `Manual-Only` | |
| **TC-03** | `M00112`<br>Appearance | Kéo & Zoom model tại màn Appearance | Từ `M00111` bấm `次へ` $\rightarrow$ vào `M00112` | 1. Kéo 1 ngón di chuyển model.<br>2. Pinch 2 ngón phóng to/thu nhỏ. | Model phản hồi cử chỉ mượt mà; camera tự động focus cận cảnh vào phần đầu. | `Manual-Only` | |
| **TC-04** | `M00113`<br>Appearance Sub | Kéo & Zoom model tại màn Custom Appearance | Tại `M00112` chọn 1 item $\rightarrow$ bấm `カスタム` | 1. Kéo 1 ngón di chuyển model.<br>2. Pinch 2 ngón phóng to/thu nhỏ. | Model di chuyển và phóng to/thu nhỏ mượt mà; các thanh slider chỉnh màu/thông số vẫn bấm được. | `Manual-Only` | |
| **TC-05** | `M00114`<br>Emotion Sub | Kéo & Zoom model tại màn Emotion Expression | Tại `M00112` tab 感情表現 $\rightarrow$ chọn item $\rightarrow$ `カスタム` | 1. Kéo 1 ngón di chuyển model.<br>2. Pinch 2 ngón phóng to/thu nhỏ. | Model di chuyển và phóng to/thu nhỏ mượt mà; animation biểu cảm mặt hiển thị đúng. | `Manual-Only` | |
| **TC-06** | `M0012`<br>Costume | Kéo & Zoom model tại màn Costume Setup | Từ `M00112` bấm `次へ` $\rightarrow$ vào `M0012` | 1. Kéo 1 ngón di chuyển model.<br>2. Pinch 2 ngón phóng to/thu nhỏ. | Model di chuyển và zoom mượt mà; danh sách trang phục bên dưới chọn bình thường. | `Manual-Only` | |
| **TC-07** | `M00121`<br>Costume Sub | Kéo & Zoom model tại màn Costume Custom | Tại `M0012` chọn item $\rightarrow$ bấm `カスタム` | 1. Kéo 1 ngón di chuyển model.<br>2. Pinch 2 ngón phóng to/thu nhỏ. | Model di chuyển và zoom mượt mà; các nút chọn màu trang phục không bị ảnh hưởng. | `Manual-Only` | |
| **TC-08** | `M00131`<br>Background | Kéo & Zoom model tại màn Background Setup | Từ `M0012` bấm `次へ` $\rightarrow$ vào `M00131` | 1. Kéo 1 ngón di chuyển model.<br>2. Pinch 2 ngón phóng to/thu nhỏ. | Model di chuyển và zoom mượt mà; hình nền không bị kéo lệch theo model. | `Manual-Only` | |
| **TC-09** | `M20501`<br>In-Live Appearance | Kéo & Zoom model tại cài đặt Ngoại hình trong live | TK D đang live; Menu $\rightarrow$ `設定` $\rightarrow$ `モデル` | 1. Kéo 1 ngón di chuyển model.<br>2. Pinch 2 ngón phóng to/thu nhỏ. | Model di chuyển và zoom mượt mà; camera focus vào đầu; livestream vẫn phát ổn định. | `Manual-Only` | |
| **TC-10** | `M20502`<br>In-Live Costume | Kéo & Zoom model tại cài đặt Trang phục trong live | TK D đang live; Menu $\rightarrow$ `設定` $\rightarrow$ `コーデ` | 1. Kéo 1 ngón di chuyển model.<br>2. Pinch 2 ngón phóng to/thu nhỏ. | Model di chuyển và zoom mượt mà; các nút bấm áp dụng trang phục phản hồi tốt. | `Manual-Only` | |
| **TC-11** | `M20504`<br>In-Live Background | Kéo & Zoom model tại cài đặt Nền trong live | TK D đang live; Menu $\rightarrow$ `設定` $\rightarrow$ `背景` | 1. Kéo 1 ngón di chuyển model.<br>2. Pinch 2 ngón phóng to/thu nhỏ. | Model di chuyển và zoom mượt mà; background giữ cố định khi thao tác model. | `Manual-Only` | |
| **TC-12** | `G201`<br>Gacha Details | Kéo & Zoom model tại màn Chi tiết Gacha | TK D đang live; Menu $\rightarrow$ `ガチャ回す` $\rightarrow$ chọn 1 gacha | 1. Kéo 1 ngón model.<br>2. Pinch zoom model. | Model di chuyển và zoom được; các nút quay gacha và thông tin tỷ lệ bấm bình thường. | `Manual-Only` | |
| **TC-13** | `G301`<br>Fragment Exchange | Kéo & Zoom model tại màn Đổi Fragment | Tại Home/Shop $\rightarrow$ vào `フラグメント交換` | 1. Kéo 1 ngón model.<br>2. Pinch zoom model. | Model di chuyển và zoom được; danh sách item đổi quà không bị kẹt cảm ứng. | `Manual-Only` | |
| **TC-14** | Giới hạn biên | Giới hạn Zoom out nhỏ nhất (Min Scale Limit) | Mở bất kỳ màn hình nào trong 13 màn | Dùng 2 ngón chụm liên tục để thu nhỏ model hết mức | Model dừng lại ở kích thước nhỏ nhất cho phép, không bị thu nhỏ tới mức biến mất; không lỗi texture. | `Manual-Only` | |
| **TC-15** | Giới hạn biên | Giới hạn Zoom in lớn nhất (Max Scale Limit) | Mở bất kỳ màn hình nào trong 13 màn | Dùng 2 ngón mở rộng liên tục để phóng to model hết mức | Model dừng lại ở kích thước phóng to tối đa cho phép, không bị lọt xuyên camera hay crash app. | `Manual-Only` | |
| **TC-16** | Giới hạn biên | Kéo model ra sát mép màn hình (Screen Bounds) | Mở màn `M0012` hoặc `M20502` | Kéo model lệch hẳn sang góc trên/dưới/trái/phải | Model bị giới hạn trong khung nhìn hợp lý, không bị trôi mất tích khỏi màn hình. | `Manual-Only` | |
| **TC-17** | Focus Camera | Camera Focus toàn thân tại màn Model/Head | Vào màn `M0011` hoặc `M00111` | Quan sát khung hình hiển thị của model | Camera căn chỉnh lấy nét hiển thị trọn vẹn toàn bộ cơ thể nhân vật. | `Manual-Only` | |
| **TC-18** | Focus Camera | Camera Focus cận cảnh đầu tại Appearance | Vào `M00112`, `M00113`, `M00114` hoặc `M20501` | Quan sát khung hình hiển thị | Camera tự động zoom cận cảnh vào khuôn mặt/đầu để người dùng dễ trang trí chi tiết. | `Manual-Only` | |
| **TC-19** | Lưu vị trí | Lưu vị trí & scale màn Costume lần đầu (M0012) | Màn `M0012` | 1. Kéo model sang vị trí mới + zoom to lên.<br>2. Bấm `次へ` / `適用` lưu lại.<br>3. Thoát ra màn trước rồi quay lại `M0012`. | Model **GIỮ NGUYÊN** vị trí và tỷ lệ phóng to đã chỉnh trước đó. | `Manual-Only` | |
| **TC-20** | Lưu vị trí | Lưu vị trí & scale màn Costume trong live (M20502) | Màn `M20502` | 1. Kéo model + zoom tỷ lệ mới.<br>2. Bấm `完了` để áp dụng.<br>3. Đóng popup, mở lại `設定` $\rightarrow$ `コーデ`. | Model **GIỮ NGUYÊN** vị trí và kích thước vừa lưu. | `Manual-Only` | |
| **TC-21** | Lưu vị trí | Lưu vị trí & scale màn Background lần đầu (M00131) | Màn `M00131` | 1. Đổi vị trí + zoom model.<br>2. Bấm `完了`.<br>3. Mở lại màn `M00131`. | Model **GIỮ NGUYÊN** vị trí và tỷ lệ đã thiết lập. | `Manual-Only` | |
| **TC-22** | Lưu vị trí | Lưu vị trí & scale màn Background trong live (M20504) | Màn `M20504` | 1. Đổi vị trí + zoom model.<br>2. Bấm `完了`.<br>3. Mở lại cài đặt background `M20504`. | Model **GIỮ NGUYÊN** vị trí và tỷ lệ đã thiết lập. | `Manual-Only` | |
| **TC-23** | Hoàn nguyên | Tự hoàn nguyên vị trí tại các màn Model Select (M0011, M00111) | Màn `M0011` hoặc `M00111` | 1. Kéo model lệch tâm và phóng to.<br>2. Bấm thoát màn hình (hoặc sang bước kế rồi back lại). | Model tự động **QUAY VỀ VỊ TRÍ MẶC ĐỊNH**, không lưu vị trí tạm. | `Manual-Only` | |
| **TC-24** | Hoàn nguyên | Tự hoàn nguyên vị trí tại các màn Appearance (M00112~M00114, M20501) | Màn `M00112` hoặc `M20501` | 1. Kéo model lệch đi và đổi scale.<br>2. Đóng màn hình hoặc chuyển tab. | Model tự động **QUAY VỀ VỊ TRÍ GỐC**, không bị lưu đè vị trí. | `Manual-Only` | |
| **TC-25** | Tương tác UI | Không chặn cuộn (Scroll) tại màn Gacha (G201) | Màn `G201` | 1. Kéo model 1 ngón và zoom 2 ngón.<br>2. Vuốt cuộn danh sách banner/vật phẩm gacha. | Thao tác vuốt cuộn danh sách mượt mà, không bị kẹt chạm (gesture conflict). | `Manual-Only` | |
| **TC-26** | Tương tác UI | Không chặn cuộn (Scroll) tại Fragment Exchange (G301) | Màn `G301` | 1. Thao tác zoom/kéo model.<br>2. Vuốt dọc danh sách phần thưởng Fragment. | Danh sách phần thưởng cuộn bình thường; nhấn vào từng item mở popup đổi quà bình thường. | `Manual-Only` | |
| **TC-27** | Ngoại vi | Ẩn/Hiện viền vàng chọn model (Selection Highlight) | Mở màn có viền vàng | 1. Vào chế độ Focus.<br>2. Chạm vào model.<br>3. Thoát khỏi Focus. | Viền vàng ẩn khi vào/thoát focus; hiện lại khi chạm vào model đúng logic spec. | `Manual-Only` | |
| **TC-28** | Ngoại vi | Background và Sticker cố định không bị trôi | Màn có sticker/background | Dùng 1 ngón kéo model đi khắp nơi | Chỉ có nhân vật 3D di chuyển; background phía sau và sticker trang trí giữ nguyên vị trí. | `Manual-Only` | |
| **TC-29** | Ổn định & Hiệu năng | Thao tác kéo/zoom liên tục tốc độ cao (Stress Gestures) | Bất kỳ màn nào trong 13 màn | Kéo ngón tay liên tục nhanh, chụm mở liên hồi trong 30 giây | Model theo kịp chuyển động mượt mà, khung hình không tụt thảm hại (no lag), app không bị văng (no crash). | `Manual-Only` | |
