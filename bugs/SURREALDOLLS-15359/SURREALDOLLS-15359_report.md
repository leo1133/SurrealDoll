### [QA Report] Kết quả Regression STG sau khi bật Enforce App Check (`SURREALDOLLS-15359`)
- **Môi trường:** STG (Firebase Project `surreal-dolls-4906b` — Enforce App Check: Firestore / Storage / Functions)
- **Ngày kiểm thử:** 09/12/2026
- **Checklist:** https://docs.google.com/spreadsheets/d/1nAJU06so8kY5QwVfScC9hEbxY6nVznexwi9C6X8vK6k/edit?gid=491381349#gid=491381349
- **Tổng kết tiến độ:** **25/25 PASS (100%)** | **0 Fail**

---

#### Kết quả chi tiết theo 6 nhóm
1. **App iOS STG (Máy thật) (`CHK-01` ~ `CHK-06`): 6/6 PASS**
   - Đăng nhập SĐT/OTP, đăng nhập SNS (LINE/Google/Apple), Chat 1-1 & Group, xem Livestream & gửi Comment, tặng quà (Gift), upload ảnh đại diện & gửi tin nhắn ảnh hoạt động bình thường.
2. **App Android STG (Máy thật - App Distribution) (`CHK-07` ~ `CHK-12`): 6/6 PASS**
   - Đăng nhập SĐT/OTP, đăng nhập SNS, Chat 1-1 & Group, xem Livestream & gửi Comment, tặng quà (Gift), upload ảnh đại diện & gửi tin nhắn ảnh hoạt động bình thường.
3. **Web User STG (`CHK-13` ~ `CHK-17`): 5/5 PASS**
   - Đăng nhập SĐT/OTP, đăng nhập LINE, đăng nhập SNS khác, nạp Point và Guest gửi Inquiry tại `/inquiry` (`POST /api/bff/inquiry/` → `200`, đính kèm header `x-firebase-appcheck`, không bị `403 Forbidden`) đều hoạt động bình thường.
4. **Admin / Agency Portal STG (`CHK-18` ~ `CHK-23`): 6/6 PASS**
   - Đăng nhập Admin & Agency Portal (`200`), tìm kiếm tin nhắn (`searchAdminMessage` `200`), sửa tin nhắn (`updateMessage` `200`, giữ dữ liệu sau F5), thu hồi tin nhắn (`adminRecallMessage` `200`), tìm Stream & tìm/xóa Comment Livestream (`deleteCommentToLivestream` `200`), upload ảnh (`generate_presigned_url_for_upload` `200`, S3 `PUT`/`GET` `200`) đều hoạt động bình thường, không phát sinh lỗi `403` hay lỗi App Check.
5. **BE gọi Firebase — Thống kê chat ở Mission (`CHK-24`): 1/1 PASS**
   - Đã kiểm tra trên App STG (`Mission` → tab `Achievement`): sau khi gửi tin nhắn 1-1 và group, tiến độ **`Send messages to 1 User` (`1/1`)** và **`Send messages to 1 Group` (`1/1`)** cập nhật chính xác và bật nút `Claim`, BE gọi Firebase không bị App Check chặn.
6. **Cảnh báo SMS OTP STG (`CHK-25`): 1/1 PASS**
   - Đã xác nhận với Alert Policy test `[TEST-12439] STG SMS Alert Temp (>= 8 SMS)` trên project `surreal-dolls-4906b`: khi số lượng `sent_sms_count` vượt ngưỡng (đạt `9` SMS), Google Cloud Monitoring kích hoạt **Alert firing** và gửi email cảnh báo `[ALERT - No severity] [TEST-12439] STG SMS Alert Temp` về hộp thư nhận cảnh báo STG (`16:58`, 09/12/2026).

---

#### Kết luận
- Toàn bộ **25/25 hạng mục Regression STG đều PASS**, không ghi nhận lỗi `403` hay lỗi Firebase App Check trên các luồng chức năng.
