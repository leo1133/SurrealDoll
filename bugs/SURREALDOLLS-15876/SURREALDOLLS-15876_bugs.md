# BÁO CÁO VERIFY BUG — SURREALDOLLS-15876 (`[事務所 Liver][BE]`)

- **Ticket Backlog:** [SURREALDOLLS-15876](https://issoh.backlog.com/view/SURREALDOLLS-15876) — `[事務所 Liver][BE] - API cập nhật liver vẫn đổi được category đã khoá VTUBER25D`
- **Trạng thái trên Backlog:** `Need Verify (STG)` *(không tự động thay đổi trạng thái trên Backlog)*
- **Môi trường xác thực:** **STG** (`https://admin-stg.surrealdolls.com` | API: `https://api-admin-stg.surrealdolls.com`)
- **Tài khoản test:**
  - **Agency (事務所):** `agency123` (`BC200`: `/agencies/liver/detail/134`, user mẫu: `user_id = 134` — `Nga Nga`)
  - **Admin Master:** `admin@admin.com` (`AE200`: `/users/134`)
- **Ngày verify:** `17/12/2026`

---

## 1. Kết quả kiểm thử đầy đủ 4 bước trên STG

| Bước | Kịch bản kiểm thử | Request / Thao tác thực tế | Kết quả thực tế (Live STG) | Kết luận |
| :-: | :--- | :--- | :--- | :---: |
| **3** | **Agency:** Liver chưa khoá (`category: 1`, `is_category_locked: false`) → đổi sang `VTUBER25D` (`category: 2`) | `POST /api/v1/my-agency/users/134` `{"category":2,"can_livestream":true}` | HTTP **`200 OK`** (`{"detail":"正常に更新されました。"}`). `GET` lại: `category: 2`, **`is_category_locked: true`** (tự động khoá) | **PASS** |
| **1** | **Agency:** Liver đã khoá `VTUBER25D` → gọi API đổi sang category khác (`1`) kèm đổi `can_livestream: false` | `POST /api/v1/my-agency/users/134` `{"category":1,"can_livestream":false}` | HTTP **`400 Bad Request`** (`{"detail":"更新に失敗しました。"}` — chuẩn **CMMSG21**). `GET` lại: `category: 2`, `is_category_locked: true`, `can_livestream: true` (giữ nguyên 100%, không đổi mục nào) | **PASS** |
| **2** | **Agency:** Gửi lại đúng `VTUBER25D` (`category: 2`) kèm đổi `can_livestream: false` | `POST /api/v1/my-agency/users/134` `{"category":2,"can_livestream":false}` | HTTP **`200 OK`** (`{"detail":"正常に更新されました。"}`). `GET` lại: `can_livestream: false` đã lưu thành công *(đã khôi phục về `true`)* | **PASS** |
| **4** | **Admin Master:** Đổi category của liver đã khoá `VTUBER25D` (`2` → `1` `Vライバー`) | Đăng nhập `admin@admin.com` → `/users/134` → chọn `Vライバー` → bấm `保存` | Lưu thành công (`GET /api/v1/user/134`: `beforeCat: 2` → `afterCat: 1`), đồng thời khôi phục sạch dữ liệu ban đầu cho user `134` | **PASS** |

---

## 2. Ảnh bằng chứng (Highlight 3px `#16a34a`)

- **Agency Steps 1–3 (BC200 UI + Live API Network Evidence):** `evidence/SURREALDOLLS-15876/evidence_SURREALDOLLS-15876_agency_steps123_STG_PASS_20261217.png`
- **Admin Master Step 4 (AE200 `/users/134` đổi thành công `2 → 1`):** `evidence/SURREALDOLLS-15876/evidence_SURREALDOLLS-15876_master_step4_STG_PASS_20261217.png`
- **Re-Verify bổ sung (Master khóa `1 → 2`, Agency bỏ trống `category`, giữ khóa vĩnh viễn `is_category_locked=true` sau Master `2 → 1`):** `evidence/SURREALDOLLS-15876/evidence_SURREALDOLLS-15876_reverify_STG_PASS_20261217.png`

---

## 3. Kết quả Re-Verify bổ sung (Full Master + Agency Lock Flow — `17/12/2026`)

| # | Kịch bản bổ sung (`user_id = 134`) | Kết quả thực tế (Live STG) | Kết luận |
| :-: | :--- | :--- | :---: |
| 1 | **Master khóa `1 → 2` (`2.5次元V`)** | AE200 `/users/134` lưu `200 OK`; Agency GET: `category: 2`, `is_category_locked: true` | **PASS** |
| 2 | **Agency đổi `2 → 1` (+ `can_livestream: false`) sau khi Master khóa** | HTTP `400` `{"detail":"更新に失敗しました。"}` (CMMSG21); GET lại: `category: 2`, `can_livestream: true` (rollback sạch) | **PASS** |
| 3 | **Agency gửi lại đúng `category: 2` + `can_livestream: false`** | HTTP `200 OK`; GET lại: `can_livestream: false` | **PASS** |
| 4 | **Agency bỏ trống field `category` (`{"can_livestream": true}`)** | HTTP `200 OK`; GET lại: `can_livestream: true`, `category: 2` giữ nguyên | **PASS** |
| 5 | **Master đổi lại `2 → 1` (`Vライバー`)** | Lưu `200 OK`; Agency GET lại: `category: 1`, **`is_category_locked: true`** (giữ khoá vĩnh viễn với non-Master theo đúng Spec `L302` CR 17/9/2026) | **PASS** |
| 6 | **Agency thử đổi `1 → 2` khi `is_category_locked: true`** | HTTP `400` `{"detail":"更新に失敗しました。"}` (CMMSG21) — bị chặn hoàn toàn | **PASS** |
