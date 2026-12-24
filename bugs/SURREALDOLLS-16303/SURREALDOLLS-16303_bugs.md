# BÁO CÁO XÁC THỰC LỖI & RETEST (BUG VERIFICATION REPORT)
## Ticket: [SURREALDOLLS-16303](https://issoh.backlog.com/view/SURREALDOLLS-16303) - Màn hình: `AS100` / `AG200`
### Môi trường xác thực: `DEV` | Ngày kiểm tra: 22/12/2026
### Áp dụng: Quy chuẩn Trụ cột 6 (`Universal_Rules/06_bug_reporting_rule.md`) & Master Policy (`GEMINI.md`)

---

## 1. TỔNG QUAN TÌNH TRẠNG & KẾT LUẬN RETEST

- **Mã Ticket:** `[SURREALDOLLS-16303]`
- **Tiêu đề:** `[BUG] - [AdminBE][AS100][AG200] - AS100 trả 409 REPORTING_DATA_INCOMPLETE: 強制停止 hoàn vé 2-shot không trả lại lô vé (sales_lots) và không ghi meta_data`
- **Màn hình liên quan:** `AS100`, `AG200`
- **Môi trường kiểm tra:** `DEV` (`https://admin-dev.surrealdolls.com` | DB DEV `localhost:15432/surreal`)
- **Dữ liệu test:**
  - Viewer: `HaiLT661` (`user_id: 493`, `wallet_id: 343`)
  - Liver 1: `Nga Nga` (`user_id: 456`, `stream_id: 34049`, detail route ID: `8Ea3kx5ekuUmr2LmHBPmcUbhHXm2`)
  - Liver 2: `Leo Leo` (`stream_id: 34050`)
- **Kết luận thẩm định:** **VERIFIED PASS 100% (FIXED ON DEV)**
- **Đề xuất hành động:** Chuyển trạng thái ticket sang **`Resolved / Closed`** sau khi Dev cập nhật lại trạng thái *(Tester cập nhật thủ công trên Backlog)*.

---

## 2. KẾT QUẢ ĐỐI SOÁT CHI TIẾT TRÊN MÔI TRƯỜNG DEV

| STT | Tiêu chí kiểm thử / Bước tái hiện | Kết quả kỳ vọng (Expected) | Kết quả thực tế trên live (Actual) | Đánh giá | Bằng chứng (Evidence) |
| :-: | :--- | :--- | :--- | :-: | :--- |
| **1** | Viewer `HaiLT661` gửi request 2-shot bằng vé cho Liver 1 (`Nga Nga`, `stream_id: 34049`) | Tạo giao dịch `action_type = 7` ghi đủ `ticket_allocations` theo lô vé | Tx `328148` (`amount: -1`, `request_id_db: 9345`), `lot_id: 47381f5ff7de4e82b091b401f82e2b63`, `cost: 3000`, `allocated_yen_rounded: 2143` | **PASS** | DB DEV (`transactions.id = 328148`) |
| **2** | Admin thực hiện **強制終了** stream `34049` của `Nga Nga` tại `AG200` (lý do `・荒らし行為`) | Hoàn đúng `+1` vé, không hoàn trùng 2 lần; ghi đủ `meta_data`, `reference = live2shot_refund_tx_<orig_id>`, trả lại đúng lô trong `user_tickets.sales_lots` | `POST /api/v1/streams/force-stop-stream` trả **200**. DB tạo đúng **1** giao dịch `328149` (`action_type: 34`, `amount: +1`, `reference: live2shot_refund_tx_328148`), `meta_data` có đủ `original_transaction_id: 328148`, `stream_id: 34049`, `request_id_db: 9345`, `sales.ticket_allocations` trả lại lô `47381f5ff7de4e82b091b401f82e2b63`. App hiển thị `+1` lúc `16:21` không trùng. | **PASS** | [AG200 Force Stop](../../evidence/AS100/evidence_AS100_16303_DEV_01_AG200_forcestop_20261222.png) / [App Ticket History](../../evidence/AS100/evidence_AS100_16303_DEV_02_App_ticket_history_20261222.jpg) |
| **3** | Viewer `HaiLT661` dùng lại vé vừa hoàn gửi request 2-shot cho Liver 2 (`Leo Leo`, `stream_id: 34050`) | Giao dịch mới lấy lại đúng lô vé vừa hoàn, không có `lot_id: null` / `cost: null` | Tx `328150` (`action_type: 7`, `amount: -1`, `request_id_db: 9346`) lấy chính xác `lot_id: 47381f5ff7de4e82b091b401f82e2b63` (`cost: 3000`, `allocated_yen_rounded: 2143`). `user_tickets` (`id: 438`) còn `ticket_total = 4` khớp tổng `sales_lots` (`0 + 4`). | **PASS** | DB DEV (`transactions.id = 328150`, `user_tickets.id = 438`) |
| **4** | Mở màn hình `AS100` (`https://admin-dev.surrealdolls.com/sales/analysis-dashboard`) kỳ `2026/12/01 〜 2026/12/31` | Hiển thị bình thường, **không báo lỗi HTTP 409 `REPORTING_DATA_INCOMPLETE`** | `GET /api/v1/sales-dashboard?...` trả **HTTP 200**. Hiển thị đầy đủ doanh thu (`売上合計: 3,213,713円`, `カラオケ配信以外売上: 497,633円`, `カラオケ配信売上: 18,528円`, `粗利益: 1,970,348円`). | **PASS** | [AS100 Dashboard HTTP 200](../../evidence/AS100/evidence_AS100_16303_DEV_03_AS100_dashboard_200_20261222.png) |

---

## 3. BẰNG CHỨNG HÌNH ẢNH (EVIDENCE)

1. **AG200 — Danh sách live sau khi 強制終了 `Nga Nga`:**
   - ![AG200 Force Stop](../../evidence/AS100/evidence_AS100_16303_DEV_01_AG200_forcestop_20261222.png)
2. **App — Lịch sử vé 2-shot của `HaiLT661` (`-1` lúc `16:18` → `+1` lúc `16:21`, không hoàn trùng):**
   - ![App Ticket History](../../evidence/AS100/evidence_AS100_16303_DEV_02_App_ticket_history_20261222.jpg)
3. **AS100 — Màn hình 売上管理 kỳ `2026/12/01 〜 2026/12/31` trả HTTP 200 bình thường:**
   - ![AS100 Dashboard HTTP 200](../../evidence/AS100/evidence_AS100_16303_DEV_03_AS100_dashboard_200_20261222.png)

---

## 4. MẪU COMMENT CHUẨN SẴN SÀNG CHO BACKLOG

```markdown
【Retest Result】: PASS (DEV)
• Tài khoản test: Viewer HaiLT661 (user_id: 493, wallet_id: 343) | Liver 1: Nga Nga (user_id: 456, stream_id: 34049) | Liver 2: Leo Leo (stream_id: 34050)
• Kết quả kiểm tra:
  1. Gửi request 2-shot cho Liver 1 (tx 328148, -1 vé, lot 47381f5ff7de4e82b091b401f82e2b63).
  2. Admin 強制終了 tại AG200 → hoàn đúng +1 vé (tx 328149, action_type=34, reference=live2shot_refund_tx_328148), đủ meta_data và trả lại đúng lô trong user_tickets.sales_lots; không bị hoàn trùng 2 lần.
  3. Dùng lại vé vừa hoàn cho Liver 2 (tx 328150) → lấy lại đúng lot 47381f5ff7de4e82b091b401f82e2b63 (cost=3000, không null).
  4. Mở AS100 kỳ 2026/12/01 〜 2026/12/31 → GET /api/v1/sales-dashboard trả HTTP 200, hiển thị doanh thu bình thường, không còn lỗi 409 REPORTING_DATA_INCOMPLETE.
```

> ⚠️ **LƯU Ý:** Agent TUYỆT ĐỐI không tự ý đổi trạng thái trên Backlog. Người dùng vui lòng copy mẫu comment và đính kèm 3 file ảnh evidence trong thư mục `evidence/AS100/` lên Backlog.
