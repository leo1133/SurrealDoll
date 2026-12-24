# BÁO CÁO XÁC THỰC LỖI — [SURREALDOLLS-15449](https://issoh.backlog.com/view/SURREALDOLLS-15449) (`[BE][Livestream/Archive]`)
### Môi trường: `STG` (`api-stg.surrealdolls.com` + `surreal-db-stg`) | Tài khoản: `ID=88` (`ngadtp@mumesoft.vn`) | Ngày: 14/12/2026

- **Kết luận:** **PASS (Sub-case 3 Archive không cover)** *(Sub-cases 1 & 2 `viewer_join` / `Familia-only token` cần phiên livestream đang phát thật trên App STG).*
- **(3) Archive của streamer không có `cover_image_url` (`id=11`):** `GET /stream/archive/11` trả `HTTP 200` (`3` archive, không bị lỗi 500 hay list rỗng) → **PASS**.
- **Bằng chứng API & DB:** ![evidence_BE_STG_ConsumerBE_Batch_20261214.png](../../evidence/BE_STG/evidence_BE_STG_ConsumerBE_Batch_20261214.png)
