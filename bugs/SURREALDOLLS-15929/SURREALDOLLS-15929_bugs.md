# BÁO CÁO VERIFY BUG — SURREALDOLLS-15929 (`[ClientFB][ADMIN][アバター管理 - モデル詳細 - 頭詳細]`)

- **Ticket Backlog:** [SURREALDOLLS-15929](https://issoh.backlog.com/view/SURREALDOLLS-15929) — `[ClientFB][ADMIN][アバター管理 - モデル詳細 - 頭詳細] - Bỏ chọn 差分変更 nhưng tóc không trở về 後ろ髪D ban đầu (vẫn còn 三つ編み) (バグチェック #44)`
- **Trạng thái trên Backlog:** `Need Verify (STG)` *(không tự động thay đổi trạng thái trên Backlog)*
- **Môi trường xác thực:** **STG** (`https://admin-stg.surrealdolls.com/models/detail/3/79/head` — `少女モデル` / `001-005-head-2048` / `後ろ髪` → `後ろ髪D` → `差分変更` → `三つ編み`)
- **Tài khoản:** `admin@admin.com` (Role: マスター)
- **Ngày verify:** `17/12/2026`
- **Lưu ý an toàn:** Không bấm `保存` (Save).

---

## 1. Kết quả kiểm thử các thứ tự bật/tắt `差分変更` (Live STG)

| # | Thứ tự thao tác (① `三つ編みあり`, ② `三つ編みのみ`) | Trạng thái cuối (Switch & Live2D Preview) | Kết quả |
| :-: | :--- | :--- | :---: |
| 0 | Ban đầu (`後ろ髪D`, cả ① & ② OFF) | Tóc dài không bím (`後ろ髪D` gốc) | Baseline |
| 1 | Bật ① → Bật ② → Tắt ① → Tắt ② | ① OFF, ② OFF → Tóc trở về đúng `後ろ髪D` ban đầu (không còn bím `三つ編み`) | **PASS** |
| 2 | Bật ② → Bật ① → Tắt ① → Tắt ② | ① OFF, ② OFF → Tóc trở về đúng `後ろ髪D` ban đầu (không còn bím `三つ編み`) | **PASS** |
| 3 | Bật ② → Bật ① → Tắt ② → Tắt ① | ① OFF, ② OFF → Tóc trở về đúng `後ろ髪D` ban đầu (không còn bím `三つ編み`) | **PASS** |

---

## 2. Bằng chứng trực quan (Video MP4 & Ảnh Trước / Đang bật / Sau khi tắt)

- **Video quay màn hình đầy đủ 3 thứ tự bật/tắt (MP4):** `evidence/SURREALDOLLS-15929/evidence_SURREALDOLLS-15929_verify_STG_PASS_20261217.mp4`
- **Trước (Trạng thái ban đầu `後ろ髪D`):** `evidence/SURREALDOLLS-15929/evidence_SURREALDOLLS-15929_initial_STG_20261217.png`
- **Đang bật ① `三つ編みあり` (có 2 bím tóc nơ đỏ):** `evidence/SURREALDOLLS-15929/evidence_SURREALDOLLS-15929_checked_STG_20261217.png`
- **Sau khi tắt cả ① & ② qua đủ 3 thứ tự (Highlight 3px `#16a34a`, trở về đúng `後ろ髪D`):** `evidence/SURREALDOLLS-15929/evidence_SURREALDOLLS-15929_unchecked_STG_PASS_20261217.png`
