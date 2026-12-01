# BÁO CÁO XÁC THỰC LỖI & RETEST (BUG VERIFICATION REPORT)
## Ticket: [SURREALDOLLS-14995](https://issoh.backlog.com/view/SURREALDOLLS-14995) - Màn hình: `BF300` (配信アーカイブ閲覧)
### Môi trường xác thực: `STG` (`admin-stg.surrealdolls.com`) | Ngày kiểm tra: 27/11/2026
### Áp dụng: Quy chuẩn Trụ cột 6 (`Universal_Rules/06_bug_reporting_rule.md`) & Master Policy (`GEMINI.md`)

---

## 1. TỔNG QUAN TÌNH TRẠNG & KẾT LUẬN RETEST

- **Mã Ticket:** `[SURREALDOLLS-14995]`
- **Tiêu đề Bug:** `[BUG] - [BF300 配信アーカイブ閲覧] - Tài khoản 事務所: 視聴者一覧 báo 「視聴者情報を取得できませんでした」 và ギフト演出 lỗi (getGiftTimeline 500)`
- **Màn hình liên quan:** `BF300` (Agency Archive Stream View) & `BF100` (Agency Archive Stream List)
- **Môi trường kiểm tra:** `STG` (Theo đúng định tuyến bắt buộc `Need Verify (STG)`)
- **Tài khoản test:** `agency123` | `123456aA@` (Agency ID: 36, Code: `agency123`, Name: `agency1234`)
- **Bản ghi Archive kiểm tra:** Stream ID `5702` (Streamer: `Nga Nga`, Title: `hhhh`, 520 points)
- **Kết luận thẩm định:** <span style="color:green; font-weight:bold;">VERIFIED PASS (ĐÃ KHẮC PHỤC HOÀN TOÀN)</span>
- **Đề xuất trạng thái trên Backlog:** **`Resolved` / `Closed` (完了)** *(Người dùng/Tester cập nhật chính thức trên Backlog theo Red Line Rule 10)*.
- **Thời gian thực tế (Actual Time):** `0.3h` (~18 phút thực hiện end-to-end trên API và Live Browser STG).

---

## 2. BẢNG CÁC BƯỚC TÁI HIỆN (STEPS TO REPRODUCE) - SECTION 5.0

| # | Hành động (Action) | Dữ liệu đầu vào (Input Data) | Trạng thái tiền điều kiện |
| :--- | :--- | :--- | :--- |
| **1** | Mở trình duyệt, truy cập trang đăng nhập Agency STG | `https://admin-stg.surrealdolls.com/sign-in/agency` | Basic Auth: `suriaru:suriaru` |
| **2** | Đăng nhập tài khoản 事務所 (Agency) | `agency123` / `123456aA@` | Đăng nhập thành công vào Agency Portal |
| **3** | Điều hướng đến màn hình Danh sách Archive (BF100) | Menu bên trái: `配信管理` $\rightarrow$ `配信アーカイブ` (`/agencies/streams/archive-list`) | Danh sách archive hiển thị các bản ghi đã kết thúc |
| **4** | Chọn mở 1 buổi livestream đã kết thúc có tặng quà (BF300) | Nhấn biểu tượng 👁 tại dòng Stream ID `5702` (`/agencies/streams/archive-detail/5702`) | Mở màn hình chi tiết `BF300` |
| **5** | Quan sát khối Danh sách người xem (`視聴者一覧`) | Khu vực bên phải video player: `視聴者一覧` | Kiểm tra danh sách người xem và số point |
| **6** | Phát video và quan sát Hiệu ứng quà (`ギフト演出`) | Bấm nút Phát Video (hoặc tua tới giây 80 nơi có phát sinh quà) | Kiểm tra player và HTTP log của timeline quà |

- **Kết quả kỳ vọng (Expected Result):**
  - Khối `視聴者一覧` hiển thị danh sách người xem kèm tổng số point (ví dụ: `Yến Nguyễn (ID102) - ポイント: 520`), không bị lỗi `「視聴者情報を取得できませんでした」`.
  - Endpoint `gift-timeline` trả về HTTP 200 OK; player không báo lỗi HTTP 500 khi đọc timeline quà.
- **Kết quả thực tế cũ (Actual Result trước khi fix):**
  - Khối `視聴者一覧` báo lỗi `「視聴者情報を取得できませんでした」` do Firestore Security Rules chặn quyền đọc document của Agency.
  - Endpoint `getGiftTimeline` trả về HTTP 500 do lỗi phân quyền và mapping sai exception.
- **Kết quả thực tế sau khi retest (Actual Result hiện tại):**
  - Khối `視聴者一覧` hiển thị chính xác `Yến Nguyễn (ID102) - ポイント: 520` từ endpoint scoped `/participants`.
  - Endpoint `/gift-timeline` trả về HTTP 200 OK với danh sách Gift events, video phát mượt mà, console sạch hoàn toàn không có lỗi 500.

---

## 3. BẢNG ĐỐI SOÁT TIÊU CHÍ KỸ THUẬT CHI TIẾT

| STT | Tiêu chí kiểm thử | Kết quả kỳ vọng (Expected) | Kết quả thực tế trên STG (Actual) | Đánh giá | Trạng thái kỹ thuật |
| :-: | :--- | :--- | :--- | :-: | :--- |
| **1** | **API Scoped Danh sách người xem** | `GET /api/v1/my-agency/streams/archive-stream/{id}/participants` trả về HTTP 200 | Trả về HTTP 200 OK, payload gồm viewer `Yến Nguyễn (ID102)`, total_point_sent: 520 | **PASS** | Backend đạt chuẩn |
| **2** | **API Scoped Timeline quà** | `GET /api/v1/my-agency/streams/archive-stream/{id}/gift-timeline` trả về HTTP 200 | Trả về HTTP 200 OK, payload đầy đủ các sự kiện quà (`gift_id: 59`, `gift_id: 50`) | **PASS** | Backend đạt chuẩn |
| **3** | **Hiển thị Danh sách người xem (視聴者一覧) trên UI** | Hiển thị tên người xem + avatar + số point, không có thông báo lỗi | Hiển thị rõ ràng `Yến Nguyễn (ID102)` kèm `ポイント: 520`, không có thông báo lỗi | **PASS** | UI đạt 100% |
| **4** | **Phát video livestream & Hiệu ứng quà trên UI** | Video phát bình thường, không văng lỗi HTTP 500 | Video phát tốt từ S3 STG, timeline quà load thành công qua network (reqid=387 [200]) | **PASS** | Zero error 500 |

---

## 4. LOG ĐỐI SOÁT NETWORK & DOM THỰC TẾ TRÊN STG

### 4.1. Trích xuất HTTP Network Requests từ Live Browser:
```http
GET https://api-admin-stg.surrealdolls.com/api/v1/my-agency/streams/archive-stream/5702/participants?limit=20
Authorization: Bearer <agency_token>

HTTP/2 200 OK
{
  "items": [
    {
      "uid": "4LVro7yei0VmbzPlbwFj1BcOQA63",
      "internal_user_id": 102,
      "total_point_sent": 520,
      "display_name": "Yến Nguyễn",
      "profile_image_url": "https://lh3.googleusercontent.com/...",
      "is_agency_liver": false
    }
  ],
  "next_cursor": null,
  "has_more": false
}

---
GET https://api-admin-stg.surrealdolls.com/api/v1/my-agency/streams/archive-stream/5702/gift-timeline?limit=1000
Authorization: Bearer <agency_token>

HTTP/2 200 OK
{
  "stream_start_ts_ms": 1795161452000,
  "events": [
    {
      "event_type": "GIFT_SENT",
      "gift_id": "59",
      "event_ts_ms": 1795161535185,
      "phase": "DEFAULT_GIFT",
      "gift_price": 100,
      "gift_count": 1,
      "stream_id": "5702"
    }
  ]
}
```

---

## 5. BẰNG CHỨNG XÁC THỰC TRỰC QUAN (VISUAL EVIDENCE & HIGHLIGHT 3PX)

1. **Ảnh 1 - Toàn cảnh màn BF300 (Player & 視聴者一覧 có Highlight xanh 3px và Badge PASS):**  
   - Đường dẫn: [evidence_BF300_SURREALDOLLS-14995_STG_PASS_20261127.png](file:///home/nga/Documents/SurrealDoll/evidence/BF300/evidence_BF300_SURREALDOLLS-14995_STG_PASS_20261127.png)
   - Bounding Box: Viền xanh `#16a34a` (3px) bao quanh Video Player và khối `視聴者一覧`.
2. **Ảnh 2 - Cận cảnh khối 視聴者一覧 (Hiển thị người xem Yến Nguyễn ID102, 520 points):**  
   - Đường dẫn: [evidence_BF300_SURREALDOLLS-14995_STG_PASS_20261127_viewer_detail.png](file:///home/nga/Documents/SurrealDoll/evidence/BF300/evidence_BF300_SURREALDOLLS-14995_STG_PASS_20261127_viewer_detail.png)
   - Chi tiết: Khối danh sách người xem hiển thị đúng tên, ID, và điểm số người xem gửi.

---

## 6. MẪU COMMENT CHUẨN SẴN SÀNG CHO BACKLOG

### 📝 Bản Tiếng Việt:
```markdown
【Verify STG - SURREALDOLLS-14995】: PASS

■ Môi trường & Tài khoản:
- Môi trường: STG (https://admin-stg.surrealdolls.com)
- Tài khoản: 事務所 agency123 / 123456aA@
- Dữ liệu kiểm tra: Stream ID 5702 (Streamer: Nga Nga, Archive có viewer & quà)

■ Kết quả xác thực:
1. Danh sách người xem (視聴者一覧):
   - Không còn lỗi 「視聴者情報を取得できませんでした」.
   - Hiển thị chính xác thông tin người xem: Yến Nguyễn (ID102) - ポイント: 520.
   - Endpoint /my-agency/streams/archive-stream/5702/participants trả về HTTP 200 OK.
2. Hiệu ứng quà (ギフト演出):
   - Endpoint /my-agency/streams/archive-stream/5702/gift-timeline trả về HTTP 200 OK, tải đầy đủ timeline quà.
   - Video phát bình thường, không phát sinh lỗi HTTP 500 hay unhandled console error.

■ Evidence đính kèm:
- evidence_BF300_SURREALDOLLS-14995_STG_PASS_20261127.png (Toàn cảnh kèm highlight 3px)
- evidence_BF300_SURREALDOLLS-14995_STG_PASS_20261127_viewer_detail.png (Cận cảnh 視聴者一覧)

■ Đề xuất trạng thái: Resolved / Closed (完了)
```

### 🇯🇵 Bản Tiếng Nhật:
```markdown
【Verify STG - SURREALDOLLS-14995】: PASS

■ 確認環境 & アカウント:
- 環境: STG (https://admin-stg.surrealdolls.com)
- アカウント: 事務所 agency123
- 対象データ: 配信アーカイブ ID 5702 (ライバー: Nga Nga, 視聴者・ギフトあり)

■ 確認結果:
1. 視聴者一覧:
   - 「視聴者情報を取得できませんでした」のエラーが解消されていることを確認。
   - 視聴者情報（Yến Nguyễn ID102 / 520ポイント）が正しく表示されることを確認。
   - API /my-agency/streams/archive-stream/5702/participants が正常応答（HTTP 200 OK）。
2. ギフト演出:
   - API /my-agency/streams/archive-stream/5702/gift-timeline が正常応答（HTTP 200 OK）。
   - 動画再生時にHTTP 500エラーが発生しないことを確認。

■ エビデンス:
- evidence_BF300_SURREALDOLLS-14995_STG_PASS_20261127.png
- evidence_BF300_SURREALDOLLS-14995_STG_PASS_20261127_viewer_detail.png

■ ステータス変更の提案: Resolved / 完了
```
