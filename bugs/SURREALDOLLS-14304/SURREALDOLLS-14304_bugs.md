# BUG VERIFICATION REPORT — SURREALDOLLS-14304 (cha) / 15546 / 15547 — K202

- **Ticket:** [SURREALDOLLS-14304](https://issoh.backlog.com/view/SURREALDOLLS-14304) (Parent) · [SURREALDOLLS-15546](https://issoh.backlog.com/view/SURREALDOLLS-15546) (X) · [SURREALDOLLS-15547](https://issoh.backlog.com/view/SURREALDOLLS-15547) (LINE)
- **Môi trường:** DEV (`Need Verify (Dev)`) — `https://api-dev.surrealdolls.com/api/v1/users/...`
- **Ngày kiểm tra:** 04/12/2026 09:31–09:33 (GMT+7)
- **User test:** Firebase UID `psY7hrryN5gdkPn4HzV9MnCCoqs1` (Google `ngadtp@mumesoft.vn` + X + LINE `Leo1133`)
- **Hình thức:** API live (curl). DB DEV (`localhost:15432`) không kết nối được (SSM tunnel chưa bật) → chưa đối soát `user_providers.updated_at`.

## 1. SURREALDOLLS-15546 (X — `POST /users/sync-sns-account/`)

| # | Case | Request | Expected | Actual | KQ |
|:-:|:--|:--|:--|:--|:-:|
| 1 | Baseline TK X cũ chưa sync (AC-5) | `GET /get-list-provider/` | `x:true, x_account:null`, không fallback email | `x:true, x_account:null` | PASS |
| 2 | Sync lần đầu, không có `@` (AC-1) | `account:"qa_x_15546"` | 200, lưu `@qa_x_15546` | 200 `正常に更新されました。` → GET `x_account:"@qa_x_15546"` | PASS |
| 3 | Đổi username, có sẵn `@` (AC-2) | `account:"@qa_x_15546_v2"` | 200, cập nhật tên mới, không double `@` | GET `x_account:"@qa_x_15546_v2"` | PASS |
| 4 | Gọi lại cùng giá trị (AC-2 idempotent) | `account:"@qa_x_15546_v2"` | 200, giá trị giữ nguyên | 200, giữ nguyên | PASS |
| 5 | Strip + control chars | `"  qa_x\r\n_ctrl\t  "` | Bỏ khoảng trắng/ký tự điều khiển | `x_account:"@qa_x_ctrl"` | PASS |
| 6 | `provider_id:"line.me"` (AC-3) | | 400/422 | 422 `Input should be 'twitter.com'` | PASS |
| 7 | `provider_id:"google.com"` (AC-3) | | 400/422 | 422 | PASS |
| 8 | `account:""` / `"   "` / `"@"` (AC-3) | | 422 | 422 `A valid X username is required` (cả 3) | PASS |
| 9 | `account` 256 ký tự (AC-3) | | 422 | 422 `at most 255 characters` | PASS |
| 10 | 255 ký tự không `@` (sau chuẩn hóa = 256) | | 422 | 422 `normalized X username must not exceed 255` | PASS |
| 11 | Thiếu field `account` | | 422 | 422 `missing` | PASS |
| 12 | Không token / token sai | | 401 | 401 `認証されていないアクセスです。` | PASS |
| 13 | DB không đổi khi request lỗi | GET sau case 6–11 | `x_account` giữ nguyên | Giữ nguyên | PASS |
| 14 | User chưa link X → 404 `CMMSG56` (AC-4) | | 404 | **Chưa test** (cần token user không có X) | PENDING |
| 15 | Unlink X → `x_account:null` + guard 60s (AC-6) | | 404 khi sync trong 60s | **Chưa test** (sẽ gỡ X khỏi TK test, chờ người dùng đồng ý) | PENDING |

> Trạng thái cuối của TK test: `x_account = "@qa_x_15546_v2"` (giá trị test, không phải username X thật).

## 2. SURREALDOLLS-15547 (LINE — refresh `display_name` khi `POST /users/line-login/`)

| # | Case | KQ |
|:-:|:--|:-:|
| 1 | `GET /get-list-provider/` trả `line:true, line_display_name:"Leo1133", line_account:"Leo1133"` (đã có verified mapping) | PASS (baseline) |
| 2 | AC-1: Đổi tên LINE → đăng nhập LINE lại → tên mới | PENDING — cần login LINE thật (id_token), không thể giả lập bằng Firebase token |
| 3 | AC-2: Tên không đổi / claim rỗng → không ghi DB | PENDING — cần DB tunnel đối soát `updated_at` |
| 4 | AC-3: TK khóa/xóa/chờ xóa → 401 `CMMSG4` | PENDING |
| 5 | AC-4: LINE mới (onboarding) → không ghi DB | PENDING |

## 3. SURREALDOLLS-14304 (Parent) — regression schema
Response giữ đủ 6 boolean + `line_display_name` + 5 `*_account`; `google_account:"ngadtp@mumesoft.vn"`, `apple_account/facebook_account:null` (chưa link) → **PASS**.

## 3b. Đối soát DB DEV (`user_providers`, user_id=350, query read-only 09:34)

| id | provider_id | provider_uid | display_name | created_at (UTC) | updated_at (UTC) |
|:-:|:--|:--|:--|:--|:--|
| 416 | google.com | NULL | NULL | 2026-04-16 03:21:13 | 2026-04-16 03:21:13 |
| 686 | line.me | `U817dccc0…ec41c30` | Leo1133 | 2026-12-04 02:17:43 | 2026-12-04 02:17:43 |
| 687 | twitter.com | NULL | @qa_x_15546_v2 | 2026-12-04 02:19:10 | 2026-12-04 02:32:50 |

- 15546: chỉ 1 dòng `twitter.com` (upsert, không tạo dòng trùng), `updated_at` khớp lần sync cuối 02:32:50, `provider_uid` không bị ghi đè → PASS.
- 15547: dòng LINE có `provider_uid` (verified mapping) và `display_name` khớp API; chưa có lần login LINE sau liên kết (`updated_at = created_at`) → AC-1/AC-2 vẫn PENDING.

## 4. Log
- `GET` baseline: `x-request-id: 4e6c4d67-4785-466d-be51-b21b9d306601` (02:31:59 GMT)
- Full log curl: `brain/.../scratch/get_list_provider_before.log`, `sync_validation.log`, `sync_happy.log`

## 5. Cập nhật 09:51 — Unlink & relink X trên app
- Dòng `twitter.com` id 687 (`@qa_x_15546_v2`) bị xóa khi unlink → AC-6 (15546) PASS.
- Relink X tạo dòng id 693 lúc 2026-12-04 02:49:55 UTC, `display_name = NULL`; API `x_account: null` → app chưa gửi username qua `sync-sns-account` (phạm vi task Mobile, không thuộc 3 ticket BE).
- Còn PENDING: 15546 AC-4 (404 CMMSG56 user chưa link X); 15547 AC-1..AC-4 (cần login LINE thật).

---

## 6. Cập nhật kiểm tra DEV — 07/12/2026 (11:00–11:06 GMT+7)

### 6.1. Hiện trạng Backlog & Định tuyến môi trường
- **3 ticket BE + cha:** `SURREALDOLLS-14304`, `SURREALDOLLS-15546`, `SURREALDOLLS-15547` đều đang ở trạng thái **`Need Verify (Dev)`** (Due Date: `Dec 7, 2026`).
- **Task phụ thuộc Mobile (`SURREALDOLLS-15583` — `[MB] update sns account name to server`):**
  - Trạng thái: **`Need Verify (Dev)`** | Assignee: `Mume_ウエン`.
  - Cập nhật mới nhất: **07/12/2026 10:54** `Mume_ズィ（モバイル）` chuyển lại `Need Verify (Dev)` với **Build version 462** (sau khi Build 460 lúc 08:48 chưa merge `pre-release/9.12.26`).
  - Phạm vi test Mobile cần kiểm trên Build 462 DEV: (1) Login Google/Apple/Phone → K202 → link X; (2) Logout → Login bằng X → K202; (3) Login bằng X với TK mới qua đăng ký → K202 (lưu ý giới hạn 60s cooldown nếu unlink rồi relink ngay).
- **STG vs DEV:** `POST https://api-stg.surrealdolls.com/api/v1/users/sync-sns-account/` trả về **`404`** (BE 15546 chưa deploy STG). Trên DEV, route đã có (`api-dev`).

### 6.2. Kiểm tra live DEV API & OpenAPI Contract (07/12/2026)
- Log lưu tại: `scratch/dev_verify_0712.log` và `scratch/dev_openapi_k202.txt`.

| # | Endpoint / Hạng mục (DEV) | Input | Kết quả thực tế (`x-request-id`) | Đánh giá |
|:-:|:--|:--|:--|:-:|
| 1 | `OpenAPI /openapi.json` — `SyncSnsAccountRequest` | Schema check | `provider_id` const `"twitter.com"`, `account` `maxLength: 255` -> `200 MessageResponse` | PASS |
| 2 | `OpenAPI /openapi.json` — `LinkedAccountsSchema` | Schema check | Đủ 6 boolean + `line_display_name` + 5 `*_account` (`apple_account`, `x_account`, `google_account`, `facebook_account`, `line_account`) | PASS |
| 3 | `POST /api/v1/users/sync-sns-account/` (no token) | `{"provider_id":"twitter.com","account":"@test"}` | `401` `認証されていないアクセスです。` (`4c0d3b44-cd43-4347-889e-35c351d5295c`) | PASS |
| 4 | `POST /api/v1/users/sync-sns-account/` (invalid token) | Bearer `invalid_token_123` | `401` `認証されていないアクセスです。` (`621fbee6-5226-41e2-a384-2d173218b3be`) | PASS |
| 5 | `GET /api/v1/users/get-list-provider/` (no token) | No Authorization | `401` `認証されていないアクセスです。` (`b1768217-3ae3-42d1-a583-42facee27a45`) | PASS |
| 6 | `POST /api/v1/users/line-login-challenge/` | `{}` | `200` trả `nonce` + `expires_in: 300` (`9ec9fef3-1b6d-4823-b4e2-a19336fbf3ac`) | PASS |
| 7 | `POST /api/v1/users/line-login/` (missing body) | `{}` | `422` missing `id_token`, `nonce` (`3ce0fc14-5af6-46f2-91c6-b3dd95165d04`) | PASS |
| 8 | `POST /api/v1/users/line-login/` (empty strings) | `{"id_token":"","nonce":""}` | `400` `無効なリクエストです。入力内容を確認してください。` (`b995d3f4-098c-4b0d-bb6c-296079f6a9e1`) | PASS |
| 9 | `POST /api/v1/users/line-login/` (invalid `id_token`) | `{"id_token":"invalid.jwt.token","nonce":"test_nonce_123"}` | `400` `無効なリクエストです。入力内容を確認してください。` (`14a388e5-e5f9-4319-abc1-df605eef7ce7`) | PASS |

### 6.3. Kiểm tra công cụ & DB DEV (07/12/2026)
- **Postman MCP:** Trả về `401 Invalid API Key` → không lấy được token user lưu sẵn từ Postman.
- **DB DEV (`surreal-db-dev`):** `ECONNREFUSED 127.0.0.1:15432` → SSM tunnel DEV chưa được bật nên chưa truy vấn được `user_providers`.

### 6.4. Các hạng mục còn PENDING & Điều kiện cần từ Tester để chốt
1. **DB DEV (`15432`):** Cần bật AWS SSM tunnel (`15432`) để đối soát `user_providers` (`user_id = 350` và các case sau khi thao tác trên Build 462).
2. **`SURREALDOLLS-15546` AC-4 (`404 CMMSG56`):** Cần Firebase ID token hợp lệ của một user DEV **chưa liên kết `twitter.com`** để gọi `POST /api/v1/users/sync-sns-account/` xác nhận trả `404 CMMSG56`.
3. **`SURREALDOLLS-14304` + `SURREALDOLLS-15583` E2E (Build 462 DEV):** Cần thao tác trực tiếp trên app Mobile DEV Build 462 (link X từ TK Google/Apple/Phone, logout → login X, đăng ký TK X mới) rồi đối soát lại DB `user_providers.display_name` & `GET /get-list-provider/`.
4. **`SURREALDOLLS-15547` AC-1..AC-4 (LINE `display_name` refresh):** Cần thực hiện đăng nhập LINE thật trên app DEV (`POST /users/line-login/` với `id_token` LINE thật sau khi đổi tên hiển thị LINE, và khi giữ nguyên tên), sau đó đối soát `user_providers.display_name` & `updated_at` trong DB DEV.

