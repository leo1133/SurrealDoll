# BÁO CÁO XÁC THỰC LỖI — [SURREALDOLLS-15462](https://issoh.backlog.com/view/SURREALDOLLS-15462) (`[BE][Familia/Chat]`)
### Môi trường: `STG` (`api-stg.surrealdolls.com` + `surreal-db-stg`) | Tài khoản: `ID=88` (`ngadtp@mumesoft.vn`) | Ngày: 14/12/2026

- **Kết luận:** **PASS (Sub-cases 1, 2 via Live STG API + DB)** *(Sub-case 3 huỷ class rồi tham gia lại cần giao dịch mua class thật trên App STG).*
- **(2) Số member Familia loại member hết hạn:**
  - Familia `id=11` (DB `familia_user` có 17 dòng đã hết hạn) → `GET /familia/other/11/detail/` trả `user_info.familia_member_count = 0` → **PASS**.
  - Familia `id=97` (DB `familia_user` có 12 dòng đã hết hạn) → `GET /familia/other/97/detail/` trả `user_info.familia_member_count = 0` → **PASS**.
- **(1) Familia đã giải tán (`id=8`, `is_deleted=true`):** `GET /familia/other/8/detail/` và `GET /chat/conversations/familia_8/permissions` đều trả `404` (không trả `"được gửi"`) → **PASS**.
- **Bằng chứng API & DB:** ![evidence_BE_STG_ConsumerBE_Batch_20261214.png](../../evidence/BE_STG/evidence_BE_STG_ConsumerBE_Batch_20261214.png)
