# Bảng đánh dấu xác nhận kết quả test (SURREALDOLLS-14804 & SURREALDOLLS-14805)

---

## 1. SURREALDOLLS-14804
- **Link:** https://issoh.backlog.com/view/SURREALDOLLS-14804
- **Tiêu đề:** `[Livestream][TEST] - Triển khai chống quay/chụp màn hình (録画・スクショ防止) phía viewer iOS/Android`

@Mume_ウエン Em gửi chị bảng xác nhận kết quả phía viewer ạ:

| Mục (phía viewer) | Expected | Đã test chưa (Có/Chưa) | Máy / OS / build | Kết quả | Evidence ở đâu |
| --- | --- | --- | --- | --- | --- |
| Android chụp màn hình | Đen toàn màn, kể cả màn con | | | | |
| iOS chụp màn hình | Vùng video đen (comment/UI khác vẫn thấy) | | | | |
| Android quay màn hình | Video đen | | | | |
| iOS quay màn hình / AirPlay | Toàn màn đen + tắt tiếng; dừng quay thì hình + tiếng trở lại | | | | |
| PiP trong / ngoài app | Vùng video đen | | | | |
| Tiếng khi quay (Android) | Không ghi được tiếng live | | | | |
| Màn khoá / スタンバイ / レコメンド | Chặn như trên | | | | |
| Rời live | Chụp/quay lại bình thường | | | | |

---

## 2. SURREALDOLLS-14805
- **Link:** https://issoh.backlog.com/view/SURREALDOLLS-14805
- **Tiêu đề:** `[Livestream][Test] - Chống quay/chụp màn hình (録画・スクショ防止) phía streamer khi phát karaoke iOS/Android`
- **Sheet 15259:** https://docs.google.com/spreadsheets/d/1j1CtnETyAwex7lqzvuA9yzJhpDDNB2pHQ5sVRlztLNM/edit?gid=51304412#gid=51304412

@Mume_ウエン Em gửi chị bảng xác nhận kết quả phía streamer khi phát karaoke ạ:

| Mục (phía streamer, khi phát karaoke) | Expected | Đã test chưa (Có/Chưa) | Máy / OS / build | Kết quả | Evidence ở đâu |
| --- | --- | --- | --- | --- | --- |
| Android chụp / quay màn hình | Đen, kể cả màn con | | | | |
| iOS chụp màn hình | Ảnh đen | | | | |
| iOS quay màn hình | Karaoke tạm dừng + cảnh báo, tắt quay thì bấm Resume. Ghi rõ video quay ra đen hay vẫn thấy hình (sheet #18 đang ghi "ra đen") | | | | |
| Hình / tiếng phát cho viewer | Viewer xem bình thường, kể cả sau khi Resume | | | | |
| テスト配信 phát karaoke | Ghi rõ có bị chặn hay không (sheet #32 đang ghi "có chặn") | | | | |
| Live thường | Chụp / quay bình thường | | | | |
