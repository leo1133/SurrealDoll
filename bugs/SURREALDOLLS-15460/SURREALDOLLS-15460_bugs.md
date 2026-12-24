# Báo cáo Verify Bug — SURREALDOLLS-15460

- **Ticket:** [SURREALDOLLS-15460](https://issoh.backlog.com/view/SURREALDOLLS-15460) — `[BE][Gacha]`
- **Môi trường verify:** STG (`https://api-stg.surrealdolls.com` + DB STG `surreal-db-stg`)
- **Tài khoản test:** User ID `88` (`Phg`, `ngadtp@mumesoft.vn`)
- **Ngày verify:** 14/12/2026

## Kết quả kiểm tra từng hạng mục

| # | Hạng mục | Kết quả | Chi tiết thực tế trên STG |
| :--- | :--- | :---: | :--- |
| 1 | **(3) Chặn quay Gift Gacha khi stream không live / không tồn tại** | **PASS** | `GET /gacha/gift-gacha/` → `200 OK`. Gọi `POST /gacha/gift-gacha-roll/` với `{"gacha_type": 1, "unit_type": 1, "stream_id": 999999}` → `HTTP 404` (chặn sạch, không trừ vé/tiền, không lỗi 500). |
| 2 | **(1) Hard pity & (2) Package rỗng** | **Chưa test thực tế** | Cần quay gacha thực tế (tiêu hao vé/tiền hoặc data package rỗng trên STG) trên App STG. |

## Bằng chứng (Evidence)
- Ảnh tổng hợp kết quả API + DB STG: [evidence_BE_STG_ConsumerBE_Batch_20261214.png](file:///home/nga/Documents/SurrealDoll/evidence/BE_STG/evidence_BE_STG_ConsumerBE_Batch_20261214.png)
