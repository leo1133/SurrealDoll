# Báo Cáo Verify Bug — SURREALDOLLS-15456

- **Ticket:** [SURREALDOLLS-15456](https://issoh.backlog.com/view/SURREALDOLLS-15456)
- **Tiêu đề:** `[BUG] - [BE][Soldier level] - I104: (1) đếm comment theo dòng user_stats của stream, mất comment sau khi lên level trong cùng stream; (2) chi tiêu Point/GP thiếu Gift Gacha (SEND_GIFT_GACHA)`
- **Màn hình:** `I104` (Viewer LiveStream - Soldier Level)
- **Môi trường verify:** **STG** (`surreal-db-stg`, `localhost:15433`)
- **Ngày verify:** `2026-12-15`
- **Tài khoản test:**
  - **Streamer:** `user_id = 134` (`nga084691@gmail.com` / `Nga Nga`)
  - **Viewer:** `user_id = 149` (`ngaphg2233@gmail.com` / `Na Pg`, trạng thái ban đầu: Soldier Lv 0, ví `15,600` Point)
- **Stream test:** `streams.id = 6019` (`name = "15456"`, `started_at = 2026-12-15 16:35:52`, `completed_at = 2026-12-15 16:50:57` UTC+7)
- **Kết luận chung:** **FAIL — Đề xuất REOPEN** *(Ý 1 FAIL, Ý 2 PASS)*

---

## 1. Bảng Tổng Hợp Kết Quả

| Hạng mục | Kết quả | Tóm tắt thực tế |
| :--- | :---: | :--- |
| **(1) Đếm comment sau khi lên level trong cùng stream** | **FAIL (Reopen)** | Viewer `149` gửi 3 comment (`2 cmt`, `3 cmt`, `4 cmt`) sau khi lên Lv 1 trong cùng stream `6019`. Sau khi kết thúc stream (`16:50:57`), hệ thống đồng bộ `I104.giving_a_like_to_a_stream = 1` (`Remaining 1 like`), nhưng **mất hoàn toàn 3 comment** (`user_stats` trống, `I104.number_of_comments` không được tạo, UI `I104` vẫn hiển thị `Remaining 5 comments`). |
| **(2) Chi tiêu Point/GP tính cả Gift Gacha (`SEND_GIFT_GACHA`)** | **PASS** | Viewer `149` quay Gift Gacha `-1,200` Point (`transactions.id = 14874`, `action_type = 35` — `SEND_GIFT_GACHA`, lúc `16:44:41`) đã được tính vào điều kiện Point/GP và kích hoạt lên **Soldier Lv 1** (`user_soldier_level.id = 159`, lúc `16:44:42`). |

---

## 2. Chi Tiết Kiểm Tra & Đối Soát DB

### 2.1. Ý (1) — Đếm comment sau khi lên level trong cùng stream (`FAIL`)

- **Các bước thực hiện:**
  1. Streamer `134` mở stream `6019` (`15456`) lúc `16:35:52`. Viewer `149` (Lv 0) vào phòng, gửi `1` like + `1` comment (`1 cmt` lúc `16:37`).
  2. Viewer `149` join Familia `133` (`16:42:30`) + gửi Gift Gacha `-1,200` Point (`16:44:41`) $\rightarrow$ lên **Soldier Lv 1** ngay trong stream `6019` lúc `16:44:42`.
  3. Giữ nguyên trong cùng stream `6019`, Viewer `149` gửi thêm **3 comment** (`2 cmt`, `3 cmt`, `4 cmt` lúc `16:47`).
  4. Streamer `134` kết thúc stream `6019` lúc `16:50:57`.
  5. Streamer `134` mở stream mới (`17:05`), Viewer `149` vào phòng mở `I104` (`Req. 1`).
- **Actual Result:**
  - **UI `I104` (`Req. 1`):** `Giving a "Like" to a stream` giảm từ `2` xuống `Remaining 1 like`, nhưng `Number of comments` vẫn giữ nguyên **`Remaining 5 comments`** (bị mất 3 comment gửi sau khi lên Lv 1).
  - **DB STG:**
    - `streams` (`id = 6019`): `status = 3`, `completed_at = 2026-12-15T09:50:57.293Z`, `comment_count = 0`.
    - `user_soldier_level_value` (`user_id = 149`, `streamer_id = 134`):
      - `id = 1370` | `I104.giving_a_like_to_a_stream` | `current_value = 1` | `updated_at = 2026-12-15T09:50:58.047Z`
      - `id = 1369` | `I104.point_or_gift_point` | `current_value = 0` | `updated_at = 2026-12-15T09:44:42.220Z`
      - `id = 1368` | `I104.join_familia` | `current_value = 1` | `updated_at = 2026-12-15T09:44:58.909Z`
      - *(Không có dòng `I104.number_of_comments`)*
    - `user_stats` (`user_id = 149` / `meta_data->>'stream_id' = '6019'`): **Trống (`[]`)** *(trong khi các stream khác như `6001` ghi `user_stats` sau ~0.75s kể từ `completed_at`)*.
- **Expected Result:**
  - Sau khi kết thúc stream `6019`, hệ thống phải đếm đủ `3` comment gửi sau khi lên Lv 1 (`Number of comments` trên `I104` hiển thị **`Remaining 2 comments`**).

### 2.2. Ý (2) — Chi tiêu Point/GP tính cả Gift Gacha (`PASS`)

- **Bằng chứng DB STG:**
  - `transactions` (`id = 14874`): `wallet_id = 152` (`user_id = 149`), `target_user = 134`, `action_type = 35` (`SEND_GIFT_GACHA`), `currency_type = 2` (Point), `amount = -1200` (`15,600` $\rightarrow$ `14,400`), `stream_id = 6019`, `created_at = 2026-12-15T09:44:41.146Z`.
  - `user_soldier_level` (`id = 159`): `streamer_id = 134`, `user_id = 149`, `soldier_level_id = 1`, `created_at = 2026-12-15T09:44:42.317Z`.
  - `user_soldier_level_value` (`id = 1369`): `I104.point_or_gift_point` cập nhật lúc `2026-12-15T09:44:42.220Z`.

---

## 3. Danh Sách Bằng Chứng (Evidence Files)

- **Ý (1) — Đã gửi 3 comment (`2 cmt`, `3 cmt`, `4 cmt`) sau khi lên Lv 1 trong stream `6019`:**
  [evidence_I104_15456_part1_3comments_after_lv1_STG.jpg](file:///home/nga/Documents/SurrealDoll/evidence/I104/evidence_I104_15456_part1_3comments_after_lv1_STG.jpg)
- **Ý (1) — FAIL: Sau khi kết thúc stream `6019`, `I104` (`Req. 1`) đã trừ Like (`Remaining 1 like`) nhưng `Number of comments` vẫn `Remaining 5 comments`:**
  [evidence_I104_15456_part1_FAIL_remaining_5_comments_STG.jpg](file:///home/nga/Documents/SurrealDoll/evidence/I104/evidence_I104_15456_part1_FAIL_remaining_5_comments_STG.jpg)
- **Ý (2) — PASS: Lịch sử trừ `-1,200` Point từ Gift Gacha (`ギフトガチャを回しました。`):**
  [evidence_I104_15456_part2_PASS_gift_gacha_1200_history_STG.jpg](file:///home/nga/Documents/SurrealDoll/evidence/I104/evidence_I104_15456_part2_PASS_gift_gacha_1200_history_STG.jpg)
- **Ý (2) — PASS: Danh sách Soldier (`D600`) hiển thị `Na Pg — 1 Times • LV1`:**
  [evidence_I104_15456_part2_PASS_soldier_lv1_list_STG.jpg](file:///home/nga/Documents/SurrealDoll/evidence/I104/evidence_I104_15456_part2_PASS_soldier_lv1_list_STG.jpg)
- **Ý (2) — PASS: Màn hình `I104` (`Req. 2`) hiển thị đã lên `Lv1` (`Join Familia: Achieved`, `Point or Gift Point: Remaining 1000` cho mốc Lv2):**
  [evidence_I104_15456_part2_PASS_req2_lv1_STG.jpg](file:///home/nga/Documents/SurrealDoll/evidence/I104/evidence_I104_15456_part2_PASS_req2_lv1_STG.jpg)

---

## 4. Mẫu Comment Backlog (Đề xuất: Reopen)

```markdown
### Kết quả Verify trên STG (2026-12-15)
- **Môi trường:** STG
- **Tài khoản test:** Streamer `134` (`nga084691@gmail.com`) / Viewer `149` (`ngaphg2233@gmail.com`, ban đầu Soldier Lv 0)
- **Stream test:** `stream_id = 6019` (`15456`, `16:35:52` ~ `16:50:57`)

#### 1. Ý (1) — Đếm comment sau khi lên level trong cùng stream: **FAIL (Reopen)**
- **Steps:** Viewer `149` vào stream `6019`, gửi `1` like + `1` comment (`1 cmt`) -> join Familia + gửi Gift Gacha (`1,200` Point) lên Soldier Lv 1 lúc `16:44:42` -> giữ nguyên trong cùng stream `6019`, gửi thêm **3 comment** (`2 cmt`, `3 cmt`, `4 cmt` lúc `16:47`) -> Streamer `134` kết thúc stream lúc `16:50:57` -> mở stream mới check `I104` (`Req. 1`).
- **Actual:** `Giving a "Like" to a stream` đã giảm thành `Remaining 1 like` (`user_soldier_level_value` ghi `I104.giving_a_like_to_a_stream = 1` lúc `16:50:58`), nhưng `Number of comments` vẫn là **`Remaining 5 comments`** (mất toàn bộ 3 comment gửi sau khi lên Lv 1; bảng `user_stats` trống, không có `I104.number_of_comments`).
- **Expected:** Sau khi kết thúc stream `6019`, hệ thống phải đếm đủ `3` comment gửi sau khi lên Lv 1 (`Number of comments` hiển thị `Remaining 2 comments`).

#### 2. Ý (2) — Chi tiêu Point/GP tính cả Gift Gacha (`SEND_GIFT_GACHA`): **PASS**
- Giao dịch Gift Gacha `-1,200` Point (`transactions.id = 14874`, `action_type = 35` — `SEND_GIFT_GACHA`, lúc `16:44:41`) đã được tính vào điều kiện Point/GP và kích hoạt lên **Soldier Lv 1** (`user_soldier_level.id = 159`, lúc `16:44:42`).

👉 Đề xuất **Reopen** để kiểm tra lại Ý (1).
```
