# BÁO CÁO XÁC THỰC LỖI & RETEST (BUG VERIFICATION REPORT)
## Ticket: [SURREALDOLLS-15525](https://issoh.backlog.com/view/SURREALDOLLS-15525) — `[BUG] - [BE Familia/Gift gacha]`
### Môi trường xác thực: `DEV` (`https://api-dev.surrealdolls.com/api/v1` & `surreal-db-dev`) | Ngày kiểm tra: 08/12/2026
### Tài khoản thực thi:
- **Liver:** User ID `483` (`ngaphg.leo@gmail.com`, `familia_id = 451`)
- **Viewer:** User ID `406` (`bapbap463@gmail.com`)

---

## 1. TỔNG QUAN KẾT QUẢ VERIFY

| Case | Mô tả lỗi | Endpoint đã kiểm tra | Kết quả | Tóm tắt thực tế |
| :---: | :--- | :--- | :---: | :--- |
| **(1)** | Gift gacha không chặn viewer bị streamer BAN | `POST /api/v1/gacha/gift-gacha-roll/` | **PASS** | Liver `483` mở live `stream_id=33778` (`status=1`, `completed_at=null`) và BAN viewer `406` (`stream_ban_history.id=292`, `action=1`). Viewer `406` gọi `POST /gacha/gift-gacha-roll/` (cả `gacha_type=4` và `gacha_type=1`, `unit_type=2`) đều bị chặn với **`HTTP 403`** (`現在、この配信を視聴することはできません。`), ví `point=13850` không bị trừ. |
| **(2)** | Chi tiết class backnumber đếm cả member hết hạn | `GET /api/v1/familia/class-backnumber/{class_id}/` | **PASS** | Đối soát 2 class có nhiều member hết hạn trên DB DEV (`class_id=430` có 21 dòng `familia_user` / 22 `user_subscriptions` đều hết hạn `2026-07-24`; `class_id=335` có 12 dòng `familia_user` / 7 `user_subscriptions` hết hạn). API đều trả đúng `current_number_of_user: 0`. |
| **(3)** | Update class cho đổi giá backnumber đã chọn | `PUT /api/v1/familia/familia-class/{class_id}` | **PASS** | Tạo class test tạm `id=593` (`backnumber_price_id=3`, giá `100`), gửi `PUT` đổi sang `backnumber_price_id=5` (giá `300`) $\rightarrow$ BE chặn bằng **`HTTP 400`** (`無効なリクエストです。入力内容を確認してください。`), dữ liệu giữ nguyên `3`/`100`. Đối chứng giữ nguyên giá và đổi tên $\rightarrow$ **`HTTP 200`**. Đã xóa class test `593` sau kiểm tra. |

- **Kết luận tổng thể:** **VERIFIED PASS 3/3 (FIXED)**
- **Trạng thái Backlog đề xuất:** Chuyển sang **`Resolved / Closed`** *(Tester chủ động cập nhật trên Backlog — Agent không tự ý đổi status).*

---

## 2. CHI TIẾT BẰNG CHỨNG API & ĐỐI SOÁT DB DEV (READ-ONLY)

### 2.1. Case (1) — Gift gacha không chặn viewer bị streamer BAN (`PASS`)
- **Điều kiện thực tế trên DB DEV (`surreal-db-dev`):**
  - `streams`: `id = 33778`, `name = "5555"`, `status = 1`, `started_at = 2026-12-08T05:02:53.000Z`, `completed_at = null` (đang live).
  - `stream_ban_history`: `id = 292`, `source_id = 483` (Liver), `target_id = 406` (Viewer), `stream_id = 33778`, `action = 1`, `created_at = 2026-12-08T05:06:49.783Z`.
  - `wallets` (Viewer `406` trước khi gọi API): `point = 13850`, `gift_point = 0`, `coin = 0`.
- **Kết quả gọi API thực tế bằng token Viewer `406`:**
  1. `POST https://api-dev.surrealdolls.com/api/v1/gacha/gift-gacha-roll/` với body `{"stream_id": 33778, "gacha_type": 4, "unit_type": 2}`:
     - **Response:** **`HTTP 403`**
       ```json
       {"detail":"現在、この配信を視聴することはできません。"}
       ```
  2. `POST https://api-dev.surrealdolls.com/api/v1/gacha/gift-gacha-roll/` với body `{"stream_id": 33778, "gacha_type": 1, "unit_type": 2}`:
     - **Response:** **`HTTP 403`**
       ```json
       {"detail":"現在、この配信を視聴することはできません。"}
       ```
- **Đối soát ví sau khi gọi API:** `wallets` của user `406` vẫn giữ nguyên `point = 13850` (không bị trừ điểm, không phát sinh lượt quay).
- **Đánh giá:** **PASS** — BE đã chặn thành công Viewer bị Streamer BAN khi gọi API quay Gift Gacha.
- **Evidence:** ![evidence_SURREALDOLLS-15525_Case1_DEV_PASS_20261208.png](../../evidence/SURREALDOLLS-15525/evidence_SURREALDOLLS-15525_Case1_DEV_PASS_20261208.png)

---

### 2.2. Case (2) — Chi tiết class backnumber đếm cả member hết hạn (`PASS`)
- **Đối soát DB DEV (`surreal-db-dev`):**
  - **Mẫu 1 — `class_id = 430` (`Nờ bê fam 1`, `familia_id = 398`, `backnumber_id = 12111`):**
    - `familia_user` (`is_deleted = false`): **21** bản ghi.
    - `user_subscriptions` (`is_deleted = false`): **22** bản ghi (`is_active = true`: 20, nhưng tất cả 22 bản ghi có `end_date = 2026-07-24 <= NOW()`).
  - **Mẫu 2 — `class_id = 335` (`Team XL`, `familia_id = 259`, `backnumber_id = 12130`):**
    - `familia_user` (`is_deleted = false`): **12** bản ghi.
    - `user_subscriptions` (`is_deleted = false`): **7** bản ghi (tất cả đều hết hạn `end_date <= NOW()`).
- **Kết quả gọi API thực tế trên DEV:**
  - `GET /api/v1/familia/class-backnumber/430/?backnumber_id=12111` $\rightarrow$ **`HTTP 200`**, `"current_number_of_user": 0`.
  - `GET /api/v1/familia/class-backnumber/335/?backnumber_id=12130` $\rightarrow$ **`HTTP 200`**, `"current_number_of_user": 0`.
- **Đánh giá:** **PASS**.
- **Evidence:** ![evidence_SURREALDOLLS-15525_Case2_DEV_PASS_20261208.png](../../evidence/SURREALDOLLS-15525/evidence_SURREALDOLLS-15525_Case2_DEV_PASS_20261208.png)

---

### 2.3. Case (3) — Update class cho đổi giá backnumber đã chọn (`PASS`)
- **Tạo class test tạm:** `POST /api/v1/familia/familia-class/` (`id = 593`, `is_backnumber = true`, `backnumber_price_id = 3`, `backnumber_price = 100`) $\rightarrow$ **`HTTP 200`**.
- **Negative (đổi giá backnumber `3/100` $\rightarrow$ `5/300`):** `PUT /api/v1/familia/familia-class/593` $\rightarrow$ **`HTTP 400`** (`{"detail":"無効なリクエストです。入力内容を確認してください。"}`). `GET` lại xác nhận giá giữ nguyên `3`/`100`.
- **Positive đối chứng (giữ nguyên `3/100`, đổi `name`):** `PUT /api/v1/familia/familia-class/593` $\rightarrow$ **`HTTP 200`** (`{"detail":"正常に保存されました。"}`).
- **Dọn dẹp:** `DELETE /api/v1/familia/familia-class/593` $\rightarrow$ **`HTTP 200`**.
- **Đánh giá:** **PASS**.
- **Evidence:** ![evidence_SURREALDOLLS-15525_Case3_DEV_PASS_20261208.png](../../evidence/SURREALDOLLS-15525/evidence_SURREALDOLLS-15525_Case3_DEV_PASS_20261208.png)

---

## 3. MẪU COMMENT CHUẨN SẴN SÀNG COPY LÊN BACKLOG

```markdown
【Retest Result】: PASS (DEV)
• Trạng thái đề xuất: Resolved / Closed
• Nội dung kiểm tra trên môi trường DEV (`https://api-dev.surrealdolls.com/api/v1` + đối soát DB DEV):
  (1) Gift gacha chặn viewer bị streamer BAN — PASS:
      - Liver 483 mở live `stream_id=33778`, BAN viewer 406 (`stream_ban_history.id=292`).
      - Viewer 406 gọi `POST /api/v1/gacha/gift-gacha-roll/` (cả `gacha_type=4` và `gacha_type=1`) đều bị chặn với `HTTP 403` (`現在、この配信を視聴することはできません。`), ví point (13,850P) không bị trừ.
  (2) Chi tiết class backnumber không đếm member hết hạn — PASS:
      - `GET /api/v1/familia/class-backnumber/430/?backnumber_id=12111` (21 dòng `familia_user` / 22 `user_subscriptions` đều hết hạn) & `class_id=335, backnumber_id=12130` (12 dòng `familia_user` / 7 `user_subscriptions` hết hạn) đều trả về `HTTP 200` với `current_number_of_user: 0`.
  (3) Update class không cho đổi giá backnumber đã chọn — PASS:
      - `PUT /api/v1/familia/familia-class/{class_id}` cố đổi `backnumber_price_id` từ `3` (100円) sang `5` (300円) bị chặn `HTTP 400` (`無効なリクエストです。入力内容を確認してください。`), dữ liệu giữ nguyên.
      - Đối chứng giữ nguyên giá backnumber và đổi tên class trả về `HTTP 200` thành công.
```
