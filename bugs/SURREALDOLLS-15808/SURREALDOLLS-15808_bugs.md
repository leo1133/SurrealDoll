# BÁO CÁO VERIFY BUG — SURREALDOLLS-15808 (`[AE800][BE]`)

- **Ticket Backlog:** [SURREALDOLLS-15808](https://issoh.backlog.com/view/SURREALDOLLS-15808) — `[AE800][BE] - API GET /users/{user_id}/revenue: mở lại cho 監視員 (chốt lại 17/12: cả 3 role xem được tab 売上)`
- **Trạng thái trên Backlog:** `Need Verify (STG)` *(không tự động thay đổi trạng thái trên Backlog)*
- **Môi trường xác thực:** **STG** (`https://admin-stg.surrealdolls.com` | API: `https://api-admin-stg.surrealdolls.com`)
- **User mẫu kiểm tra:** `user_id = 152` (`/users/152?tab=revenue-analysis`, khoảng thời gian `今月` `2026/12/01〜2026/12/31`)
- **Ngày verify gần nhất:** `21/12/2026`
- **Kết luận thẩm định (BE):** **VERIFIED PASS (3/3 role)** — Đề xuất chuyển **`Resolved (処理済み)`** giao chị Uyên *(Lưu ý: phần UI tab `売上` cho `監視員` trên STG FE chưa hiển thị, thuộc ticket FE riêng `SURREALDOLLS-15807`)*.
- **Actual Time:** `0.25h`

---

## 1. Kết quả kiểm thử trên STG — Đợt 2 (`21/12/2026`, theo chốt mới 17/12: mở lại cho cả 3 role)

| Role | Tài khoản STG | `GET /api/v1/auth/me/` (AE800 + `revenues.streamer`) | `GET /api/v1/user/152/revenue` (`2026-12-01` ~ `2026-12-31`) | `GET /api/v1/user/152/revenue/export.csv` | UI AE800 (`/users/152?tab=revenue-analysis`) | Kết quả BE |
| :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| **マスター** | `admin@admin.com` | HTTP **`200 OK`** — có `AE800` (`["revenues.streamer"]`) | HTTP **`200 OK`** — `total_revenue=541` (`398`/`143`/`0`), `pt=602`, `gold=240`, `8` giao dịch | HTTP **`200 OK`** (`text/csv; charset=utf-8`, 9 dòng, SHA256 `f6a9002ff60fe32a`) | Hiển thị tab `売上`, số khớp 100% API, bấm `CSV出力` trả `200 OK` | **PASS** |
| **管理者** | `adm1133` | HTTP **`200 OK`** — có `AE800` (`["revenues.streamer"]`) | HTTP **`200 OK`** — số liệu khớp 100% マスター (`541`, `602`, `240`, `8` giao dịch) | HTTP **`200 OK`** (`text/csv; charset=utf-8`, 9 dòng, SHA256 `f6a9002ff60fe32a`) | Hiển thị tab `売上`, số khớp 100% マスター, bấm `CSV出力` trả `200 OK` | **PASS** |
| **監視員** | `staff1133` | HTTP **`200 OK`** — có `AE800` (`["revenues.streamer"]`) *(không cần cấp lại quyền tay)* | HTTP **`200 OK`** — số liệu khớp 100% マスター (`541`, `602`, `240`, `8` giao dịch) | HTTP **`200 OK`** (`text/csv; charset=utf-8`, 9 dòng, SHA256 `f6a9002ff60fe32a`) | Tab `売上` chưa hiển thị trên FE STG *(chỉ hiện 4 tab `詳細`, `所持アイテム`, `利用履歴`, `課金情報` — thuộc phạm vi FE `SURREALDOLLS-15807`)* | **PASS (BE)** |

### Ảnh bằng chứng đợt `21/12/2026` (Highlight 3px `#16a34a`)

- **マスター (`admin@admin.com`):** `evidence/SURREALDOLLS-15808/evidence_SURREALDOLLS-15808_master_STG_PASS_20261221.png`
- **管理者 (`adm1133`):** `evidence/SURREALDOLLS-15808/evidence_SURREALDOLLS-15808_adm1133_STG_PASS_20261221.png`
- **監視員 (`staff1133`):** `evidence/SURREALDOLLS-15808/evidence_SURREALDOLLS-15808_staff1133_STG_PASS_20261221.png`

---

## 2. Lịch sử kiểm thử đợt 1 (`17/12/2026` — theo chốt cũ 10/12, đã hết hiệu lực)

| Role | Tài khoản STG | Mở thẳng `/users/152?tab=revenue-analysis` | `GET /api/v1/user/152/revenue` | `GET /api/v1/user/152/revenue/export.csv` | Kết quả |
| :--- | :--- | :--- | :--- | :--- | :---: |
| **監視員** | `staff1133` | Ẩn tab `売上` (`詳細`, `所持アイテム`, `利用履歴`, `課金情報`), không xem được bảng doanh thu | HTTP **`403 Forbidden`** `{"detail":"この操作を行う権限がありません。"}` | HTTP **`403 Forbidden`** `{"detail":"この操作を行う権限がありません。"}` *(không có file CSV)* | **PASS (chốt cũ)** |
| **マスター** | `admin@admin.com` | Xem bình thường tab `売上` | HTTP **`200 OK`** (`application/json`) | HTTP **`200 OK`** (`text/csv; charset=utf-8`) | **PASS** |
| **管理者** | `adm1133` | Hiển thị đủ tab `売上` & nút `CSV出力` | HTTP **`200 OK`** (`application/json`) | HTTP **`200 OK`** (`text/csv; charset=utf-8`) | **PASS** |

- **Ảnh bằng chứng cũ (`17/12/2026`):**
  - `evidence/SURREALDOLLS-15808/evidence_SURREALDOLLS-15808_api_STG_PASS_20261217.png`
  - `evidence/SURREALDOLLS-15808/evidence_SURREALDOLLS-15808_adm1133_STG_PASS_20261217.png`
