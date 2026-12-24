# Báo Cáo Verify Bug — SURREALDOLLS-15455 (STG)

## 1. Thông tin chung
- **Ticket:** [SURREALDOLLS-15455](https://issoh.backlog.com/view/SURREALDOLLS-15455)
- **Tiêu đề:** `[BUG] - [BE][Mission] - (1) Nhận được thưởng mission DAILY của ngày cũ; (2) 「ウィスパーをもらう」 không tính stream con; (3) like stream nhận được tính cả self-like`
- **Trạng thái Backlog:** `Need Verify (STG)` *(không tự ý thay đổi trạng thái trên Backlog)*
- **Ngày kiểm tra:** `2026-12-15`
- **Môi trường:**
  - App STG: `1.0.0+201` (Android)
  - API STG: `api-stg e351cb3`
  - DB STG: `surreal_stg` (Read-Only qua SSM Tunnel `127.0.0.1:15433`)
- **Tài khoản kiểm thử:**
  - Liver / Viewer chính: `user_id = 137` (`ngaphg.leo@gmail.com` / `Leo Leo`, `room_id = 191`)
  - Viewer phụ: `user_id = 134`

---

## 2. Kết quả đối soát theo 4 kịch bản verify STG

| # | Kịch bản kiểm tra | Kết quả | Chi tiết đối soát UI & DB |
|---|---|---|---|
| **1** | **Mission DAILY trong ngày & ngày cũ** | **PASS** | - **DAILY trong ngày (`ua.id = 5033` — `配信を30分視聴する`):** Bấm `受取` → đổi `GET済`, số dư `C: 0 → 30`, DB `user_achievements.is_reward_claimed = true` (`2026-12-15T06:47:14.907Z`).<br>- **DAILY ngày cũ (`ua.id = 4466, 4468` — `2ショットチケットを1枚/2枚消費する`, `period_date = 2026-11-12T17:00:00Z`):** Trên UI ngày `15/12` đã reset về `0/1`, `0/2` và không còn nút `受取`; DB giữ `is_reward_claimed = false`, `GP` giữ nguyên `600`. |
| **2** | **Achievement (`アチーブメント`) từ ngày cũ** | **PASS** | Các achievement hoàn thành từ `2026-12-09` (`ua.id = 4866, 4867, 4868, 4869`) vẫn hiển thị nút `受取` bình thường trên tab `アチーブメント` (không bị giới hạn ngày). |
| **3** | **Mission `「ウィスパーをもらう」`** | **PASS (stream cha) / N/A UI (stream con)** | - **Stream cha (`id = 5997`, `06:48:35Z – 06:49:50Z`):** Viewer gửi whisper → kết thúc stream, DB cập nhật `B200.receive_whispers`: `1 → 2` và `B200.receive_whispers_from_unique_users`: `1 → 2` (`06:49:52.025Z`).<br>- **Stream con 2ショット private (`id = 6006`, `parent_stream_id = 6005`, `room_id = 192`):** Trên UI app, phòng 2ショット không hỗ trợ gửi whisper nên không thao tác được trực tiếp trên app (logic BE cho stream con đã được verify ở DEV). |
| **4** | **Like stream nhận được (loại self-like)** | **PASS (viewer like) / N/A UI (self-like)** | - **Viewer like:** Viewer `user_id = 134` thả tim stream `id = 5997` (`user_likes.id = 10982`, `06:49:51.436Z`) → DB cập nhật `B200.receive_stream_likes_total`: `1 → 2`, `B200.receive_likes_in_single_stream`: `1` (max 1 stream = 1, khớp với 2 stream `5914` và `5997`).<br>- **Self-like:** UI app không hỗ trợ liver tự like stream của mình; DB không có bản ghi `source_user_id = target_user_id`. |

---

## 3. Bằng chứng Cơ sở dữ liệu (STG `surreal_stg`)

### 3.1. `user_achievements` (`user_id = 137`)
| `ua.id` | `achievement_id` | `name` | `condition_type` | `period_date` (UTC) | `is_reward_claimed` | `updated_at` (UTC) |
|---:|---:|---|---:|---|---|---|
| 5033 | 545 | `B200.watch_streams_for_minutes` | 2 (DAILY) | `2026-12-14T17:00:00.000Z` | `true` | `2026-12-15T06:47:14.907Z` |
| 5034 | 546 | `B200.watch_streams` | 2 (DAILY) | `2026-12-14T17:00:00.000Z` | `false` | `2026-12-15T05:21:48.074Z` |
| 4468 | 550 | `B200.use_2_shot_tickets` | 2 (DAILY) | `2026-11-12T17:00:00.000Z` | `false` | `2026-11-13T07:30:28.526Z` |
| 4466 | 549 | `B200.use_2_shot_tickets` | 2 (DAILY) | `2026-11-12T17:00:00.000Z` | `false` | `2026-11-13T07:28:54.555Z` |
| 4869 | 431 | `B200.receive_whispers_from_unique_users` | 1 (ACHIEVEMENT) | `null` | `false` | `2026-12-09T08:30:20.410Z` |
| 4868 | 426 | `B200.receive_whispers` | 1 (ACHIEVEMENT) | `null` | `false` | `2026-12-09T08:30:20.410Z` |
| 4867 | 416 | `B200.receive_likes_in_single_stream` | 1 (ACHIEVEMENT) | `null` | `false` | `2026-12-09T08:30:18.960Z` |
| 4866 | 391 | `B200.receive_stream_likes_total` | 1 (ACHIEVEMENT) | `null` | `false` | `2026-12-09T08:30:18.960Z` |

### 3.2. `user_achievement_progress` (`user_id = 137`)
| `id` | `achievement_name` | Giá trị trước (`13:33`) | Giá trị sau (`13:50`) | `updated_at` (UTC) |
|---:|---|---:|---:|---|
| 3265 | `B200.receive_whispers` | `1` | `2` | `2026-12-15T06:49:52.025Z` |
| 3266 | `B200.receive_whispers_from_unique_users` | `1` | `2` | `2026-12-15T06:49:52.025Z` |
| 3263 | `B200.receive_stream_likes_total` | `1` | `2` | `2026-12-15T06:49:51.719Z` |
| 3264 | `B200.receive_likes_in_single_stream` | `1` | `1` | `2026-12-15T06:49:51.719Z` |

### 3.3. `streams` & `user_likes`
- **Stream cha (`id = 5997`):** `room_id = 191`, `parent_stream_id = null`, `started_at = 2026-12-15T06:48:35Z`, `completed_at = 2026-12-15T06:49:50.513Z`, `status = 3`.
- **Stream cha (`id = 6005`):** `room_id = 191`, `parent_stream_id = null`, `started_at = 2026-12-15T06:51:00Z`, `completed_at = 2026-12-15T07:21:37.815Z`, `status = 3`.
- **Stream con 2ショット private (`id = 6006`):** `room_id = 192`, `parent_stream_id = 6005`, `type = 4`, `started_at = 2026-12-15T06:51:29.187Z`, `completed_at = 2026-12-15T07:21:29.206Z`, `status = 3` (`user_stats` = 0 rows do UI 2ショット không hỗ trợ gửi whisper).
- **`user_likes` (`target_user_id = 137`):**
  - `id = 10982`: `source_user_id = 134` → `target_user_id = 137`, `target_type = 1`, `target_id = 5997`, `is_deleted = false` (`2026-12-15T06:49:51.436Z`).
  - `id = 10978`: `source_user_id = 88` → `target_user_id = 137`, `target_type = 1`, `target_id = 5914`, `is_deleted = false` (`2026-12-09T08:30:18.503Z`).

---

## 4. Ảnh bằng chứng (Evidence Screenshots)
1. **B200 tab `デイリー` trước khi nhận thưởng (`13:37`, `C = 0`, `GP = 600`, `2/12`):**
   - [evidence_SURREALDOLLS-15455_01_B200_daily_before_claim_STG_20261215.jpg](../../evidence/SURREALDOLLS-15455/evidence_SURREALDOLLS-15455_01_B200_daily_before_claim_STG_20261215.jpg)
2. **B200 tab `デイリー` cuộn xuống — mission ngày cũ `2ショットチケットを2枚消費する` đã reset `0/2` (`13:37`):**
   - [evidence_SURREALDOLLS-15455_02_B200_daily_old_reset_STG_20261215.jpg](../../evidence/SURREALDOLLS-15455/evidence_SURREALDOLLS-15455_02_B200_daily_old_reset_STG_20261215.jpg)
3. **B200 tab `デイリー` sau khi bấm `受取` `配信を30分視聴する` (`13:47`, `C = 30`, `GP = 600`, `GET済`):**
   - [evidence_SURREALDOLLS-15455_03_B200_daily_after_claim_STG_20261215.jpg](../../evidence/SURREALDOLLS-15455/evidence_SURREALDOLLS-15455_03_B200_daily_after_claim_STG_20261215.jpg)
4. **B200 tab `アチーブメント` — các achievement hoàn thành từ `09/12` vẫn hiển thị nút `受取` (`13:55`):**
   - [evidence_SURREALDOLLS-15455_04_B200_achievement_tab_STG_20261215.jpg](../../evidence/SURREALDOLLS-15455/evidence_SURREALDOLLS-15455_04_B200_achievement_tab_STG_20261215.jpg)

---

## 5. Mẫu Comment sẵn sàng dán lên Backlog

```markdown
Verify STG (15/12/2026) — PASS (các hạng mục thao tác được trên UI app)

**Môi trường & Tài khoản:**
- App STG: `1.0.0+201` (Android)
- API STG: `api-stg e351cb3`
- Tài khoản: Liver `user_id = 137` (`ngaphg.leo@gmail.com` / `Leo Leo`), Viewer `user_id = 134`

**Kết quả kiểm tra:**
1. **Mission DAILY ngày cũ & trong ngày:**
   - **DAILY trong ngày:** Hoàn thành `配信を30分視聴する` (`ua.id = 5033`) → bấm `受取` → chuyển `GET済`, `C: 0 → 30`, DB `is_reward_claimed = true` (`06:47:14Z`) — **PASS**.
   - **DAILY ngày cũ:** Trong DB còn 2 bản ghi ngày cũ chưa nhận (`ua.id = 4466, 4468`, `period_date = 2026-11-12T17:00:00Z`). Trên app ngày 15/12 đã reset `0/1`, `0/2`, không còn nút `受取`; DB giữ nguyên `is_reward_claimed = false`, `GP = 600` — **PASS**.

2. **Achievement (`アチーブメント`) từ ngày cũ:**
   - Các achievement hoàn thành từ `09/12` (`ua.id = 4866, 4867, 4868, 4869`) vẫn hiển thị nút `受取` bình thường trên tab `アチーブメント` — **PASS**.

3. **Mission 「ウィスパーをもらう」:**
   - **Stream cha (`id = 5997`):** Viewer gửi whisper → kết thúc stream → DB cập nhật `B200.receive_whispers`: `1 → 2`, `B200.receive_whispers_from_unique_users`: `1 → 2` (`06:49:52Z`) — **PASS**.
   - **Stream con 2ショット private (`id = 6006`, `parent_stream_id = 6005`):** Trên UI app, phòng 2ショット không hỗ trợ gửi whisper nên không thao tác được trực tiếp trên app (bỏ qua phần UI; logic BE đã được verify ở DEV).

4. **Like stream nhận được (loại self-like):**
   - **Viewer like:** Viewer `user_id = 134` thả tim stream `id = 5997` (`user_likes.id = 10982`, `06:49:51Z`) → kết thúc stream, DB cập nhật `B200.receive_stream_likes_total`: `1 → 2`, `B200.receive_likes_in_single_stream`: `1` (max 1 stream = 1) — **PASS**.
   - **Self-like:** Trên UI app không hỗ trợ liver tự like stream của mình (bỏ qua phần UI; DB không ghi nhận bản ghi self-like).

**Evidence:** Đính kèm ảnh chụp màn hình B200 tab `デイリー` & `アチーブメント` trước/sau khi kiểm tra.
```
