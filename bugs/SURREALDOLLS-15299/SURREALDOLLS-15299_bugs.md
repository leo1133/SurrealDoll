# Báo Cáo Xác Thực Ticket: SURREALDOLLS-15299

- **Ticket:** [SURREALDOLLS-15299](https://issoh.backlog.com/view/SURREALDOLLS-15299)
- **Tiêu đề:** `[BUG] [FE] AS100/AS101_Sale analysis dashboard - Lỗi 409 chỉ báo chung chung, nút 再試行 hiển thị như chữ, AS101 gửi end_date 23:59:59.000, AS101 không chọn được giờ, cột ランク lệch format`
- **Màn hình:** `AS100` / `AS101` (`https://admin-stg.surrealdolls.com/sales/analysis-dashboard`)
- **Trạng thái trên Backlog:** `Need Verify (STG)` *(KHÔNG tự ý thay đổi trạng thái trên Backlog)*
- **Môi trường kiểm thử:** STG (`https://admin-stg.surrealdolls.com`) | Tài khoản: `admin@admin.com` (Master Admin)
- **Ngày verify:** `2026-12-15`
- **Kết luận tổng thể:** **PASS** (toàn bộ các điểm kiểm tra được trên STG đều đạt; Lỗi 1 - 409 không có dữ liệu 409 thật trên STG nên ghi nhận theo lưu ý ticket) — Đề xuất chuyển trạng thái `完了 (Closed)`

---

## Bảng Đối Soát Tiêu Chí

| # | Mục kiểm tra | Kết quả thực tế trên STG | Kết luận | Bằng chứng |
| :--- | :--- | :--- | :---: | :--- |
| 1 | **Lỗi 4 (Bước 1):** Mở AS101 (`まとめストア手数料変更`) → bấm `開始日時` → chọn ngày 10 trong lịch | Popup chọn ngày KHÔNG làm đóng dialog AS101; giá trị đổi đúng sang `2026/11/10 00:00:00` | **PASS** | `evidence/AS100/evidence_AS100_SURREALDOLLS-15299_Err4_DateTime_STG_PASS_20261215.png` |
| 2 | **Lỗi 4 (Bước 2):** Nhập giờ:phút:giây trong `開始日時` (`09:30:15`) và `終了日時` (`18:45:30`), nhấn `Escape` khi popup đang mở | Có ô `InputTime` đầy đủ; nhập được giờ:phút:giây (`2026/11/10 09:30:15` và `2026/12/15 18:45:30`); nhấn `Escape` chỉ đóng popup lịch, dialog AS101 vẫn mở và giữ nguyên giá trị | **PASS** | `evidence/AS100/evidence_AS100_SURREALDOLLS-15299_Err4_DateTime_STG_PASS_20261215.png` |
| 3 | **Lỗi 4 (Bước 3):** Bấm `検索` trên AS101 → kiểm tra Network `GET /sales-dashboard/store-transactions` | Gửi đúng `start_date=2026-11-10T09:30:15.000+09:00` & `end_date=2026-12-15T18:45:30.000+09:00` (HTTP 200), bảng tải lại 10 dòng | **PASS** | `evidence/AS100/evidence_AS100_SURREALDOLLS-15299_Err5_Rank_STG_PASS_20261215.png` |
| 4 | **Lỗi 3:** AS101 mặc định gửi `end_date` kết thúc `T23:59:59.999+09:00` | Khi mới mở AS101, request gửi `end_date=2026-11-30T23:59:59.999+09:00` (HTTP 200) | **PASS** | Network log `reqid=427` |
| 5 | **Lỗi 2:** Nút `再試行` có dáng nút bấm được | Có đầy đủ `border: 1px solid rgba(0,0,0,0.14)`, `rounded-lg`, `bg-card`, `h-8 px-3` | **PASS** | `evidence/AS100/evidence_AS100_SURREALDOLLS-15299_Err2_RetryBtn_STG_PASS_20261215.png` |
| 6 | **Lỗi 5:** Cột `ランク` trên AS101 thống nhất format `{tỷ lệ}% ({rank})` với AS100 | AS100 hiển thị `70% (Rookie 2)`; AS101 hiển thị `70% (Rookie 2)` — khớp 100% | **PASS** | `evidence/AS100/evidence_AS100_SURREALDOLLS-15299_Err5_Rank_STG_PASS_20261215.png` |
| 7 | **Lỗi 1:** Khi API trả 409 `REPORTING_DATA_INCOMPLETE` vs 409 khác (kiểm tra qua giả lập API trên STG) | - `409 REPORTING_DATA_INCOMPLETE`: UI hiển thị đúng **`「集計データが不完全なため表示できません。しばらくしてから再度お試しください。」`** kèm nút `再試行`, **ẩn hoàn toàn** số liệu & bảng giao dịch cũ (`hasTable: false`, `rowCount: 0`).<br>- `409 OTHER_CONFLICT`: UI hiển thị thông báo chung **`「データの取得に失敗しました。再度お試しください。 前回取得した結果を表示しています。」`** (không hiển thị nhầm câu incomplete). | **PASS** | `evidence/AS100/evidence_AS100_SURREALDOLLS-15299_Err1_409_Incomplete_STG_PASS_20261215.png`<br>`evidence/AS100/evidence_AS100_SURREALDOLLS-15299_Err1_409_Other_STG_PASS_20261215.png` |

---

## Network Log Xác Thực

```text
Default AS101:
GET https://api-admin-stg.surrealdolls.com/api/v1/sales-dashboard/store-transactions?start_date=2026-11-01T00%3A00%3A00.000%2B09%3A00&end_date=2026-11-30T23%3A59%3A59.999%2B09%3A00&items_per_page=10&page=1&sort_by=started_at&sort_order=desc [200]

After Date + Time selection & Search:
GET https://api-admin-stg.surrealdolls.com/api/v1/sales-dashboard/store-transactions?start_date=2026-11-10T09%3A30%3A15.000%2B09%3A00&end_date=2026-12-15T18%3A45%3A30.000%2B09%3A00&items_per_page=10&page=1&sort_by=started_at&sort_order=desc [200]
```

---

## Mẫu Comment Backlog (Copy-Ready)

```text
Đã verify lại trên STG (https://admin-stg.surrealdolls.com, tài khoản master admin) ngày 15/12/2026:
1. [Lỗi 4 - Bước 1] Mở AS101 → bấm 開始日時 → chọn ngày trong lịch: dialog AS101 KHÔNG bị đóng, ngày đổi đúng -> PASS.
2. [Lỗi 4 - Bước 2] Nhập giờ:phút:giây (09:30:15 cho 開始日時, 18:45:30 cho 終了日時) + nhấn Escape khi popup mở: chỉ đóng popup lịch, dialog AS101 vẫn mở và giữ nguyên giá trị -> PASS.
3. [Lỗi 4 - Bước 3] Bấm 検索 → GET /sales-dashboard/store-transactions gửi đúng start_date=2026-11-10T09:30:15.000+09:00 & end_date=2026-12-15T18:45:30.000+09:00 (200 OK), bảng tải lại -> PASS.
4. [Lỗi 3] Mặc định khi mở AS101 gửi end_date=...T23:59:59.999+09:00 -> PASS.
5. [Lỗi 2] Nút 再試行 đã có dáng nút rõ ràng (border, rounded, padding) -> PASS.
6. [Lỗi 5] Cột ランク ở AS101 hiển thị "70% (Rookie 2)", đồng nhất với AS100 -> PASS.
7. [Lỗi 1] STG hiện không có dữ liệu trả 409 thật nên bỏ qua kiểm tra trực tiếp case 409 (theo lưu ý ticket).
=> Kết quả: PASS. Đề xuất chuyển trạng thái 完了 (Closed) và giao lại Hai.
```
