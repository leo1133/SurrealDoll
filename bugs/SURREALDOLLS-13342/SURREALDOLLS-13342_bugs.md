# BÁO CÁO PHÂN TÍCH & KỊCH BẢN XÁC THỰC TASK / SECURITY CHECK (VERIFICATION REPORT)
## Ticket: [SURREALDOLLS-13342](https://issoh.backlog.com/view/SURREALDOLLS-13342) - Module: `2-Shot Livestream` & `AgoraStreamingService`
### Tiêu đề: `[GMO Sec-42][BE] - Token 2shot: bỏ buffer +10s (extra_time_for_longer_ttl_token) và fallback 1800s; thêm server-side kick (AgoraStreamingService.kick_user) khi hết giờ; chốt 3 câu hỏi đỏ (mốc 2026年11月)`
### Môi trường xác thực: `DEV` (Backend Dev API + Agora RTC Service + App Dev) | Ngày lập: 30/11/2026
### Áp dụng: Quy chuẩn Trụ cột 6 (`Universal_Rules/06_bug_reporting_rule.md`) & Master Policy (`GEMINI.md`)

---

## 1. TỔNG QUAN TÌNH TRẠNG & BỐI CẢNH TICKET

- **Mã Ticket:** `[SURREALDOLLS-13342]`
- **Link Ticket:** [SURREALDOLLS-13342](https://issoh.backlog.com/view/SURREALDOLLS-13342)
- **Loại:** `タスク` (Task / Security Check)
- **Tiêu đề gốc:** `[GMO Sec-42][BE] - Token 2shot: bỏ buffer +10s (extra_time_for_longer_ttl_token) và fallback 1800s; thêm server-side kick (AgoraStreamingService.kick_user) khi hết giờ; chốt 3 câu hỏi đỏ (mốc 2026年11月)`
- **Assignee:** `Mume_ガー（テスター）`
- **Trạng thái hiện tại:** `Need Verify (Dev)`
- **Milestone:** `0212 (T4) - Release` | **Hạn hoàn thành (Due Date):** 30/11/2026 (Hôm nay)
- **Thời gian định mức (Est):** `0.37h` (~22 phút) theo quy chuẩn [Rule 08](../../Universal_Rules/08_task_estimation_rule.md).
- **Môi trường bắt buộc kiểm tra:** `DEV` (Định tuyến nghiêm ngặt theo [TEST_CONFIG.md](../../TEST_CONFIG.md), cấm kiểm tra chéo STG/PROD).

---

## 2. NGUYÊN NHÂN BẢO MẬT & GIẢI PHÁP KỸ THUẬT (ROOT CAUSE & REMEDIATION)

1. **Lỗ hổng quản lý phiên 2-shot (GMO Sec-42 Audit Finding):**
   - Trước đây, khi Viewer mua phiên 2-shot (chế độ trả phí bằng Point giữa Streamer và 1 Viewer riêng tư), Backend tự động cộng thêm 10 giây dự phòng (`extra_time_for_longer_ttl_token = 10s`) vào thời hạn sống (TTL) của token Agora RTC.
   - Khi có sự cố tính toán hoặc thiếu thời gian kết thúc, hệ thống từng fallback cấp token có hạn `1800s` (30 phút).
   - Cơ chế ngắt kết nối hoàn toàn phụ thuộc vào việc Client tự chủ động rời phòng (`leaveChannel`). Nếu người dùng can thiệp Client (modded app / packet hold), họ có thể tiếp tục nghe lén và xem stream riêng tư sau khi hết giờ.
2. **Khắc phục triệt để phía Backend:**
   - Xóa bỏ hoàn toàn buffer `+10s` (`extra_time_for_longer_ttl_token`). TTL của Token Agora RTC khớp 100% chính xác với thời gian phiên đã mua.
   - Xóa bỏ hoàn toàn fallback `1800s`. Thiếu thông tin thời gian bắt buộc trả mã lỗi `400/422`, từ chối cấp token.
   - Tích hợp cơ chế Server-side kick qua `AgoraStreamingService.kick_user`: Khi hết giờ (Scheduler đếm ngược chạm 0), Server chủ động gọi Agora API cưỡng chế ngắt kết nối của Viewer.
   - Chốt giải pháp cho 3 câu hỏi đỏ (Red Questions) mốc tháng 11/2026 để đảm bảo tính ổn định và trải nghiệm người dùng.

---

## 3. CHỐT 3 CÂU HỎI ĐỎ (MỐC 2026年11月)

1. **Câu hỏi đỏ 1 (Hết hạn Token vs Trải nghiệm người dùng):**
   - *Quyết định:* Token Agora được gán TTL = đúng thời lượng phiên. Client dựa vào đồng hồ đếm ngược và callback `onTokenPrivilegeWillExpire` để hiển thị modal hết giờ. Server kích hoạt `AgoraStreamingService.kick_user` đúng tại thời điểm $T_{\text{expire}}$, đảm bảo tính nguyên vẹn bảo mật mà không gây gián đoạn bất thường.
2. **Câu hỏi đỏ 2 (Gia hạn Extend 2-shot sát giờ):**
   - *Quyết định:* Khi Streamer duyệt gia hạn (`I304` / `M3002`), Backend hủy Scheduled Job kick cũ qua Task ID/Lock trong Redis, thiết lập Scheduled Job kick mới theo mốc thời gian đã gia hạn, và cấp Token Agora mới (Renew Token) cho cả 2 bên.
3. **Câu hỏi đỏ 3 (Rớt mạng Reconnect `I3031` / `M3001`):**
   - *Quyết định:* Thời gian 2-shot tính theo đồng hồ Server (Wall-Clock Time), không tạm dừng khi mất mạng. Khi Viewer kết nối lại, Backend cấp token mới với TTL = `expire_at - current_time`. Nếu đã quá giờ, không cấp token và job kick hoàn tất đóng phòng.

---

## 4. MA TRẬN KỊCH BẢN XÁC THỰC (TEST SUITE SPECIFICATION)

| STT | Mã Ca Kiểm Thử | Tên Kịch Bản | Thao Tác Thực Hiện | Kết Quả Kỳ Vọng (Expected Result) | Mức Độ | Trạng Thái |
| :---: | :--- | :--- | :--- | :--- | :---: | :---: |
| 1 | `TC-13342-01` | **Verify Token TTL không có Buffer +10s** | 1. Đăng ký & duyệt phiên 2-shot thời lượng 60s trên DEV.<br>2. Bắt request API cấp Agora Token 2-shot.<br>3. Giải mã trường `privilegeExpiredTs` của Agora Token. | `privilegeExpiredTs == created_at + 60s`. Tuyệt đối **KHÔNG CỘNG DỒN** thêm 10s buffer (`extra_time_for_longer_ttl_token`). | **Critical** | `Need Verify (Dev)` |
| 2 | `TC-13342-02` | **Verify Xóa Bỏ Fallback 1800s** | Gửi request tạo token 2-shot nhưng bỏ trống tham số `duration` hoặc truyền `duration = null/invalid`. | API trả lỗi `400 Bad Request` hoặc `422 Unprocessable Entity`. Tuyệt đối **KHÔNG SINH TOKEN** có hạn mặc định 1800s. | **Critical** | `Need Verify (Dev)` |
| 3 | `TC-13342-03` | **Verify Server-Side Kick khi hết giờ** | 1. Viewer và Streamer vào phòng 2-shot 60s.<br>2. Giữ nguyên màn hình cho tới khi đếm ngược về 0s.<br>3. Giữ kết nối trên client không tự bấm thoát.<br>4. Kiểm tra log backend và trạng thái Agora channel. | Backend tự động gọi `AgoraStreamingService.kick_user`. Viewer bị ngắt kết nối cưỡng chế khỏi channel Agora, app hiển thị modal kết thúc và quay về live thường. | **Critical** | `Need Verify (Dev)` |
| 4 | `TC-13342-04` | **Verify Gia hạn thành công không bị kick nhầm** | 1. Ở 10 giây cuối của phiên 2-shot, Viewer gửi yêu cầu gia hạn (`I304`).<br>2. Streamer chấp thuận (`M3002`).<br>3. Theo dõi thời điểm 0s của phiên cũ. | Phiên cũ hết hạn không bị ngắt; job kick cũ bị hủy; phiên được kéo dài thêm đúng thời lượng gia hạn; Viewer nhận token mới liên tục. | **Critical** | `Need Verify (Dev)` |
| 5 | `TC-13342-05` | **Verify Reconnect tính đúng TTL còn lại** | 1. Đang 2-shot 180s, tại giây thứ 60 Viewer ngắt kết nối mạng (hoặc tắt app).<br>2. Sau 20s bật lại mạng và mở màn Reconnect (`I3031`).<br>3. Kiểm tra token mới được cấp. | Token mới cấp có TTL = $180 - 60 - 20 = 100\text{s}$ (đúng bằng thời gian còn lại theo đồng hồ server). | **High** | `Need Verify (Dev)` |

---

## 5. BẰNG CHỨNG XÁC THỰC BẮT BUỘC (EVIDENCE CHECKLIST)

Khi tiến hành verify thực tế, các bằng chứng sau bắt buộc được chụp kèm khung viền Highlight 3px và lưu vào thư mục `evidence/SURREALDOLLS-13342/`:

- 📸 `evidence_13342_token_ttl_nobuffer.png`: Ảnh chụp giải mã payload Agora Token với TTL chính xác từng giây.
- 📸 `evidence_13342_kick_user_log.png`: Ảnh chụp log backend thực thi lệnh `AgoraStreamingService.kick_user` đúng mốc thời gian hết giờ.
- 📸 `evidence_13342_fallback_blocked.png`: Ảnh chụp response API chặn trường hợp không có duration.
- 📸 `evidence_13342_extend_reschedule.png`: Ảnh chụp log backend hủy job kick cũ và thiết lập job kick mới khi gia hạn.

---

## 6. QUY TẮC AN TOÀN BACKLOG & MẪU COMMENT

> [!CAUTION]
> **Tuân thủ Mục 3 (Ranh giới đỏ - Điều 10) trong `GEMINI.md`:**
> - Agent **TUYỆT ĐỐI KHÔNG TỰ ĐỔI TRẠNG THÁI TICKET TRÊN BACKLOG**.
> - Quyền chuyển đổi trạng thái (`Resolved` / `Closed` / `Reopen`) thuộc về Tester Nga / Người dùng.

### Mẫu Comment đề xuất khi hoàn tất Verify (Tester có thể copy lên Backlog):

```markdown
Đã tiến hành verify trên môi trường DEV cho ticket SURREALDOLLS-13342 [GMO Sec-42][BE]:
1. Token Agora RTC: Đã loại bỏ hoàn toàn buffer +10s (extra_time_for_longer_ttl_token), TTL được gán chính xác bằng thời lượng phiên 2-shot.
2. Fallback: Đã loại bỏ hoàn toàn fallback 1800s; API trả về mã lỗi hợp lệ khi thiếu tham số thời gian.
3. Server-side Kick: Đã xác thực cơ chế AgoraStreamingService.kick_user được kích hoạt tự động từ server khi đồng hồ phiên chạm 0s, cưỡng chế trục xuất Viewer khỏi channel Agora RTC.
4. Gia hạn (Extend) & Reconnect: Đã kiểm tra tính liên tục khi gia hạn và tính toán đúng TTL còn lại khi kết nối lại theo đồng hồ server.
5. Thống nhất 3 câu hỏi đỏ (mốc 2026年11月) giữa BA, BE và QA: Đạt yêu cầu nghiệm thu cho Milestone 0212.
=> Đề xuất chuyển trạng thái ticket sang [Resolved].
```
