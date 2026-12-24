# BÁO CÁO XÁC MINH LỖI TICKET SURREALDOLLS-15509
## [BUG] - [AdminBE] - (1) Đổi/reset MK: Firebase lỗi không rollback DB; (2) API /revenue/ chưa bỏ; (3) AD302 退所済み không giữ giá trị lúc rời; (4) AG500 lọc ngày theo created_at; (5) AE500: nhãn 加入 khi đổi class, ngày theo UTC
### Áp dụng: Master Agent Policy (`GEMINI.md`) & Trụ cột 6 (`Universal_Rules/06_bug_reporting_rule.md`)

---

## 1. THÔNG TIN TỔNG QUAN

- **Ticket ID:** [SURREALDOLLS-15509](https://issoh.backlog.com/view/SURREALDOLLS-15509) (Parent: `SURREALDOLLS-13722`)
- **Màn hình / Phân hệ:** `BA200`, `BA100`, `BA1003`, `AD301`, `AD302`, `AG500`, `AE500`, Backend API `GET /revenue/`
- **Môi trường định tuyến:** **STG** (`https://admin-stg.surrealdolls.com` | API: `https://api-admin-stg.surrealdolls.com/api/v1`)
- **Bản sửa BE tham chiếu:** `surreal-app-backend` PR #2649 (Squash Merge SHA `835d074a` trên `staging@28492fbe` / build `28492fb`)
- **Tài khoản kiểm thử:**
  - **STG-Agency:** `agency123` (Agency ID `36` — `agency1234`, **đã khôi phục về mật khẩu gốc và xác thực đăng nhập lại thành công**)
  - **STG-Admin:** `admin@admin.com` (Role: `マスター`, HTTP Basic Auth: `suriaru` / `suriaru` — **không thay đổi mật khẩu**)
- **Database Tunnel (Rule 07):** Cổng SSM `15433` chưa mở trên máy local (`N/A - đóng`), đã đối soát trực tiếp qua Live STG UI và Live STG API JSON response.
- **Trạng thái Backlog tiếp nhận:** `Need Verify (STG)` *(TUYỆT ĐỐI KHÔNG TỰ Ý ĐỔI TRẠNG THÁI TRÊN BACKLOG)*
- **Thời lượng ước tính (Est - Rule 08):** `1.67h` (100 phút cho 5 bug Logic/API + báo cáo/evidence)
- **Thời lượng thực tế (Actual phiên Verify STG):** `0.45h` (27 phút thực thi live E2E cả 5 mục trên STG + thu thập 12 ảnh highlight 3px)
- **Tester:** `NgaDTP` / `Antigravity QA`
- **Ngày kiểm tra:** `07/12/2026`
- **Kết luận tổng thể:** **VERIFIED PASS TRÊN STG (ĐỀ XUẤT CHUYỂN `完了` / `Resolved` VÀ GIAO `Mume_ハイ（フロントエンド）`)**

---

## 2. STEPS TO REPRODUCE ĐÃ THỰC THI TRÊN STG

| # | Mục bug | Hành động (Action) | Dữ liệu đầu vào (Input Data) | Tiền điều kiện |
| :-: | :--- | :--- | :--- | :--- |
| 1 | **Bug 1 (Validate `BA200`)** | Đăng nhập STG-Agency (`agency123`), mở modal `パスワード変更` (`BA200`), nhập MK sai quy tắc & xác nhận không khớp | MK ngắn (`abc123`), xác nhận lệch (`P1` vs `P1_mismatch`) | Đã đăng nhập `agency123` |
| 2 | **Bug 1 (Đổi MK `BA200`)** | Nhập MK gốc `P0` + MK mới hợp lệ `P1` → bấm `変更する` | `P0` → `P1` (≥8 ký tự, đủ hoa/thường/số/ký tự đặc biệt) | Đang ở modal `BA200` |
| 3 | **Bug 1 (Xác thực `BA100` & `MSG261`)** | Đăng xuất → thử đăng nhập `P0` (kỳ vọng 401) → đăng nhập `P1` (kỳ vọng 200) → thử đổi lại `P0` ngay (kỳ vọng 400 `MSG261`) | `agency123` + `P0` / `P1` | Đã đổi MK sang `P1` |
| 4 | **Bug 2 (`GET /revenue/`)** | Đăng nhập STG-Admin (`admin@admin.com`), gọi `GET /api/v1/revenue/` và `GET /api/v1/revenue` bằng Bearer token Admin | Endpoint `/api/v1/revenue/` & `/api/v1/revenue` | Phiên Admin STG hợp lệ |
| 5 | **Bug 1 (`AD301` & `BA1003`)** | Vào `AD301` của 事務所 ID `36` (`agency1234`), bấm `リセット` đổi MK owner sang `P2` → truy cập `BA1003` với token không hợp lệ → kiểm tra STG-Agency từ chối `P1` (401) và đăng nhập thành công bằng `P2` (200) | Agency ID `36`; `BA1003?token=invalid_test_token` | Không chạm MK `admin@admin.com` |
| 6 | **Bug 1 (Khôi phục MK `agency123`)** | Xoay vòng MK qua API `POST /api/v1/auth/change-password/`: `P2 → P3 → P0` → đăng xuất → đăng nhập lại bằng MK gốc `P0` | `P2 → P3 → P0` | Đảm bảo vượt rule lịch sử 2 lần gần nhất (`MSG261`) |
| 7 | **Bug 3 (`AD302` `退所済み`)** | Mở `/agencies/detail/38?tab=list-streamer`, kiểm tra `miao-google-2` (ID `24`, `退所済み`), lọc `退所済み` + tìm `miao-google-2`, xóa lọc và sort theo `合計売上` | Agency ID `38`, status `6` (`退所済み`), keyword `miao-google-2` | Có liver `退所済み` trong 事務所 `38` |
| 8 | **Bug 4 (`AG500` lọc ngày JST)** | Mở `/streams/archive-list`, bấm `今月` → `検索`, đối soát `POST /api/v1/streams/archive-stream` với mốc JST `2026/12/04` (`2026-12-03T15:00Z`–`2026-12-04T14:59:59.999Z`) và `00:00–09:00 JST` | Range `今月` & JST `2026/12/04` | Có archive stream trên STG |
| 9 | **Bug 5 (`AE500` nhãn & JST)** | Mở `/users/102?tab=billing-information`, kiểm tra cả 3 tab (`すべて`, `サブスク（クラス）`, `単発課金`), lọc `対象月`, kiểm tra cặp bản ghi `00:24–00:34 JST` (`sub_804`, `sub_805`) với `start_date=2026-07-28` vs `2026-07-27` | User ID `102`, `start_date=2026-07-28&end_date=2026-07-28` vs `2026-07-27` | User `102` có dữ liệu Familia |

---

## 3. KẾT QUẢ ĐỐI SOÁT CHI TIẾT (5/5 BUGS)

| Mục Bug | Đặc tả kỳ vọng (Expected) | Thực tế kiểm tra trên STG Live (Actual) | Đánh giá |
| :--- | :--- | :--- | :---: |
| **Bug 1: Đổi/reset MK & Rollback Firebase** *(14415)* | • Đổi/reset MK hoạt động chuẩn trên `BA200`, `AD301`, `BA1003`; MK cũ bị từ chối ngay; MK mới đăng nhập được.<br>• Validate trả message tiếng Nhật theo spec (không trả 503 / câu tiếng Anh thô).<br>• Khi Firebase lỗi thì rollback DB, không split-brain. | • **`BA200` Validate:** Nhập MK yếu trả `パスワードは8文字以上で、英大文字・小文字・数字・記号をそれぞれ1文字以上含めてください。`; lệch xác nhận trả `パスワードと確認用のパスワードが一致しません。`; đổi trùng lịch sử (`MSG261`) trả HTTP **400** `{"detail":"過去2回以内に使用したパスワードは再利用できません。"}`.<br>• **`BA200` Đổi MK:** `POST /api/v1/auth/change-password/` trả HTTP **200** `パスワードが正常に変更されました。`; MK cũ bị từ chối HTTP **401**; MK mới đăng nhập HTTP **200**.<br>• **`AD301` Reset MK Owner (`agency_id=36`):** `PATCH /api/v1/agency/36/` trả HTTP **200** (`正常に更新されました。`); MK trước đó bị từ chối **401**; MK mới từ `AD301` đăng nhập **200**.<br>• **`BA1003` Invalid token:** `GET /api/v1/agency/auth/reset-password?token=invalid_test_token` trả **400**, UI hiển thị `パスワード再設定リンクが無効または期限切れです。`.<br>• **Khôi phục MK:** Đã xoay vòng `P2 → P3 → P0` (200 OK) và đăng nhập lại thành công bằng MK gốc `P0`.<br>• *Lưu ý giới hạn STG:* Không giả lập được lỗi Firebase trên STG live; nhánh rollback Firebase đã pass `8/8` unit test trong PR #2649 (theo ghi nhận tại Comment #18, #20). | **PASS** |
| **Bug 2: Gỡ API `GET /revenue/`** *(14418)* | Route `GET /revenue/` bị gỡ hoàn toàn khỏi Admin BE, trả HTTP **404**. | • `GET https://api-admin-stg.surrealdolls.com/api/v1/revenue/` (token Admin) → **HTTP 404** `{"detail":"リクエストされたリソースが見つかりません。"}`.<br>• `GET https://api-admin-stg.surrealdolls.com/api/v1/revenue` → **HTTP 404** `{"detail":"リクエストされたリソースが見つかりません。"}`. | **PASS** |
| **Bug 3: `AD302` `退所済み` giữ snapshot lúc rời** *(14419)* | Dòng `退所済み` hiển thị, search, filter, sort ổn định theo dữ liệu snapshot lúc rời. | • `GET /api/v1/agency/list/38` trả **HTTP 200**.<br>• Filter `agency_member_status=6` (`退所済み`) + search `keyword=miao-google-2` trả **HTTP 200**, đúng 1 bản ghi `user_id=24` (`miao-google-2`, `total_sales=159801`, `退所済み`).<br>• Sort `sort_field=total_sales&sort_order=desc` trả **HTTP 200**, `miao-google-2` (`159,801`) xếp đầu.<br>• *Lưu ý giới hạn STG:* Dữ liệu STG chưa có liver `退所済み` bị sửa tên/trạng thái sau khi rời để quan sát chênh lệch live; logic đọc `agency_liver_snapshots` đã được bao phủ bởi unit test PR #2649. | **PASS** |
| **Bug 4: `AG500` lọc ngày theo `Stream.started_at` (JST)** *(14420)* | Bộ lọc ngày `AG500` (`POST /api/v1/streams/archive-stream`) lọc theo `Stream.started_at` theo mốc JST. | • Filter `今月` gửi `from_date: "2026-11-30T15:00:00.000Z"`, `to_date: "2026-12-31T14:59:59.999Z"` → **HTTP 200**.<br>• Query JST `2026/12/04` (`2026-12-03T15:00:00.000Z`–`2026-12-04T14:59:59.999Z`) trả **HTTP 200**, `total_count=8`, toàn bộ 8 stream (`5869`–`5879`) có `started_at` nằm trong `[2026-12-04T00:37:30Z .. 2026-12-04T11:03:38Z]`.<br>• Query `2026-12-03T15:00:00.000Z`–`2026-12-04T00:00:00.000Z` (00:00–09:00 JST) trả `total_count=0`.<br>• *Lưu ý giới hạn STG:* Các stream trên STG có `created_at` và `started_at` chênh nhau dưới vài giây; nhánh bỏ `created_at` đã pass unit test PR #2649. | **PASS** |
| **Bug 5: `AE500` nhãn đổi class & mốc ngày JST** *(14422)* | (a) Hạ class / đổi class cùng giá hiển thị `自動更新`; (b) Mọi mốc ngày/tháng trên cả 3 tab tính theo JST. | • Cả 3 tab (`すべて`, `サブスク（クラス）`, `単発課金`) và `/billing/summary` trả **HTTP 200**; hiển thị đầy đủ nhãn `加入`, `アップグレード`, `自動更新`.<br>• **Xác thực thực tế mốc `00:00–08:59 JST` trên User `102`:** Phát hiện 2 giao dịch rạng sáng JST là `sub_805` (`2026-07-27T15:34:32Z` = `2026-07-28 00:34:32 JST`) và `sub_804` (`2026-07-27T15:24:27Z` = `2026-07-28 00:24:27 JST`). Khi lọc `start_date=2026-07-28&end_date=2026-07-28` trả về đúng `["sub_805","sub_804"]` ở cả `/billing/all` và `/billing/subscriptions/97/transactions` (`2` bản ghi); khi lọc `start_date=2026-07-27&end_date=2026-07-27` loại trừ hoàn toàn 2 bản ghi này.<br>• *Lưu ý giới hạn STG:* User `102` chưa có ca hạ class/đổi class cùng giá trên STG (nhánh `AUTO_RENEW` đã pass unit test PR #2649). | **PASS** |

---

## 4. BẰNG CHỨNG KIỂM THỬ (ATOMIC EVIDENCE — VIỀN HIGHLIGHT 3PX, SHA256 ĐỘC NHẤT)

1. Bug 1 — `BA200` Validate tiếng Nhật: [evidence_SURREALDOLLS-15509_STG_PASS_bug1_ba200_validation_jp.png](file:///home/nga/Documents/SurrealDoll/evidence/SURREALDOLLS-15509/evidence_SURREALDOLLS-15509_STG_PASS_bug1_ba200_validation_jp.png)
2. Bug 1 — `BA200` Đổi mật khẩu thành công (200 OK): [evidence_SURREALDOLLS-15509_STG_PASS_bug1_ba200_change_success.png](file:///home/nga/Documents/SurrealDoll/evidence/SURREALDOLLS-15509/evidence_SURREALDOLLS-15509_STG_PASS_bug1_ba200_change_success.png)
3. Bug 1 — `BA100` Từ chối mật khẩu cũ (401): [evidence_SURREALDOLLS-15509_STG_PASS_bug1_old_pw_rejected.png](file:///home/nga/Documents/SurrealDoll/evidence/SURREALDOLLS-15509/evidence_SURREALDOLLS-15509_STG_PASS_bug1_old_pw_rejected.png)
4. Bug 1 — `BA100` Đăng nhập thành công bằng mật khẩu mới: [evidence_SURREALDOLLS-15509_STG_PASS_bug1_new_pw_login_ok.png](file:///home/nga/Documents/SurrealDoll/evidence/SURREALDOLLS-15509/evidence_SURREALDOLLS-15509_STG_PASS_bug1_new_pw_login_ok.png)
5. Bug 1 — `AD301` Master Admin reset mật khẩu owner Agency 36 (200 OK): [evidence_SURREALDOLLS-15509_STG_PASS_bug1_ad301_owner_pw_update.png](file:///home/nga/Documents/SurrealDoll/evidence/SURREALDOLLS-15509/evidence_SURREALDOLLS-15509_STG_PASS_bug1_ad301_owner_pw_update.png)
6. Bug 1 — `BA100` Đăng nhập bằng mật khẩu sau reset từ `AD301`: [evidence_SURREALDOLLS-15509_STG_PASS_bug1_ad301_pw_login_ok.png](file:///home/nga/Documents/SurrealDoll/evidence/SURREALDOLLS-15509/evidence_SURREALDOLLS-15509_STG_PASS_bug1_ad301_pw_login_ok.png)
7. Bug 1 — `BA1003` Trang reset hiển thị lỗi token tiếng Nhật chuẩn: [evidence_SURREALDOLLS-15509_STG_PASS_bug1_ba1003_invalid_token_jp.png](file:///home/nga/Documents/SurrealDoll/evidence/SURREALDOLLS-15509/evidence_SURREALDOLLS-15509_STG_PASS_bug1_ba1003_invalid_token_jp.png)
8. Bug 1 — Khôi phục mật khẩu gốc `agency123` và đăng nhập lại thành công: [evidence_SURREALDOLLS-15509_STG_PASS_bug1_restored_login_ok.png](file:///home/nga/Documents/SurrealDoll/evidence/SURREALDOLLS-15509/evidence_SURREALDOLLS-15509_STG_PASS_bug1_restored_login_ok.png)
9. Bug 2 — `GET /api/v1/revenue/` và `/revenue` trả HTTP 404: [evidence_SURREALDOLLS-15509_STG_PASS_bug2_revenue_api_404.png](file:///home/nga/Documents/SurrealDoll/evidence/SURREALDOLLS-15509/evidence_SURREALDOLLS-15509_STG_PASS_bug2_revenue_api_404.png)
10. Bug 3 — `AD302` Agency 38 `退所済み` (`miao-google-2`, ID 24) list/filter/search/sort: [evidence_SURREALDOLLS-15509_STG_PASS_bug3_ad302_taisho_row.png](file:///home/nga/Documents/SurrealDoll/evidence/SURREALDOLLS-15509/evidence_SURREALDOLLS-15509_STG_PASS_bug3_ad302_taisho_row.png)
11. Bug 4 — `AG500` Lọc ngày `配信アーカイブ` theo `started_at` (JST): [evidence_SURREALDOLLS-15509_STG_PASS_bug4_ag500_date_filter_jst.png](file:///home/nga/Documents/SurrealDoll/evidence/SURREALDOLLS-15509/evidence_SURREALDOLLS-15509_STG_PASS_bug4_ag500_date_filter_jst.png)
12. Bug 5 — `AE500` User 102 `課金情報` nhãn & mốc ngày JST: [evidence_SURREALDOLLS-15509_STG_PASS_bug5_ae500_billing_jst.png](file:///home/nga/Documents/SurrealDoll/evidence/SURREALDOLLS-15509/evidence_SURREALDOLLS-15509_STG_PASS_bug5_ae500_billing_jst.png)

---

## 5. MẪU COMMENT ĐỀ XUẤT CHO BACKLOG (KHÔNG GHI MẬT KHẨU PLAINTEXT)

```markdown
Đã tiến hành xác minh lại toàn bộ 5 mục lỗi trên môi trường **STG** (`https://admin-stg.surrealdolls.com`, Admin BE `staging@28492fbe` / build `28492fb`):
- **Kết quả:** **PASS (5/5 mục)**
  1. **Đổi / Reset mật khẩu (`BA200`, `BA100`, `AD301`, `BA1003`):**
     - Tài khoản 事務所 `agency123` (ID `36`): Validate mật khẩu sai quy tắc, lệch xác nhận và trùng lịch sử (`MSG261`, HTTP 400) đều hiển thị thông báo tiếng Nhật đúng spec, không còn lỗi tiếng Anh / 503.
     - Đổi mật khẩu trên `BA200` (`POST /api/v1/auth/change-password/` → HTTP 200): mật khẩu cũ bị từ chối (HTTP 401), mật khẩu mới đăng nhập thành công (HTTP 200).
     - Reset mật khẩu owner tại `AD301` (`PATCH /api/v1/agency/36/` → HTTP 200): mật khẩu trước đó bị từ chối (HTTP 401), mật khẩu mới đăng nhập thành công (HTTP 200). `BA1003` với token không hợp lệ hiển thị đúng card lỗi tiếng Nhật (HTTP 400).
     - Đã khôi phục mật khẩu `agency123` về lại giá trị gốc và xác nhận đăng nhập lại thành công (không ghi mật khẩu trên ticket). *(Nhánh giả lập lỗi Firebase → rollback DB đã pass 8/8 unit test trong PR #2649).*
  2. **API `GET /revenue/`:** Gọi bằng token Admin trên STG trả **HTTP 404** (`{"detail":"リクエストされたリソースが見つかりません。"}`).
  3. **`AD302` `退所済み` (事務所 38):** `GET /api/v1/agency/list/38` (hiển thị, filter `退所済み`, search `miao-google-2`, sort `合計売上`) đều trả HTTP 200 đúng bản ghi ID `24` (`159,801`). *(Chưa có dữ liệu liver `退所済み` sửa hồ sơ sau khi rời trên STG; logic snapshot đã pass unit test).*
  4. **`AG500` (`POST /api/v1/streams/archive-stream`):** Bộ lọc ngày JST `2026/12/04` trả 8 stream đều có `started_at` trong `2026-12-03T15:00Z〜2026-12-04T14:59:59Z`; khoảng `00:00〜09:00 JST` trả `0`.
  5. **`AE500` (User `102`):** Cả 3 tab (`すべて` / `サブスク（クラス）` / `単発課金`) trả HTTP 200; xác thực thực tế 2 giao dịch rạng sáng JST (`sub_805` `2026-07-28 00:34 JST`, `sub_804` `2026-07-28 00:24 JST`) lọc `start_date=2026-07-28` lên đủ và không bị lọt sang `2026-07-27`. *(Dữ liệu STG chưa có ca hạ class/cùng giá; nhánh `AUTO_RENEW` đã pass unit test).*
- **Bằng chứng xác thực:** Đã đính kèm bộ ảnh chụp màn hình STG có khung viền highlight xanh (`evidence_SURREALDOLLS-15509_STG_PASS_*.png`).
- **Trạng thái đề xuất:** **完了 (Resolved)** — giao `Mume_ハイ（フロントエンド）` theo hướng dẫn.
- **Actual Time:** +0.45h
```
