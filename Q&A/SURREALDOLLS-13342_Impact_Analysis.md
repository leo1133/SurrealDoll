# BÁO CÁO PHÂN TÍCH TASK & TÁC ĐỘNG BẢO MẬT (TASK IMPACT & SECURITY ANALYSIS)
## Ticket Backlog: `SURREALDOLLS-13342`
### Tiêu đề: `[GMO Sec-42][BE] - Token 2shot: bỏ buffer +10s (extra_time_for_longer_ttl_token) và fallback 1800s; thêm server-side kick (AgoraStreamingService.kick_user) khi hết giờ; chốt 3 câu hỏi đỏ (mốc 2026年11月)`
### Áp dụng: Quy chuẩn Trụ cột 1 (`Universal_Rules/01_core_spec_analysis_rule.md` - Flow 2) & Trụ cột 8 (`Universal_Rules/08_task_estimation_rule.md`) & Master Policy (`GEMINI.md`)
### Thời điểm lập báo cáo: 2026-11-30 16:35:00

---

## 1. ĐỊNH VỊ PHẠM VI TÍNH NĂNG (FEATURE CONTEXT)

| Thuộc tính | Chi tiết Bóc tách Nghiệp vụ & Kỹ thuật |
| :--- | :--- |
| **Mã Ticket** | `[SURREALDOLLS-13342]` |
| **Link Ticket** | [SURREALDOLLS-13342](https://issoh.backlog.com/view/SURREALDOLLS-13342) |
| **Loại Ticket** | `タスク` (Task Backend & Security Check) |
| **Hạng mục Bảo mật** | `GMO Sec-42` (Khắc phục lỗ hổng quản lý phiên và cấp phát Token Agora RTC kênh trả phí 2-shot) |
| **Trạng thái Backlog** | `Need Verify (Dev)` |
| **Milestone / Hạn chót** | `0212 (T4) - Release` \| **Hạn hoàn thành:** 30/11/2026 (Hôm nay) |
| **Ước lượng định mức (Est)** | `0.37h` (~22 phút) theo quy chuẩn [Rule 08](../Universal_Rules/08_task_estimation_rule.md) |
| **Phạm vi Màn hình & Module** | • **Viewer App:** `I301` (Đăng ký 2-shot), `I303` (Phòng Live 2-shot), `I304` (Gia hạn 2-shot), `I3031` (Kết nối lại 2-shot).<br>• **Streamer App:** `M300` (Phòng phát 2-shot), `M3001` (Kết nối lại khi dở), `M3002` (Xử lý gia hạn), `M302` (Duyệt danh sách 2-shot).<br>• **Backend Service:** `AgoraStreamingService` (Hàm `kick_user`), Agora Token Builder & Scheduled Expire Workers. |

---

## 2. PHÂN TÍCH NGUYÊN NHÂN & THAY ĐỔI KỸ THUẬT (TECHNICAL IMPACT ANALYSIS)

```mermaid
flowchart TD
    subgraph Legacy_Flow["Cơ chế Cũ (Lỗ hổng GMO Sec-42)"]
        L1["Phiên 2-shot được duyệt (VD: 60s)"] --> L2["BE sinh Agora Token: TTL = duration + 10s (buffer)<br>Hoặc Fallback = 1800s (30 phút)"]
        L2 --> L3["Hết giờ hiển thị trên Client"]
        L3 --> L4["Phụ thuộc Client tự rời phòng<br>RỦI RO: Token còn hạn -> User mod app tiếp tục xem trộm!"]
    end

    subgraph Patched_Flow["Cơ chế Mới (Đã khắc phục theo GMO Sec-42)"]
        P1["Phiên 2-shot được duyệt (VD: 60s)"] --> P2["BE sinh Agora Token chuẩn xác:<br>TTL = đúng thời lượng (0s buffer)<br>TRIỆT TIÊU FALLBACK 1800s"]
        P2 --> P3["Backend khởi chạy Scheduler / Celery Timer theo đúng duration"]
        P3 --> P4["Hết giờ phiên (Countdown = 0)"]
        P4 --> P5["Backend CHỦ ĐỘNG GỌI: AgoraStreamingService.kick_user<br>Trục xuất cưỡng chế Viewer khỏi Channel Agora RTC"]
        P5 --> P6["Đóng phiên an toàn 100%, bảo vệ dữ liệu trả phí"]
    end
```

### 2.1. Bóc tách 3 điểm thay đổi cốt lõi phía Backend:

1. **Triệt tiêu Buffer +10s (`extra_time_for_longer_ttl_token`):**
   - **Trước đây:** Nhằm bù trừ trễ mạng (Network latency/jitter), hệ thống tự ý cộng dồn 10 giây vào hạn sống của Agora RTC Token (`token_ttl = session_duration + 10`). Lỗ hổng này bị đối tác GMO đánh giá rủi ro cao vì người dùng có thể nghe lén luồng 2-shot thêm 10 giây miễn phí.
   - **Hiện tại:** Bỏ hoàn toàn biến `extra_time_for_longer_ttl_token`. Thời hạn TTL của Token được gán chính xác bằng thời lượng thực tế của phiên 2-shot được duyệt.

2. **Xóa bỏ Fallback mặc định 1800s (30 phút):**
   - **Trước đây:** Khi logic tính toán thời gian bị lỗi hoặc thiếu tham số thời gian kết thúc, hệ thống fallback cấp token có hạn 1800s.
   - **Hiện tại:** Loại bỏ 100% fallback 1800s. Nếu thiếu tham số thời gian, API bắt buộc từ chối xử lý và ném ngoại lệ (`400 Bad Request` hoặc `422 Unprocessable Entity`), không cấp token bừa bãi.

3. **Cơ chế Cưỡng chế Trục xuất Server-Side (`AgoraStreamingService.kick_user`):**
   - Khi phiên 2-shot bắt đầu, Backend đồng thời kích hoạt bộ đếm thời gian (Scheduler / Background Job / Redis Expire Event).
   - Ngay khi phiên chạm mốc kết thúc, Backend gọi trực tiếp Agora REST Channel Management API thông qua service `AgoraStreamingService.kick_user(channel_name, uid)` để ngắt kết nối của Viewer từ phía máy chủ, ngăn chặn tuyệt đối tình trạng client cố tình chiếm giữ channel.

---

## 3. CHỐT 3 CÂU HỎI ĐỎ (MỐC RELEASE 2026年11月)

> [!IMPORTANT]
> **3 Câu hỏi đỏ (Red Questions)** là các điểm nút then chốt về mặt kiến trúc & trải nghiệm người dùng được chốt lại giữa BA, Dev Backend và QA cho kỳ Release tháng 11/2026:

| Mã | Câu Hỏi Đỏ Cốt Lõi | Nguy Cơ Kỹ Thuật & Nghiệp Vụ | Phương Án Thống Nhất Đã Chốt (Resolution) | Trạng Thái |
| :---: | :--- | :--- | :--- | :---: |
| **RED-Q1** | **Bỏ buffer +10s thì Client có bị ngắt kết nối đột ngột hoặc lỗi Agora SDK khi mạng giật lag không?** | Nếu token hết hạn trước khi client kịp nhận thông báo hết giờ, Agora SDK có thể kích hoạt event ngắt kết nối bất thường, gây crash UI hoặc mất dialog thông báo kết thúc 2-shot. | **ĐÃ CHỐT:**<br>1. Token Agora được set TTL đúng bằng `duration`.<br>2. Client lắng nghe callback `onTokenPrivilegeWillExpire` (30s trước khi hết hạn) để hiện banner đếm ngược.<br>3. Khi countdown về 0, UI tự động hiển thị modal kết thúc phiên `I303` chuẩn spec; lệnh server `kick_user` kích hoạt đúng tại thời điểm $T_{\text{expire}}$, đảm bảo tính nguyên vẹn bảo mật mà không gây crash app. | `CHỐT (Done)` |
| **RED-Q2** | **Xử lý Gia hạn (Extend 2-shot `I304` / `M3002`): Làm sao để tránh việc Backend kick nhầm khi vừa gia hạn thành công sát giờ?** | Nếu Viewer gửi yêu cầu gia hạn và Streamer đồng ý ở giây cuối cùng (còn 2-5 giây), job kick cũ có thể đã được đẩy vào hàng đợi thực thi, dẫn đến nguy cơ kick nhầm dù đã trả Point gia hạn. | **ĐÃ CHỐT:**<br>1. Khi Streamer duyệt gia hạn thành công: Backend lập tức cập nhật `expire_at += extend_duration`.<br>2. Backend **HỦY BỎ (Cancel/Revoke)** Scheduled Job kick cũ bằng Job ID / Task Lock duy nhất trong Redis.<br>3. Khởi tạo Scheduled Job kick mới tương ứng với timestamp mới.<br>4. Backend cấp Agora Token mới (Renew Token) với TTL bằng thời lượng gia hạn và phát qua WebSocket/Push tới Client. | `CHỐT (Done)` |
| **RED-Q3** | **Xử lý Mất mạng / Rớt kết nối giữa chừng (`I3031` / `M3001`): Thời gian đếm ngược có tạm dừng không và cấp token reconnect thế nào?** | Nếu tính tạm dừng khi Viewer rớt mạng, người dùng có thể gian lận bằng cách tắt mạng để kéo dài thời gian nói chuyện 2-shot. | **ĐÃ CHỐT:**<br>1. Thời gian 2-shot tính theo **đồng hồ thực tế của Server (Wall-Clock Time)**, tuyệt đối **KHÔNG TẠM DỪNG** khi có bên rớt mạng.<br>2. Khi Viewer kết nối lại (`I3031`): Backend tính `remaining_ttl = expire_at - current_time`. Nếu `remaining_ttl > 0`, cấp token mới đúng bằng `remaining_ttl`.<br>3. Nếu `remaining_ttl <= 0`: Không cấp token, job `kick_user` dọn dẹp channel và chuyển trạng thái phòng về kết thúc. | `CHỐT (Done)` |

---

## 4. MA TRẬN TIÊU CHÍ NGHIỆM THU (ACCEPTANCE CRITERIA CHECKLIST)

| Mã AC | Tiêu chí Nghiệm thu (Acceptance Criteria) | Phạm vi Đối soát | Mức độ | Phương thức Kiểm thử |
| :---: | :--- | :--- | :---: | :--- |
| **AC-01** | Token Agora RTC sinh ra có TTL khớp chính xác 100% thời lượng phiên (Không cộng thêm buffer +10s) | Backend API / Token Builder | **Critical** | Trích xuất payload Agora Token, giải mã `privilegeExpiredTs` so sánh với `created_at + duration`. |
| **AC-02** | Xóa bỏ hoàn toàn fallback 1800s; request thiếu duration phải trả lỗi `400/422` thay vì sinh token 30 phút | Backend API | **Critical** | Gọi API tạo 2shot token với payload thiếu duration hoặc duration không hợp lệ. |
| **AC-03** | Server tự động gọi `AgoraStreamingService.kick_user` ngay khi hết giờ phiên 2-shot | Backend Service & Agora RTC | **Critical** | Giữ kết nối Agora trên client sau khi hết giờ; kiểm tra log server và sự kiện Viewer bị trục xuất khỏi channel. |
| **AC-04** | Khi Viewer gia hạn thành công (`I304` / `M3002`), lệnh kick cũ bị hủy và cập nhật thời gian kick mới | App & Backend | **Critical** | Gia hạn ở 10 giây cuối cùng; kiểm tra phiên không bị ngắt quãng và kéo dài đúng thời gian gia hạn. |
| **AC-05** | Khi Viewer rớt mạng và Reconnect (`I3031`), token mới có TTL đúng bằng `remaining_ttl` (thời gian còn lại) | App & Backend | **High** | Tắt wifi 15s rồi bật lại; kiểm tra token mới cấp có TTL = `duration - 15s`. |
| **AC-06** | Kết thúc phiên 2-shot, Streamer và Viewer chuyển trạng thái giao diện đúng chuẩn, hoàn trả phòng live thường | Client App (`I303`, `M300`) | **High** | Quan sát giao diện 2 bên sau khi lệnh kick hoàn tất; hệ thống quay về màn hình live thông thường không phát sinh lỗi. |

---

## 5. KẾ HOẠCH & BẰNG CHỨNG XÁC THỰC (VERIFICATION & EVIDENCE PLAN)

- **Môi trường bắt buộc:** `DEV` (Đúng quy chuẩn [TEST_CONFIG.md](../TEST_CONFIG.md) và [Rule 06](../Universal_Rules/06_bug_reporting_rule.md) cho trạng thái `Need Verify (Dev)`).
- **Thư mục lưu Evidence:** `evidence/SURREALDOLLS-13342/`
- **Quy chuẩn chụp ảnh:** Viền khung nổi bật (Bounding Box) 3px màu xanh `#16a34a` (nếu Pass) hoặc đỏ `#ef4444` (nếu Reopen), kèm Badge định danh `[SURREALDOLLS-13342]`.
- **Danh mục ảnh / Log nghiệm thu:**
  1. `evidence_13342_token_ttl_nobuffer.png`: Log giải mã Agora Token chứng minh TTL = đúng thời lượng, không có +10s buffer.
  2. `evidence_13342_kick_user_serverside.png`: Log thực thi `AgoraStreamingService.kick_user` từ Backend khi phiên chạm mốc hết giờ.
  3. `evidence_13342_fallback_rejected.png`: Log API từ chối cấp token fallback khi thiếu thông số duration.
  4. `evidence_13342_extend_reschedule.png`: Log hủy job kick cũ và tái lập lịch job kick mới khi gia hạn thành công.
