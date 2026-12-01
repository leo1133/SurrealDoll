# BÁO CÁO PHÂN TÍCH & KỊCH BẢN XÁC THỰC LỖI (BUG VERIFICATION & RETEST SPEC)
## Ticket: [SURREALDOLLS-14582](https://issoh.backlog.com/view/SURREALDOLLS-14582) - Màn hình: `M205` (In-Live Settings)
### Môi trường xác thực: `DEV` (App Native iOS Build 443) | Ngày lập: 27/11/2026
### Áp dụng: Quy chuẩn Trụ cột 6 (`Universal_Rules/06_bug_reporting_rule.md`) & Master Policy (`GEMINI.md`)

---

## 1. TỔNG QUAN TÌNH TRẠNG & ĐẶC TẢ SỬA LỖI

- **Mã Ticket:** `[SURREALDOLLS-14582]`
- **Tiêu đề:** `[QA][BA confirm] Native iOS câu 162 – M205: đổi Familia / karaoke / broadcast lỗi không báo`
- **Màn hình liên quan:** `M205` (Streamer View - Now Streaming - Setting in livestreams)
- **Nền tảng & Phiên bản:** `iOS Native App`, phiên bản **Build Dev 443** (iPhone thật)
- **Người bàn giao:** BA Uyên (`Mume_ウエン`) $\rightarrow$ Tester Nga (`Mume_ガー（テスター）`)
- **Trạng thái hiện tại:** `Need Verify (Dev)`
- **Nội dung lỗi ban đầu:**
  - Khi Streamer đang trong buổi live và thực hiện bật/tắt các chế độ (Familia限定 / カラオケ / ブロードキャスト), nếu API chuyển chế độ thất bại (hoặc mất kết nối mạng), ứng dụng giữ nguyên trạng thái cũ nhưng hoàn toàn **không hiển thị bất kỳ thông báo lỗi nào** $\rightarrow$ Khiến người dùng hiểu nhầm rằng hệ thống đã tiếp nhận và đang xử lý.
- **Quy chuẩn sửa lỗi đã được BA Uyên chốt:**
  - Bắt buộc hiển thị popup thông báo lỗi chuẩn với mã message **`CMMSG60`**:
    - **Tiếng Nhật (JA):** `「モードの変更に失敗しました。時間をおいて再度お試しください。」`
    - **Tiếng Anh (EN):** `"Failed to change the mode. Please try again later."`
  - Tuyệt đối không hiển thị text thô `"CMMSG60"`.
  - Nút gạt (Switch toggle) phải tự động quay về trạng thái cũ, không bị kẹt ở trạng thái mới.
  - Vòng xoay tải (Loading indicator) phải biến mất ngay khi popup xuất hiện.
  - Chế độ livestream thực tế không bị thay đổi.

---

## 2. BẢNG CÁC BƯỚC TÁI HIỆN & THAO TÁC (STEPS TO REPRODUCE) - SECTION 5.0

| # | Hành động (Action) | Dữ liệu đầu vào (Input Data) | Trạng thái tiền điều kiện |
| :--- | :--- | :--- | :--- |
| **1** | Cài đặt và mở ứng dụng test trên iPhone | iPhone thật, App Dev Build 443 | Kết nối Wi-Fi/4G ổn định |
| **2** | Đăng nhập tài khoản Streamer | Tài khoản Streamer đã được cấp đủ quyền Familia + Karaoke + Broadcast | Đã cấp quyền Location (Karaoke) và Screen Recording (Broadcast) |
| **3** | Khởi tạo 1 buổi livestream bình thường | Chọn chế độ Live thường (không dùng テスト配信 vì không gọi API; không ở 2shot) | Livestream bắt đầu thành công |
| **4** | Mở bảng cài đặt trong livestream (M205) | Chạm vào menu mở rộng ($\cdots$) $\rightarrow$ Chọn `設定` | Bảng cài đặt `M205` hiển thị 3 công tắc: Familia, Karaoke, Broadcast |
| **5** | Giả lập lỗi mất mạng (Mất kết nối API) | Vuốt mở Control Center iPhone $\rightarrow$ Bật `Chế độ máy bay` (Airplane Mode) | Cắt đứt kết nối mạng ngay lập tức |
| **6** | Thao tác gạt công tắc chuyển chế độ | Nhấn gạt công tắc: Familia / Karaoke / Broadcast (chiều OFF $\rightarrow$ ON hoặc ON $\rightarrow$ OFF) | Thực hiện thao tác nhanh để tránh bị rớt phòng live |
| **7** | Quan sát phản hồi của ứng dụng | — | Kiểm tra popup, text lỗi, loading, trạng thái công tắc |
| **8** | Tắt chế độ máy bay và kiểm tra phục hồi | Tắt Chế độ máy bay $\rightarrow$ Gạt lại công tắc khi có mạng | Kiểm tra tính năng chuyển chế độ hoạt động bình thường |

---

## 3. MA TRẬN KỊCH BẢN XÁC THỰC TRÊN MÁY THẬT (RETEST MATRIX)

| STT | Mã ca test | Chức năng (Control) | Chiều thao tác | Trạng thái mạng | Kết quả kỳ vọng (Expected Result) | Đánh giá |
| :-: | :--- | :--- | :---: | :---: | :--- | :-: |
| **1** | `TC-01` | **ファミリア限定配信切替** (Familia-only) | `OFF` $\rightarrow$ `ON` | Mất mạng (Máy bay) | Hiện popup `CMMSG60`, không hiện text thô; công tắc về `OFF`; live vẫn là công khai. | [ ] |
| **2** | `TC-02` | **ファミリア限定配信切替** (Familia-only) | `ON` $\rightarrow$ `OFF` | Mất mạng (Máy bay) | Hiện popup `CMMSG60`; công tắc giữ nguyên `ON`; live vẫn là Familia-only. | [ ] |
| **3** | `TC-03` | **カラオケモード** (Karaoke mode) | `OFF` $\rightarrow$ `ON` | Mất mạng (Máy bay) | Hiện popup `CMMSG60`; công tắc về `OFF`; không mở danh sách bài hát karaoke. | [ ] |
| **4** | `TC-04` | **カラオケモード** (Karaoke mode) | `ON` $\rightarrow$ `OFF` | Mất mạng (Máy bay) | Hiện popup `CMMSG60`; công tắc giữ nguyên `ON`; chế độ karaoke vẫn duy trì. | [ ] |
| **5** | `TC-05` | **ブロードキャスト** (Broadcast mode) | `OFF` $\rightarrow$ `ON` | Mất mạng (Máy bay) | Hiện popup `CMMSG60`; công tắc về `OFF`; không phát sóng màn hình. | [ ] |
| **6** | `TC-06` | **ブロードキャスト** (Broadcast mode) | `ON` $\rightarrow$ `OFF` | Mất mạng (Máy bay) | Hiện popup `CMMSG60`; công tắc giữ nguyên `ON`; broadcast vẫn duy trì. | [ ] |
| **7** | `TC-07` | **Kiểm tra Phục hồi khi có mạng lại** | Cả 3 công tắc | Có mạng trở lại | Gạt công tắc chuyển chế độ thành công bình thường (không lỗi). | [ ] |

---

## 4. YÊU CẦU BẰNG CHỨNG XÁC THỰC (EVIDENCE REQUIREMENTS)

- **Ảnh chụp màn hình (Atomic Screenshots):**
  - Chụp rõ nét popup thông báo lỗi khi bật Airplane Mode:
    - Text thông báo phải hiển thị đúng: `「モードの変更に失敗しました。時間をおいて再度お試しください。」`
    - Tuyệt đối không chứa text `"CMMSG60"`.
- **Video quay màn hình (Screen Recording):**
  - Ghi lại quá trình vuốt mở Control Center bật Airplane Mode $\rightarrow$ Bấm công tắc $\rightarrow$ Xuất hiện popup $\rightarrow$ Bấm OK $\rightarrow$ Công tắc quay về trạng thái ban đầu.
  - Quay bổ sung thao tác khi bật lại mạng và gạt công tắc thành công.
- Lưu trữ bằng chứng:
  - Thư mục: `evidence/M205/` hoặc `evidence/SURREALDOLLS-14582/`
  - Đặt tên chuẩn: `evidence_M205_SURREALDOLLS-14582_DEV_[PASS/FAIL]_[CASE_NAME].png`

---

## 5. MẪU COMMENT CHUẨN SẴN SÀNG CHO BACKLOG

### 🟢 Trường hợp tất cả các case đều PASS:
```markdown
【Verify Dev - SURREALDOLLS-14582】: PASS

■ Thiết bị & Môi trường:
- Thiết bị: iPhone [Tên dòng máy, vd: 13 Pro], iOS [Version, vd: 17.5]
- Phiên bản: App Dev Build 443
- Tài khoản: Streamer ID [xxx] (Có quyền Familia, Karaoke, Broadcast)

■ Kết quả xác thực:
1. Khi mất kết nối mạng (Bật chế độ máy bay) và thao tác đổi chế độ tại M205:
   - Cả 3 tính năng (Familia限定 / カラオケ / ブロードキャスト) cho cả 2 chiều ON->OFF và OFF->ON đều hiển thị popup thông báo lỗi chuẩn:
     「モードの変更に失敗しました。時間をおいて再度お試しください。」
   - Không xuất hiện chuỗi ký tự thô "CMMSG60".
   - Loading indicator tắt ngay lập tức, công tắc tự động hoàn nguyên về trạng thái cũ.
   - Chế độ buổi livestream không bị thay đổi ngầm.
2. Khi tắt chế độ máy bay (có mạng lại):
   - Thao tác gạt đổi chế độ hoạt động bình thường, không phát sinh lỗi.

■ Evidence:
- [Đính kèm ảnh chụp popup lỗi CMMSG60 + video thao tác các công tắc]

■ Đề xuất trạng thái: WaitBuid(STG)-PM (Giao lại anh Duy).
```

### 🔴 Trường hợp phát hiện lỗi (REOPEN):
```markdown
【Verify Dev - SURREALDOLLS-14582】: REOPEN

■ Thiết bị & Môi trường:
- Thiết bị: iPhone [Tên dòng máy], iOS [Version] - App Dev Build 443
- Tài khoản: Streamer ID [xxx]

■ Lỗi phát hiện:
- Chức năng bị lỗi: [Ghi rõ công tắc, vd: ブロードキャスト chiều OFF -> ON]
- Thao tác: Bật chế độ máy bay và gạt công tắc
- Kết quả thực tế: [Mô tả chi tiết, ví dụ: Không hiện popup báo lỗi / Hoặc hiện text thô "CMMSG60" / Hoặc công tắc bị kẹt ở trạng thái ON]
- Kết quả kỳ vọng: Phải hiển thị popup CMMSG60 「モードの変更に失敗しました。時間をおいて再度お試しください。」 và công tắc quay về trạng thái cũ.

■ Evidence:
- [Đính kèm video/ảnh lỗi]

■ Đề xuất trạng thái: REOPEN (Giao lại anh Duy).
```
