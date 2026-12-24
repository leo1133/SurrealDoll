# BÁO CÁO VERIFY BUG — SURREALDOLLS-15941 (`[AE100][AE200][BE]`)

- **Ticket Backlog:** [SURREALDOLLS-15941](https://issoh.backlog.com/view/SURREALDOLLS-15941) — `[AE100][AE200][BE] - API danh sách / chi tiết user: trả lại doanh thu cho 監視員 (chốt lại 17/12: cả 3 role xem được)`
- **Trạng thái trên Backlog:** `Need Verify (STG)` *(không tự động thay đổi trạng thái trên Backlog)*
- **Môi trường xác thực:** **STG** (`https://admin-stg.surrealdolls.com` | API: `https://api-admin-stg.surrealdolls.com`, Admin BE PR `#2857` qua `#2876`)
- **Ngày verify (Round 2 — theo chốt 17/12):** `21/12/2026`
- **Kết luận thẩm định:** **PASS 100% (FIXED)**
- **Đề xuất hành động:** Chuyển trạng thái ticket sang **`処理済み` (Resolved / Closed)** và assign cho `Mume_ウエン` *(Tester cập nhật thủ công trên Backlog)*
- **Actual Time:** `0.25h`
- **User mẫu đối chiếu:**
  - `user_id = 102` (`Yến Nguyễn 🐸` — top 1 `total_sales`: `ポイント売上 = 11,868`, `ファミリア売上 = 263,500`, `合計売上 = 275,368`)
  - `user_id = 152` (`miao-line2`: `ポイント売上 = 600`, `ファミリア売上 = 0`, `合計売上 = 600`)

---

## 1. Ma trận kết quả xác thực theo Role (STG — 21/12/2026)

| Role | Tài khoản STG | AE100 List (`GET /api/v1/user/?page=1&items_per_page=10&keyword=`) | AE100 Sort (`sort_field=total_sales&sort_order=desc`) | AE100 Sort khác (`point_sales desc`, `total_sales asc`) | AE200 Detail (`GET /api/v1/user/102` & `/152`) | Kết quả |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| **マスター** | `admin@admin.com` | HTTP `200 OK` — Trả đủ 7 cột doanh thu (#17–#23) | HTTP `200 OK` — Top 5 ID: `[102, 11, 134, 137, 88]` (`275,368` → `46,500`) | HTTP `200 OK` — `point_sales desc`: `[151, 137, 88, 134, 149]`; `total_sales asc`: `[15, 5, 8, 6, 10]` | HTTP `200 OK` — ID `102`: `11,868 / 263,500 / 275,368`; ID `152`: `600 / 0 / 600` | **PASS** |
| **管理者** | `adm1133` | HTTP `200 OK` — Trả đủ 7 cột doanh thu (#17–#23), giá trị khớp 100% マスター | HTTP `200 OK` — Top 5 ID: `[102, 11, 134, 137, 88]`, khớp 100% マスター | HTTP `200 OK` | HTTP `200 OK` — ID `102`: `11,868 / 263,500 / 275,368`; ID `152`: `600 / 0 / 600` | **PASS** |
| **監視員** | `staff1133` | HTTP `200 OK` — Trả đủ 7 cột doanh thu (#17–#23: `ポイント売上`, `2ショット`, `ギフト`, `ウィスパー`, `エール`, `ファミリア売上`, `合計売上`), khớp 100% マスター | HTTP `200 OK` — Top 5 ID: `[102, 11, 134, 137, 88]` (`275,368` → `46,500`), thứ tự & giá trị khớp 100% マスター | HTTP `200 OK` — `point_sales desc`: `[151, 137, 88, 134, 149]` (`43,230` → `13,072`); `total_sales asc`: `[15, 5, 8, 6, 10]` (`0`), khớp 100% マスター | HTTP `200 OK` — ID `102`: `11,868 / 263,500 / 275,368`; ID `152`: `600 / 0 / 600`, khớp 100% マスター | **PASS** |

---

## 2. Chi tiết đối soát Top 5 AE100 (`sort_field=total_sales&sort_order=desc`)

Cả 3 role **マスター / 管理者 / 監視員** đều trả về cùng kết quả 100%:

| Hạng | User ID | ユーザー名 | ポイント売上 | 2ショット | ギフト | ウィスパー | エール | ファミリア売上 | 合計売上 |
| :-: | :-: | :--- | --: | --: | --: | --: | --: | --: | --: |
| 1 | `102` | Yến Nguyễn 🐸 | `11,868` | `3,000` | `7,868` | `700` | `300` | `263,500` | `275,368` |
| 2 | `11` | STG ID 11 | `0` | `0` | `0` | `0` | `0` | `113,000` | `113,000` |
| 3 | `134` | Nga Nga | `18,351` | `0` | `18,351` | `0` | `0` | `33,500` | `51,851` |
| 4 | `137` | Leo Leo | `25,687` | `18,000` | `7,487` | `200` | `0` | `26,000` | `51,687` |
| 5 | `88` | Phg | `20,000` | `0` | `20,000` | `0` | `0` | `26,500` | `46,500` |

---

## 3. Ảnh bằng chứng (Highlight 3px `#16a34a`)

- **AE100 (`staff1133` — 監視員, STG):** [evidence_AE100_SURREALDOLLS-15941_staff1133_STG_PASS_20261221.png](../../evidence/AE100/evidence_AE100_SURREALDOLLS-15941_staff1133_STG_PASS_20261221.png)
- **AE100 (`admin@admin.com` — マスター, STG Regression):** [evidence_AE100_SURREALDOLLS-15941_admin_STG_PASS_20261221.png](../../evidence/AE100/evidence_AE100_SURREALDOLLS-15941_admin_STG_PASS_20261221.png)
- **AE100 (`adm1133` — 管理者, STG Regression):** [evidence_AE100_SURREALDOLLS-15941_adm1133_STG_PASS_20261221.png](../../evidence/AE100/evidence_AE100_SURREALDOLLS-15941_adm1133_STG_PASS_20261221.png)
- **AE200 (`staff1133` — 監視員, ID `102`, STG):** [evidence_AE200_SURREALDOLLS-15941_staff1133_STG_PASS_20261221.png](../../evidence/AE200/evidence_AE200_SURREALDOLLS-15941_staff1133_STG_PASS_20261221.png)
- **AE200 (`admin@admin.com` — マスター, ID `102`, STG Regression):** [evidence_AE200_SURREALDOLLS-15941_admin_STG_PASS_20261221.png](../../evidence/AE200/evidence_AE200_SURREALDOLLS-15941_admin_STG_PASS_20261221.png)
- **AE200 (`adm1133` — 管理者, ID `102`, STG Regression):** [evidence_AE200_SURREALDOLLS-15941_adm1133_STG_PASS_20261221.png](../../evidence/AE200/evidence_AE200_SURREALDOLLS-15941_adm1133_STG_PASS_20261221.png)

---

## 4. Mẫu Comment chuẩn sẵn sàng cho Backlog

```markdown
【Retest Result】: PASS (STG — 21/12/2026)
• Môi trường: STG (https://admin-stg.surrealdolls.com | Admin BE PR #2857 / #2876)
• Tài khoản kiểm thử: マスター (admin@admin.com), 管理者 (adm1133), 監視員 (staff1133)
• Nội dung xác thực (đủ 5 case):
  1. AE100 (`GET /api/v1/user/?sort_field=total_sales&sort_order=desc`): Cả 3 role đều trả HTTP 200, hiển thị đủ 7 cột doanh thu (#17–#23), Top 5 ID `[102, 11, 134, 137, 88]` và giá trị doanh thu khớp 100% nhau.
  2. AE100 sort các cột doanh thu khác với 監視員 (`point_sales desc` -> `[151, 137, 88, 134, 149]`; `total_sales asc` -> `[15, 5, 8, 6, 10]`): HTTP 200 OK, sort chính xác, không phát sinh lỗi.
  3. AE200 (`GET /api/v1/user/102` & `GET /api/v1/user/152`): 監視員 xem đầy đủ 3 mục doanh thu (#16–#18: ポイント売上 / ファミリア売上 / 合計売上), giá trị khớp 100% マスター & 管理者 (`ID 102`: `11,868 / 263,500 / 275,368`; `ID 152`: `600 / 0 / 600`).
• Trạng thái đề xuất: 処理済み (Resolved) — Assign: Mume_ウエン
```

---

## 5. Lịch sử xác thực trước đó (17/12/2026 — Chốt cũ 14/12, đã hết hiệu lực)
- Verify ngày `17/12/2026` theo chốt cũ 14/12 (ẩn doanh thu với `監視員`, PR `#2771`): đã PASS ở thời điểm đó, sau đó ticket được REOPEN ngày 17/12 do đổi yêu cầu sang cho cả 3 role cùng xem được doanh thu.
