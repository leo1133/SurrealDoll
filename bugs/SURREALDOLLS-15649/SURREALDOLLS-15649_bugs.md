# BÁO CÁO VERIFY BUG — SURREALDOLLS-15649 (`[AdminBE][AS100]`)

- **Ticket Backlog:** [SURREALDOLLS-15649](https://issoh.backlog.com/view/SURREALDOLLS-15649) — `[BUG] - [AdminBE][AS100] - Dòng hoàn điểm 宝箱 trong live karaoke luôn gán karaoke_fee = None (MISSING_REFUND_KARAOKE_ALLOCATION), chưa tính phí karaoke âm theo công thức 2.14`
- **Trạng thái trên Backlog:** `Need Verify (STG)` *(không tự động thay đổi trạng thái trên Backlog)*
- **Môi trường xác thực:** **STG** (`https://admin-stg.surrealdolls.com/sales/analysis-dashboard` | API: `GET /api/v1/sales-dashboard?start_date=2026-12-17&end_date=2026-12-17`)
- **Snapshot:** `version = 2113`, `generated_at = 2026-12-17T08:10:38.820707Z`, `missing_sources = []`
- **Dữ liệu live thực tế:** Stream `id = 6104` (`name = "15649"`, `has_karaoke = true`), Liver `149` (`Na Pg`, không thuộc 事務所), Viewer `137` (`Leo Leo`), gửi 宝箱 `100P` rồi kết thúc live không mở rương.
- **Ngày verify:** `17/12/2026`
- **Kết luận:** **PASS 100%**

---

## 1. Bảng đối soát số liệu thực tế trên AS100 STG (Công thức 2.14)

| Giao dịch | `source_id` | `action_type` | `consumed_point` | `karaoke_revenue` | `non_karaoke_revenue` | `karaoke_fee` | `gross_profit` | `missing_data` | Kết luận |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Gửi 宝箱 (gốc)** | `15145` | `27` | `100` | `142` | `0` | **`38`** | `104` | `[]` | Baseline |
| **Hoàn 宝箱 (refund)** | `15146` | `17` | `-100` | **`-142`** | `0` | **`-38`** | **`-104`** | **`[]`** | **PASS** |

### Đối soát các tiêu chí AC:
1. **Lấy loại karaoke theo giao dịch gốc:** `15146` có `karaoke_revenue = -142`, `non_karaoke_revenue = 0` — **PASS**.
2. **Tính `karaoke_fee` âm theo công thức 2.14 & bỏ phần lẻ (SURREALDOLLS-15781):**
   - `funding_yen = 12710846000/89160127 ≈ 142.56` (làm tròn `142`), `funding_store_fee = 1271084600/89160127 ≈ 14.256` (`10%`).
   - Dòng gốc: `(142 - 14.256) × 30% = 38.32` → `karaoke_fee = 38`.
   - Dòng hoàn: `(-142 - (-14.256)) × 30% = -38.32` → bỏ phần lẻ = **`-38`** (KHÔNG còn `null`/`None`) — **PASS**.
3. **Bỏ `MISSING_REFUND_KARAOKE_ALLOCATION`:** `missing_data = []`; `period_summary.karaoke_fee.missing_count = 0`; `period_summary.gross_profit.missing_count = 0` — **PASS**.
4. **Cộng số âm vào tổng kỳ (`period_summary` ngày `2026-12-17`):**
   - `karaoke_revenue`: `value = 0` (`+142 + (-142) = 0`), `missing_count = 0`.
   - `karaoke_fee`: `value = -12` (`+38 + (-38) + (-12 của tx 15117) = -12`), `missing_count = 0` — **PASS**.
   - `gross_profit`: `value = 5419`, `missing_count = 0` — **PASS**.

---

## 2. Ảnh bằng chứng (Highlight 3px `#16a34a`)

- **AS100 STG UI + Live API Network Evidence (`15145`, `15146`, `period_summary`):** `evidence/AS100/evidence_AS100_SURREALDOLLS-15649_STG_PASS_20261217.png`
