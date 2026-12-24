# BÁO CÁO XÁC THỰC LỖI — [SURREALDOLLS-15458](https://issoh.backlog.com/view/SURREALDOLLS-15458) (`[BE][User]`)
### Môi trường: `STG` (`api-stg.surrealdolls.com` + `surreal-db-stg`) | Tài khoản: `ID=88` (`ngadtp@mumesoft.vn`) | Ngày: 14/12/2026

- **Kết luận:** **PASS (Sub-cases 1, 2, 3 via Live STG API)** *(Sub-case 4 xoá TK không chạy trên TK thật `id=88` để bảo vệ dữ liệu).*
- **(1) `GET /follow/is_following`:** `followed_id=89` (DB: `88→89`) trả `200 {"is_following": true}`; `followed_id=23` (DB: `23→88`, ngược chiều) trả `200 {"is_following": false}` → **PASS**.
- **(2) `GET /users/recommendation/`:** trả `200` (10 gợi ý) → **PASS**.
- **(3) Đổi tên trùng (`MSG187`):** `PATCH /users/88` với `display_name: "chienA4K46 05"` (trùng user `156`) → trả `HTTP 422`: `その名前はすでに使用されています。別の名前を設定してください。` → **PASS**.
- **Bằng chứng API & DB:** ![evidence_BE_STG_ConsumerBE_Batch_20261214.png](../../evidence/BE_STG/evidence_BE_STG_ConsumerBE_Batch_20261214.png)
