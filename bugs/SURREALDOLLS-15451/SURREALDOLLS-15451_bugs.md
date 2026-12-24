# BÁO CÁO XÁC THỰC LỖI — [SURREALDOLLS-15451](https://issoh.backlog.com/view/SURREALDOLLS-15451) (`[BE][Model 3D]`)
### Môi trường: `STG` (`api-stg.surrealdolls.com` + `surreal-db-stg`) | Tài khoản: `ID=88` (`ngadtp@mumesoft.vn`) | Ngày: 14/12/2026

- **Kết luận:** **PASS (Sub-case 2 API `sub-customizes is_enable_only=false`)** *(Sub-case 1 kiểm màu/variant con bị khoá khi lưu model cần thao tác kết hợp App STG build 201).*
- **(2) `GET /3d-models/3/types/1/sub-models/84/sub-customizes`:**
  - `is_enable_only=true` → `HTTP 200` (`count = 3`).
  - `is_enable_only=false` → `HTTP 200` (`count = 3`, không còn lọc ngược trả `0` khi cả 3 item đang bật) → **PASS**.
- **Bằng chứng API & DB:** ![evidence_BE_STG_ConsumerBE_Batch_20261214.png](../../evidence/BE_STG/evidence_BE_STG_ConsumerBE_Batch_20261214.png)
