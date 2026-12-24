# BÁO CÁO XÁC THỰC LỖI & RETEST (BUG VERIFICATION REPORT)
## Ticket: [SURREALDOLLS-15781](https://issoh.backlog.com/view/SURREALDOLLS-15781) - Màn hình: `AS100`
### Môi trường xác thực: `STG` (`admin-stg.surrealdolls.com` / `api-admin-stg` commit `325d017`, build `2026-12-21T08:27:32Z`) | Ngày kiểm tra: 22/12/2026
### Áp dụng: Quy chuẩn Trụ cột 6 (`Universal_Rules/06_bug_reporting_rule.md`) & Master Policy (`GEMINI.md`)

---

## 1. TỔNG QUAN TÌNH TRẠNG & KẾT LUẬN RETEST

- **Mã Ticket:** `[SURREALDOLLS-15781]`
- **Tiêu đề:** `[BUG] - [AdminBE][AS100] - Doanh thu: thù lao (GOLD → yên) và phí karaoke đang cắt phần lẻ ở bước trung gian, trái quy tắc KH chốt (chỉ cắt dưới 1 yên ở số cuối giao dịch)`
- **Trạng thái hiện tại trên Backlog:** `Need Verify (STG)`
- **Màn hình liên quan:** `AS100` (`売上管理` — `/sales/analysis-dashboard`)
- **Môi trường kiểm tra:** `STG` (định tuyến nghiêm ngặt theo trạng thái `Need Verify (STG)`)
- **Build kiểm tra:** `surreal-app-backend` branch `staging`, commit `325d0176cfa217ae0de571092def7ac1e1061bbd` (`2026-12-21T08:27:32Z`)
- **Kết luận thẩm định:** <span style="color:green; font-weight:bold;">VERIFIED PASS 100% (FIXED)</span> *(trên toàn bộ dữ liệu giao dịch mới sau deploy PR #2767 & PR #2813, bao gồm stream Karaoke `6330` ngày 22/12/2026)*
- **Đề xuất hành động:** Chuyển trạng thái ticket sang **`処理済み` (Resolved)** giao chị Uyên *(Tester cập nhật thủ công trên Backlog)*.
  - *Lưu ý vận hành:* Dữ liệu cũ trước deploy (`transactions:14209` ngày 03/12/2026, `revision: 0`) vẫn đang là `-797` do PR không backfill tự động; chỉ đổi sang `-796` khi BE/DevOps chạy lại ledger projection cho kỳ 03/12.
- **Actual Time:** `0.75h` (45 phút verify đầy đủ UI, API, CSV và giao dịch mới trên live STG)

---

## 2. KẾT QUẢ ĐỐI SOÁT CHI TIẾT TRÊN MÔI TRƯỜNG STG

| STT | Hạng mục kiểm thử (AS100 STG) | Kết quả kỳ vọng (Expected) | Kết quả thực tế trên live STG (Actual) | Đánh giá | Bằng chứng (Evidence) |
| :-: | :--- | :--- | :--- | :-: | :--- |
| **1** | **Cắt số âm về phía 0 (`truncate_yen` — PR #2813) trên giao dịch Karaoke GP mới (`stream 6330`, 22/12/2026)** | `12 GP × 40% = 4.8 → -4.8 × 30% = -1.44 → trunc = -1` (code cũ `floor` ra `-2`) | Cả **5/5 giao dịch `12 GP`** (`transactions:15629, 15632, 15633, 15634, 15635`, `Leo Leo → vu vu 40%`) đều trả **`karaoke_fee = -1`**, `gross_profit = -3` (`0 - 4 - (-1)`). *(Lưu ý: dòng cũ `14209` ngày 03/12 `revision: 0` chưa backfill nên vẫn `-797`)* | **PASS** | [6330_rows_PASS](file:///home/nga/Documents/SurrealDoll/evidence/AS100/evidence_AS100_SURREALDOLLS-15781_STG_PASS_6330_rows_20261222.png) · [6330_summary_PASS](file:///home/nga/Documents/SurrealDoll/evidence/AS100/evidence_AS100_SURREALDOLLS-15781_STG_PASS_6330_summary_20261222.png) |
| **2** | **Giao dịch quà / GOLD lẻ (`Point × tỷ lệ × tỷ giá GOLD→yên`, cắt ở số cuối)** | Số trên màn khớp số tự tính | `15630`/`15637` (`1,231 P × 40% = 492.4 → 492`), `15629` (`12 GP × 40% = 4.8 → 4`), `15186`/`15198` — khớp 100%. *(STG hiện cấu hình tỷ giá `GOLD→yên = 1.0`)* | **PASS** | [6330_rows_PASS](file:///home/nga/Documents/SurrealDoll/evidence/AS100/evidence_AS100_SURREALDOLLS-15781_STG_PASS_6330_rows_20261222.png) |
| **3** | **Phí Karaoke không cắt trung gian (doanh thu lẻ + thù lao lẻ + hoàn 宝箱)** | Giữ giá trị chính xác đến bước cuối, chỉ cắt 1 lần ở số cuối; hoàn 宝箱 tổng = `0` | • `15630` (`1,231 P`, `k_rev = 1,757`, thù lao chính xác `492.4`) & `15637` (`1,231 P`, `k_rev = 1,758`, thù lao chính xác `492.4`): `karaoke_fee = 326`.<br>• `15517:part:0` (21/12): `k_rev = 3,428` nhưng `karaoke_fee = 565` (tính từ `3,428.5714`).<br>• `15028` (16/12): `k_rev = 879` nhưng `karaoke_fee = 238` (tính từ doanh thu chưa cắt).<br>• Hoàn 宝箱 `15145`/`15146` (17/12): `k_fee = +38 / -38`, tổng = `0`. | **PASS** | [6330_summary_PASS](file:///home/nga/Documents/SurrealDoll/evidence/AS100/evidence_AS100_SURREALDOLLS-15781_STG_PASS_6330_summary_20261222.png) |
| **4** | **Tổng kỳ (13.x / 14.x) của AS100 (`2026/12/22` & `2026/12/01 〜 2026/12/18`)** | Tổng kỳ = cộng đúng các dòng giao dịch đã cắt | • Ngày `2026/12/22`: `karaoke_fee = 5×(-1) + 326 + 26 + 26 + 326 = 699 == period_summary (699)`.<br>• Kỳ `2026/12/01 〜 2026/12/18` (677 dòng): **12/12 chỉ số khớp 100%** (`売上合計 = 1,124,743`, `カラオケ手数料 = 3,342`, `粗利益 = 583,892`). | **PASS** | [6330_summary_PASS](file:///home/nga/Documents/SurrealDoll/evidence/AS100/evidence_AS100_SURREALDOLLS-15781_STG_PASS_6330_summary_20261222.png) · [summary_PASS](file:///home/nga/Documents/SurrealDoll/evidence/AS100/evidence_AS100_SURREALDOLLS-15781_STG_summary_PASS_20261222.png) |
| **5** | **Tải CSV AS100 (`2026/12/22` & `2026/12/01 〜 2026/12/18`)** | Số trong CSV giống 100% trên màn hình | • CSV ngày `2026/12/22` (35 dòng): **0 sai lệch**.<br>• CSV kỳ `2026/12/01 〜 2026/12/18` (677 dòng): **0 sai lệch**. | **PASS** | [CSV 22/12](file:///home/nga/Documents/SurrealDoll/evidence/AS100/evidence_AS100_SURREALDOLLS-15781_STG_PASS_20261222.csv) · [CSV 01-18/12](file:///home/nga/Documents/SurrealDoll/evidence/AS100/evidence_AS100_SURREALDOLLS-15781_STG_20261201-20261218.csv) |

---

## 3. DỮ LIỆU ĐỐI SOÁT KỸ THUẬT (STREAM `6330` — 22/12/2026)

| Transaction Key | GP / P | `karaoke_revenue` | Thù lao chính xác (`40%`) | `GOLD` / `streamer_reward` | Phí Karaoke chính xác | Code cũ (`floor`) | Code mới (`truncate_yen`) | Live STG Actual | Kết quả |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :-: |
| `transactions:15629` | `12 GP` | `0` | `4.8` | `4` | `-1.44` | `-2` | **`-1`** | **`-1`** | **PASS** |
| `transactions:15632` | `12 GP` | `0` | `4.8` | `4` | `-1.44` | `-2` | **`-1`** | **`-1`** | **PASS** |
| `transactions:15633` | `12 GP` | `0` | `4.8` | `4` | `-1.44` | `-2` | **`-1`** | **`-1`** | **PASS** |
| `transactions:15634` | `12 GP` | `0` | `4.8` | `4` | `-1.44` | `-2` | **`-1`** | **`-1`** | **PASS** |
| `transactions:15635` | `12 GP` | `0` | `4.8` | `4` | `-1.44` | `-2` | **`-1`** | **`-1`** | **PASS** |
| `transactions:15630` | `1,231 P` | `1,757` | `492.4` | `492` | `326.xx` | `326` | **`326`** | **`326`** | **PASS** |
| `transactions:15637` | `1,231 P` | `1,758` | `492.4` | `492` | `326.xx` | `327` | **`326`** | **`326`** | **PASS** |
| `transactions:15631` | `100 P` | `143` | `40.0` | `40` | `26.xx` | `26` | **`26`** | **`26`** | **PASS** |
| `transactions:15636` | `100 P` | `142` | `40.0` | `40` | `26.xx` | `26` | **`26`** | **`26`** | **PASS** |

- **Tổng `karaoke_fee` ngày `22/12/2026`:** `(-1)×5 + 326 + 326 + 26 + 26 = 699` == `period_summary.karaoke_fee` (`699`).

### Ảnh bằng chứng trực quan (viền Highlight xanh 3px)
- ![AS100 Dec 22 Summary PASS](file:///home/nga/Documents/SurrealDoll/evidence/AS100/evidence_AS100_SURREALDOLLS-15781_STG_PASS_6330_summary_20261222.png)
- ![AS100 Stream 6330 Rows PASS](file:///home/nga/Documents/SurrealDoll/evidence/AS100/evidence_AS100_SURREALDOLLS-15781_STG_PASS_6330_rows_20261222.png)

---

## 4. MẪU COMMENT CHUẨN SẴN SÀNG COPY LÊN BACKLOG

```markdown
【Retest Result】: PASS (STG)
• Môi trường / Build: admin-stg / api-admin-stg commit `325d017` (deploy 2026-12-21T08:27:32Z)
• Trạng thái đề xuất: 処理済み (Resolved) — giao chị Uyên
• Kết quả verify 5 hạng mục trên AS100 STG:
  1. Cắt số âm về phía 0 (`truncate_yen`, PR #2813): **PASS** — Đã tạo live Karaoke mới (stream `6330`, ngày 22/12/2026, Liver `vu vu` 40%) với 5 giao dịch `12 GP` (`transactions:15629, 15632–15635`): thù lao chính xác `4.8`, phí karaoke `-4.8 × 30% = -1.44` → live STG trả **`-1`** (đúng cắt về phía 0, không còn `-2` như `floor` cũ). *(Lưu ý: dòng cũ `transactions:14209` ngày 03/12 vẫn là `-797` do chưa chạy lại ledger projection cho dữ liệu cũ.)*
  2. Giao dịch quà / GOLD lẻ: **PASS** — `1,231 P × 40% = 492.4 → 492` (`15630`, `15637`), `12 GP × 40% = 4.8 → 4` (`15629`).
  3. Phí Karaoke không cắt trung gian & hoàn 宝箱 (PR #2767): **PASS** — Stream `6330` (`15630`, `15637`: `k_fee = 326`), `15517` (21/12: `rev = 3,428`, `k_fee = 565`), `15028` (16/12: `rev = 879`, `k_fee = 238`), cặp hoàn 宝箱 `15145`/`15146` (17/12: `+38 / -38`, tổng `0`).
  4. Tổng kỳ (13.x / 14.x): **PASS** — Ngày 22/12 `karaoke_fee = 5×(-1) + 326 + 326 + 26 + 26 = 699` khớp 100%; kỳ 01–18/12 (677 dòng) khớp 12/12 chỉ số.
  5. Xuất CSV AS100: **PASS** — Đối soát CSV ngày 22/12 (35/35 dòng) và kỳ 01–18/12 (677/677 dòng) đều khớp 100% với màn hình/API (0 sai lệch).
• Bằng chứng xác thực: Đã đính kèm ảnh chụp live AS100 STG có khung viền highlight xanh 3px và file CSV.
```

> ⚠️ **LƯU Ý BẢO MẬT:** Agent TUYỆT ĐỐI không tự ý đổi trạng thái trên Backlog. Người dùng vui lòng copy mẫu comment trên lên Backlog và chuyển sang `処理済み`.
