# Báo cáo Verify Bug — SURREALDOLLS-15048 (`AS100`)

## 1. Thông tin chung
- **Ticket:** [SURREALDOLLS-15048](https://issoh.backlog.com/view/SURREALDOLLS-15048) — `[Fix bug production] [BUG] - AS100 báo lỗi 409`
- **Issue Type:** `HOTFIX` | **Trạng thái Backlog:** `Need Verify (Dev)` | **Milestone:** `0912 (T4) - Release`
- **Màn hình:** `AS100` — 売上管理 (`https://admin.surrealdolls.com/sales/analysis-dashboard`)
- **Môi trường xác thực:** **DEV** (`https://admin-dev.surrealdolls.com`) & **PROD** (`https://admin.surrealdolls.com`, Read-Only)
- **Nguyên nhân & Cách xử lý (từ BE):** Do trước đây chỉnh sửa số dư trực tiếp trong DB PROD không qua luồng thanh toán chuẩn (`firebase -> 2 worker`) khiến `GET /api/v1/sales-dashboard` không trace được nguồn tiền và trả về HTTP `409`. BE (`Mume_バック`) đã xóa dữ liệu transaction gây lỗi trực tiếp trên DB PROD ngày 08/12/2026 (**không phát sinh PR code**).
- **Ngày verify:** `09/12/2026`
- **Kết quả tổng thể:** **PASS (cả DEV và PROD)**

---

## 2. Bảng đối soát kết quả Verify

### A. Trên môi trường DEV (`https://admin-dev.surrealdolls.com/sales/analysis-dashboard`)

| # | Kịch bản kiểm tra | API Endpoint & HTTP Status | Kết quả thực tế trên DEV | Kết luận |
| :---: | :--- | :--- | :--- | :---: |
| **1** | **Mặc định kỳ tháng 11/2026 (`先月`: `2026/11/01 〜 2026/11/30`)** | `GET https://api-admin-dev.surrealdolls.com/api/v1/sales-dashboard?...`<br>Status: **`200 OK`** | - Không có lỗi `409`, không có banner lỗi<br>- KPI hiển thị đầy đủ (`売上合計: 68,376 円`, `粗利益: 55,976 円`, bảng giao dịch `全 43 件`) | **PASS** |
| **2** | **Lọc kỳ tháng 12/2026 (`今月`: `2026/12/01 〜 2026/12/31`)** | `GET https://api-admin-dev.surrealdolls.com/api/v1/sales-dashboard?...`<br>Status: **`200 OK`** | - Không có lỗi `409`, không có banner lỗi<br>- KPI hiển thị đầy đủ (`売上合計: 1,780,451 円`, `粗利益: 1,196,550 円`, bảng giao dịch `全 402 件`) | **PASS** |

### B. Trên môi trường PROD (`https://admin.surrealdolls.com/sales/analysis-dashboard` — Read-Only)

| # | Kịch bản kiểm tra | API Endpoint & HTTP Status | Kết quả thực tế trên PROD | Kết luận |
| :---: | :--- | :--- | :--- | :---: |
| **1** | **Truy cập `AS100` kỳ tháng 11/2026 (mặc định `先月` & lọc `2026/11/01 〜 2026/11/30`)** — kỳ trước đây báo `409` | `GET https://api-admin.surrealdolls.com/api/v1/sales-dashboard?start_date=2026-11-01T00:00:00.000+09:00&end_date=2026-11-30T23:59:59.999+09:00&page=1&items_per_page=10&sort_by=started_at&sort_order=desc`<br>Status: **`200 OK`** | - Không còn lỗi `409`<br>- Không còn banner `データの取得に失敗しました。再試行してください。`<br>- `missing_sources: []`, `excluded_legacy_transactions_count: 0`, các KPI card và bảng `各取引の詳細` hiển thị bình thường (`全 0 件`) | **PASS** |
| **2** | **Lọc kỳ tháng 12/2026 (`今月`: `2026/12/01 〜 2026/12/31`)** | `GET https://api-admin.surrealdolls.com/api/v1/sales-dashboard?start_date=2026-12-01T00:00:00.000+09:00&end_date=2026-12-31T23:59:59.999+09:00&page=1&items_per_page=10&sort_by=started_at&sort_order=desc`<br>Status: **`200 OK`** | - Không có lỗi `409` / `4xx` / `5xx`<br>- Không có banner lỗi<br>- KPI card và bảng giao dịch hiển thị bình thường | **PASS** |

---

## 3. Bằng chứng trực quan (Evidence — Highlight 3px `#16a34a`)
1. **AS100 trên DEV — Kỳ tháng 11/2026 (`2026/11/01 〜 2026/11/30`, HTTP `200 OK`):** [evidence_AS100_15048_DEV_20261209.png](file:///home/nga/Documents/SurrealDoll/evidence/AS100/evidence_AS100_15048_DEV_20261209.png)
2. **AS100 trên DEV — Kỳ tháng 12/2026 (`2026/12/01 〜 2026/12/31`, HTTP `200 OK`):** [evidence_AS100_15048_DEV_dec2026_20261209.png](file:///home/nga/Documents/SurrealDoll/evidence/AS100/evidence_AS100_15048_DEV_dec2026_20261209.png)
3. **AS100 trên PROD — Kỳ tháng 11/2026 (`2026/11/01 〜 2026/11/30`, HTTP `200 OK`):** [evidence_AS100_15048_PROD_nov2026_20261209.png](file:///home/nga/Documents/SurrealDoll/evidence/AS100/evidence_AS100_15048_PROD_nov2026_20261209.png)
4. **AS100 trên PROD — Kỳ tháng 12/2026 (`2026/12/01 〜 2026/12/31`, HTTP `200 OK`):** [evidence_AS100_15048_PROD_default_20261209.png](file:///home/nga/Documents/SurrealDoll/evidence/AS100/evidence_AS100_15048_PROD_default_20261209.png)

---

## 4. Đề xuất trạng thái & Mẫu comment Backlog
- **Đề xuất trạng thái:** **`Closed`** (hoặc **`Resolved`** theo quy trình team — bug PROD đã được khắc phục hoàn toàn và xác thực trực tiếp trên PROD). *(Không tự ý thay đổi trạng thái trên Backlog theo quy định).*
- **Mẫu comment copy lên Backlog:**

```text
[Verify PROD - PASS] Đã kiểm tra SURREALDOLLS-15048 trực tiếp trên môi trường PROD (https://admin.surrealdolls.com/sales/analysis-dashboard — màn AS100, chỉ đọc):

1. Kỳ tháng 11/2026 (mặc định 先月: 2026/11/01 〜 2026/11/30): PASS
   - API GET /api/v1/sales-dashboard trả về 200 OK (không còn 409).
   - Không còn banner lỗi "データの取得に失敗しました。再試行してください。".
   - Các KPI tổng hợp và bảng 各取引の詳細 hiển thị bình thường (missing_sources: [], excluded_legacy_transactions_count: 0).
2. Kỳ tháng 12/2026 (今月: 2026/12/01 〜 2026/12/31): PASS
   - API GET /api/v1/sales-dashboard trả về 200 OK, UI hiển thị bình thường, không phát sinh lỗi.

Đề xuất: Đóng ticket (Closed).
```
