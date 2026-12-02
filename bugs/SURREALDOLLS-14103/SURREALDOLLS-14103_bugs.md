# BÁO CÁO PHÂN TÍCH LỖI & KỊCH BẢN XÁC THỰC (BUG VERIFICATION REPORT)
## Ticket: [SURREALDOLLS-14103](https://issoh.backlog.com/view/SURREALDOLLS-14103) - Màn hình: `M1014` / `M20518` (Audio Setting Mono/Stereo)
### Tiêu đề: `[BUG] - [M1014 / M20518] - Đã chọn Mono trong lúc live, app tự chuyển lại Stereo mỗi khi stream cập nhật (like, người xem, quà…)`
### Môi trường xác thực: `DEV` (Mobile App Streamer + Viewer) | Ngày lập: 30/11/2026
### Áp dụng: Quy chuẩn Trụ cột 6 (`Universal_Rules/06_bug_reporting_rule.md`) & Master Policy (`GEMINI.md`)

---

## 1. TỔNG QUAN TÌNH TRẠNG & BỐI CẢNH TICKET

- **Mã Ticket:** `[SURREALDOLLS-14103]`
- **Link Ticket:** [SURREALDOLLS-14103](https://issoh.backlog.com/view/SURREALDOLLS-14103)
- **Loại:** `BUG`
- **Màn hình liên quan:**
  - `M1014`: Màn hình Cài đặt Âm thanh trước khi phát sóng (Prepare to stream TOP - Sound settings).
  - `M20518`: Màn hình Cài đặt Âm thanh trong lúc đang phát sóng (`Now Streaming - Setting in livestream - Livestream sound`).
- **Trạng thái hiện tại:** `Need Verify (Dev)`
- **Assignee:** `Mume_ガー（テスター）`
- **Milestone:** `0212 (T4) - Release` | **Hạn hoàn thành:** 30/11/2026 (Hôm nay).
- **Thời gian định mức (Est):** `0.25h` (~15 phút) theo quy chuẩn [Rule 08](../../Universal_Rules/08_task_estimation_rule.md).

---

## 2. NGUYÊN NHÂN GỐC (ROOT CAUSE) & LOGIC KHẮC PHỤC

1. **Nguyên nhân gốc (Root Cause):**
   - Trước đây, cấu hình kênh âm thanh (`channelProfile` hoặc `audioChannel`: `Mono` vs `Stereo`) chỉ được lưu tạm thời trên State cục bộ của modal cài đặt âm thanh (`M20518`).
   - Khi phòng live nhận được các sự kiện realtime cập nhật thông tin livestream (`stream_updated`, WebSocket like, số người xem thay đổi, hoặc nhận gift), component phòng live Streamer bị re-render và khởi tạo lại cấu hình âm thanh với giá trị mặc định là **Stereo** (2 kênh).
   - Hậu quả: Dù Streamer đã chủ động chọn Mono, app vẫn tự động nhảy ngược lại về Stereo mà Streamer không hề hay biết.
2. **Khắc phục kỹ thuật:**
   - Lưu trữ trạng thái `audioChannel` vào Session Store / Agora Audio Configuration Manager xuyên suốt phiên phát sóng.
   - Các luồng lắng nghe sự kiện Stream Update (Like, Gift, Viewer count) bị cô lập, không được can thiệp hay re-initialize Audio Engine.
   - Khi mở lại `M20518`, giá trị Mono được giữ nguyên 100%.

---

## 3. CÁC BƯỚC XÁC THỰC TRỰC QUAN TRÊN THIẾT BỊ (TEST STEPS)

### 📌 Bước 1: Khởi tạo phòng live và cài đặt âm thanh Mono
1. Dùng **Máy A (Streamer)** mở App Dev, tiến hành phát sóng livestream.
2. Tại màn hình phát sóng (`M200`), bấm icon **Cài đặt (`M205`)** ⇾ Chọn **Cài đặt âm thanh (`M20518` - 音声設定)**.
3. Chuyển kênh âm thanh từ **Stereo (ステレオ)** sang **Mono (モノラル)**.
4. Bấm **Lưu / Áp dụng** và đóng modal cài đặt.

### 📌 Bước 2: Kích hoạt các sự kiện cập nhật Stream (Stream Update Events)
1. Dùng **Máy B (Viewer)** vào xem phòng live của Máy A.
2. Thực hiện lần lượt 4 hành động tạo event:
   - **Thả tim (Like):** Viewer bấm Like liên tục 5–10 lần.
   - **Tặng quà (Gift):** Viewer gửi 01 phần quà bất kỳ (ví dụ Gift hoa hồng 10P).
   - **Bình luận (Comment):** Viewer gửi 1 tin nhắn chat.
   - **Vào / Thoát phòng:** Dùng thêm 1 tài khoản khác vào phòng rồi thoát ra để số lượng viewer thay đổi.

### 📌 Bước 3: Đối soát trạng thái âm thanh trên Máy Streamer
1. Trên Máy A (Streamer), bấm lại icon **Cài đặt (`M205`)** ⇾ Mở lại **Cài đặt âm thanh (`M20518`)**.
2. Quan sát ô chọn kênh âm thanh.
3. **Tiêu chuẩn ĐẠT (PASS):**
   - Ô **Mono (モノラル)** vẫn đang được chọn (Checked / Active).
   - Tuyệt đối **KHÔNG** bị tự động chuyển lại về **Stereo (ステレオ)**.
   - Chất lượng âm thanh phát sang máy Viewer vẫn duy trì định dạng Mono.
4. **Dấu hiệu LỖI (FAIL / REOPEN):**
   - Mở lại `M20518` thấy radio tự động nhảy về **Stereo** ⇾ Reopen ngay lập tức.

---

## 4. CHECKLIST ẢNH BẰNG CHỨNG (EVIDENCE)

Khi chụp ảnh evidence lưu vào `evidence/SURREALDOLLS-14103/`:
- 📸 `evidence_14103_mono_selected.png`: Ảnh chụp `M20518` chọn Mono lúc ban đầu (viền xanh 3px).
- 📸 `evidence_14103_stream_updated.png`: Ảnh màn hình Streamer nhận like/gift từ Viewer.
- 📸 `evidence_14103_mono_persisted_pass.png`: Ảnh mở lại `M20518` sau khi stream update, nút Mono vẫn được giữ nguyên vẹn.

---

## 5. MẪU COMMENT ĐỀ XUẤT CHO TESTER TRÊN BACKLOG

```markdown
Đã tiến hành verify trên môi trường DEV cho ticket SURREALDOLLS-14103 [BUG][M1014 / M20518]:
1. Đã chọn chế độ âm thanh Mono (モノラル) tại màn hình cài đặt âm thanh trong live (M20518).
2. Tạo các sự kiện cập nhật livestream từ phía Viewer: Like liên tục, gửi Gift, bình luận chat, người xem ra/vào phòng.
3. Mở lại màn hình M20518 kiểm tra: Chế độ Mono vẫn được duy trì chính xác 100%, không bị tự động nhảy lại về Stereo.
4. Chất lượng âm thanh trên thiết bị Viewer nghe ổn định, đúng định dạng Mono.
=> Kết quả: PASS. Đề xuất chuyển trạng thái ticket sang [Resolved].
```
