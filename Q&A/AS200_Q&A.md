# PHÂN TÍCH ĐẶC TẢ KỸ THUẬT & Q&A CLARIFICATION — MÀN HÌNH `AS200`
## `AS200_振込管理` (Payout Management — Quản lý Chuyển khoản & Rút tiền GMO)

- **Phân hệ / Vai trò:** Admin CMS (`ADMIN`) — Cụm `14. Báo cáo Doanh thu & Rút tiền (Sales & Financial Analytics)`
- **Nguồn đặc tả:** Google Sheet Spec Tổng (`1pxox5GcjOXwKadMnzOa765ptG2huPJSxCiWsrH0_h7Y`, Tab `AS200`, 380 dòng — Cập nhật mới nhất: `18/12/2026`, toàn bộ dòng đã review `OK`)
- **Bản lưu cục bộ:** [AS200_online.json](file:///Users/ngaphuong/projects/SurrealDoll/test_specs/AS200_online.json)
- **Liên kết chéo (Cross-Role):**
  - **Admin:** `AS100` (User Revenue), `AS300` (Exchange Rate), `AS500` (Agency Revenue), `AE800` (User Detail Revenue)
  - **App (User):** `K9064` (振込履歴 — Lịch sử chuyển tiền), `K9065` (GOLD 即時振込申請 — Xin rút sớm), `K9066` (支払履歴 — Lịch sử thanh toán)
- **Tài liệu đính kèm trong Spec:**
  - Frontend HTML Prototype: `https://drive.google.com/file/d/1Peo766ycdQssjMVh-qwBrXX5q-npdVMJ/view?usp=drive_link`
  - Testcase Reference: `https://docs.google.com/spreadsheets/d/15YZyn4feZUdGrlX28uamT1FPkApz0XXf/edit`

---

## I. TỔNG QUAN LUỒNG NGHIỆP VỤ (OVERVIEW & E2E FLOW)

Màn hình `AS200` dùng để **cấp quyền gọi API GMO Aozora Net Bank (OAuth 2.0)**, **xem số dư tài khoản xuất tiền**, **theo dõi từng lô chuyển khoản (`振込依頼`) và từng khoản chuyển của user (`明細`)**, **xuất CSV nộp kế toán (`税理士`)**, và **tải bảng kê thanh toán PDF (`支払明細書`)**.
> **Lưu ý cốt lõi:** Màn `AS200` **KHÔNG duyệt / hủy lệnh** (việc duyệt `承認` do `承認者ユーザー` thực hiện trực tiếp trên web/app GMO trước `11:59` ngày chỉ định chuyển).

```mermaid
flowchart LR
    S1["1. Cấp quyền API GMO<br>(Tab GMO 連携設定)<br>OAuth 2.0 (~30 ngày)"] --> S2["2. Phát sinh yêu cầu<br>• 早期出金: User xin ở K9065<br>• 定期振込: Chốt 0:00 ngày 1"]
    S2 --> S3["3. Batch 9:00 hàng ngày<br>Gom thành 1 振込依頼<br>(Ngày 15 gộp cả 定期振込)"]
    S3 --> S4["4. Duyệt trên GMO<br>承認者 duyệt trước 11:59<br>Quá hạn → 14.9 期限切れ"]
    S4 --> S5["5. Theo dõi & Trả GOLD<br>Polling GMO cập nhật AS200<br>& App K9064 / K9066"]
```

---

## II. KẾT QUẢ QUÉT ĐẶC TẢ 2 BƯỚC (2-PASS SCANNING INVENTORY)

### Pass 1 — Danh mục 13 Khu vực UI Controls (`[No.]`) & Bảng Trạng thái (`14.1`–`14.15`)

| Khu vực | Mã Item | Tên thành phần / Chức năng chính | Loại Control / Phạm vi |
| :---: | :--- | :--- | :--- |
| **1** | `1.1` – `1.7` | **Phần trên cùng (dùng chung mọi tab):** Menu `振込管理`, Banner cảnh báo sắp hết hạn token (`残り {N} 日`), nút `再認可する`, Breadcrumb (`ホーム › 売上管理 › 振込管理`), Tiêu đề, 4 Tab (`GMO 連携設定` / `振込一覧` / `振込の仕組み` / `ステータス一覧`) | Menu, Banner, Button, Breadcrumb, Tabs |
| **2** | `2.x` | **Tab GMO 連携設定 — Trạng thái `【未連携】`:** Hướng dẫn chưa liên kết, nút `認可する` | Card, Static Guide, Button |
| **3** | `3.x` | **Luồng cấp quyền `【認可フロー】`:** Redirect sang GMO `GET /ganb/api/auth/v1/authorization` → Callback về AS200 kèm `code` + `state` → Gọi `POST /ganb/api/auth/v1/token` | OAuth 2.0 Flow |
| **4** | `4.x` | **Popup `【認可確認ダイアログ】`:** Xác nhận trước khi chuyển sang trang GMO (`キャンセル` / `認可画面へ進む`) | Modal Confirm |
| **5** | `R1` – `R7` | **Popup `【認可結果ダイアログ】` (7 mẫu):** `R1` (Đang xử lý - loader, không đóng được), `R2` (Thành công 200 OK), `R3` (User từ chối `access_denied`), `R4` (Lỗi token/hệ thống), `R5` (`state_mismatch` nội bộ), `R6` (`invalid_grant` / code hết hạn), `R7` (`server_error` phía GMO) | 7 Modal Patterns |
| **6** | `6.1` – `6.8` | **Tab GMO 連携設定 — Trạng thái `【連携済み】`:** Badge trạng thái, Scope (`private:bulk-transfer`, `private:account`), Hạn hiệu lực (`6.5.1`–`6.5.3`), Người thực hiện & thời điểm (`6.6.1`–`6.6.2`), nút `再認可する` (`6.7`) | Status Card, Badge, Button |
| **7** | `7.1` | **Tab GMO 連携設定 — Trạng thái `【有効期限切れ】`:** Alert đỏ báo token hết hạn, không thể tự động khôi phục, yêu cầu bấm `再認可する` | Alert Box |
| **8** | `8.1` – `8.3` | **Tab `振込一覧` — Khu vực KPI:**<br>• `8.1`: Card `出金口座残高（支払可能残高）`, nút `再取得` (ẩn khi chưa liên kết/hết hạn), các trạng thái hiển thị `8.1.5` (đủ / thiếu số dư / lỗi / chưa liên kết)<br>• `8.2`: Card `本日の振込依頼` (Lệnh chuyển hôm nay + link `詳細` khi lỗi)<br>• `8.3`: Card `次回の定期振込` (Kỳ định kỳ ngày 15 tới; chuyển kỳ mới đúng ngày 15) | KPI Cards, Refresh Button, Alerts |
| **9** | `9.1` – `9.20` | **Danh sách theo lô (`振込依頼ごと`):** Bộ lọc (Từ khóa `9.1`, Loại `種別`, Trạng thái `9.3` gồm `全て` + 7 lựa chọn, Khoảng ngày `9.4` — lọc `申請日` chỉ áp cho `早期出金`), nút `検索`/`クリア`, chuyển chế độ xem, bảng lô (`振込依頼ID`, số khoản, tổng tiền, trạng thái, nút `詳細`), phân trang, nút `CSV出力` (`9.20`) | Filter Bar, Table, Pagination, CSV Export |
| **10** | `10.1` – `10.15` | **Chi tiết lô (`振込依頼詳細`):** Nút `振込依頼一覧へ戻る`, nút `最新状態を取得` (`10.3`, chỉ hiện ở `14.8/14.11/14.12/14.14`, cooldown 10 phút), tổng hợp lô (`10.5`), tìm kiếm & lọc trong lô (`10.6`, `10.7`), bảng danh sách khoản (`明細番号`, tên user, tiền trước thuế/thuế/thực trả, link `前回 S{ID}` nếu gửi lại từ `14.9`, cột lỗi `10.15`) | Detail View, Manual Sync Button, Table |
| **11** | `11.x` | **Popup `支払明細書` (Bảng kê thanh toán):** Chỉ mở được cho khoản `14.14 振込完了`. Số bảng kê `PAY-{YYYYMM}-{6 chữ số}` (`11.4.2`), nút `PDF をダウンロード`, nút `×`/`閉じる` | Modal Preview, PDF Download |
| **12** | `12.1` – `12.12` | **Danh sách theo khoản (`明細ごと`):** Xem phẳng từng khoản chuyển của user, link nhảy tới `振込依頼ID`, link `明細番号` mở bảng kê (`14.14`), nút `CSV出力` (`12.2`) | Flat Table, CSV Export |
| **13** | `13.x` | **Tab `振込の仕組み` & Tab `ステータス一覧`:** Trang tài liệu tĩnh giải thích quy trình và bảng đối chiếu 15 trạng thái (`14.1`–`14.15`) | Static Reference Tabs |

### Pass 2 — Quy tắc Phi Giao Diện (Non-UI Rules & CommonSpec)
- **`[0] Screen Access & Lifecycle`:**
  - Chỉ role `マスター` (Master) và `管理者` (Admin) được thấy menu `振込管理` và truy cập `AS200`; role `監視員` (Viewer/Monitor) bị ẩn menu và chặn quyền truy cập.
  - Callback OAuth từ GMO (`?code=...&state=...` hoặc `?error=...`) tự động kích hoạt Popup `R1` → `R2`..`R7`.
- **`[Common] Business Rules`:**
  - Bao gồm **13 Logic nghiệp vụ** (`Logic 1`–`Logic 13`), **27 Screen/App Events** (`E1`–`E27`), **12 Batch Events** (`B1`–`B12`), và **44 Điểm cần chốt** (`#1`–`#44`).
  - Tham chiếu `CommonSpec` (`CMR01`/`CMR23` Paging, `CMR02` Search, `CMR14`/`CMR38` Datepicker, `CMR15` Debounce, `CMR48` Text overflow).
- **`[Empty State]` & `[Error Handling]`:**
  - Không có khoản nào lúc 9:00 → Batch `B2` **không gửi** request lên GMO.
  - Lỗi tạm thời từ GMO (`429`, `500/503/504`, `Timeout`) → tự động retry theo `Logic 13` (đến trước 11:30 với lô `14.3`).
  - Token hết hạn (~30 ngày) hoặc nhận `401` → chuyển trạng thái `有効期限切れ` (`B12`), ẩn nút `再取得` (`8.1.3`).

---

## III. MA TRẬN LOGIC NGHIỆP VỤ CỐT LÕI (TIER 2 BUSINESS LOGIC MATRIX)

| Nhóm Logic | Quy tắc Chi tiết từ Spec | Điểm Trọng tâm cần Kiểm thử |
| :--- | :--- | :--- |
| **1. Tiên quyết & Phân quyền (Precondition & RBAC)** | • **RBAC:** Chỉ `マスター` / `管理者` truy cập được; `監視員` không thấy menu (`E1`, Điểm chốt #9).<br>• **Phạm vi user (Logic 1, #38, #41, #42):** Chuyển cho user (bao gồm cả user thuộc `事務所` đối với GOLD cá nhân có trước khi vào agency); **KHÔNG** chuyển tiền thưởng cho `事務所`; user đã `退会` (xóa TK) nằm ngoài phạm vi chốt `定期振込`.<br>• **OAuth GMO:** Không dùng `refresh_token` (#2); cấp quyền lại bằng `申請者ユーザー` (A) mỗi ~30 ngày; `state` có hiệu lực 10 phút (#31). | • Test phân quyền 3 role (`マスター`, `管理者`, `監視員` — cả menu lẫn direct URL).<br>• Test đủ 7 mẫu dialog kết quả OAuth `R1`–`R7` (đặc biệt `state` hết hạn >10 phút → `R5`).<br>• Test user thuộc Agency (ACTIVE/PENDING) và user đã `退会`. |
| **2. Ràng buộc Dữ liệu & Cận biên (Validation & Boundaries)** | • **Thuế khấu trừ tại nguồn (`源泉徴収税` — Logic 4):** Tính riêng từng `明細`, bỏ phần lẻ dưới 1 yên:<br>&nbsp;&nbsp;- `≤ 1,000,000円`: `振込金額 × 10.21%`<br>&nbsp;&nbsp;- `> 1,000,000円`: `(振込金額 − 1,000,000) × 20.42% + 102,100円`<br>&nbsp;&nbsp;- `支払金額` (gửi GMO & hiện trên App) = `振込金額 − 源泉徴収税`.<br>• **Tách lô (Logic 2, #15):** `> 9,999 明細` trong 1 ngày phải tách thành nhiều `振込依頼` (mỗi lô duyệt riêng).<br>• **Chống gửi trùng (Logic 8):** `Idempotency-Key` giữ 24h cho retry cùng nội dung; nội dung thay đổi (loại khoản lỗi, gửi lại sau `14.9`) phải tạo key mới.<br>• **Cooldown nút `10.3`:** Chỉ bấm được `最新状態を取得` sau khi quá 10 phút kể từ lần lấy trước (`E20`). | • Test cận biên thuế tại `999,999円`, `1,000,000円`, `1,000,001円` và làm tròn xuống (`floor`).<br>• Test ngưỡng tách lô `9,999` vs `10,000` khoản.<br>• Test 1 user có đồng thời cả `早期出金` và `定期振込` vào ngày 15 → tạo **2 `明細` riêng** trong cùng 1 lô (Logic 3).<br>• Test không xét ngày nghỉ T7/CN/lễ (Logic 2, #1). |
| **3. Biến đổi Trạng thái & Tính toán (State Change & DB)** | • **15 Trạng thái (`Bảng 14`):**<br>&nbsp;&nbsp;- *Chưa gửi GMO:* `14.1 送信待ち（定期）`, `14.2 送信待ち（早期出金）`, `14.3 再送待ち`, `14.4 送信エラー（明細）`, `14.5 送信エラー（全体）`, `14.6 送信エラー（認可切れ）`, `14.7 送信エラー（設定）`.<br>&nbsp;&nbsp;- *Đã gửi, chờ duyệt:* `14.8 承認待ち`, `14.9 期限切れ`, `14.10 振込中止`.<br>&nbsp;&nbsp;- *Sau khi duyệt:* `14.11 振込予定`, `14.12 振込予定（残高不足）`, `14.13 振込失敗（当社側）`, `14.14 振込完了`, `14.15 振込失敗（ユーザー側）`.<br>• **Quy tắc Trả GOLD (Logic 9, B10):**<br>&nbsp;&nbsp;- **TRẢ GOLD (7 trạng thái):** `14.4`, `14.5`, `14.6`, `14.7`, `14.10`, `14.13`, `14.15` (`早期出金`: user tự xin lại; `定期振込`: cộng dồn kỳ tháng sau).<br>&nbsp;&nbsp;- **KHÔNG TRẢ GOLD (`14.9 期限切れ`):** Tự động gom gửi lại vào lô `9:00` hôm sau (gắn link `前回 S{ID}`).<br>• **Cảnh báo số dư (Logic 10, #3, #20):** Cảnh báo khi `8.1.1 支払可能残高 < 8.2.5` (hôm nay) HOẶC từ `0:00 ngày 12` (12, 13, 14) khi `支払可能残高 < tổng tiền kỳ định kỳ ngày 15`. | • Kiểm tra chuyển trạng thái 15 status & đồng bộ App (`K9064`, `K9065`, `K9066`).<br>• Đối soát DB: Trừ GOLD ngay khi xin `早期出金` (#40) & lúc chốt `0:00 ngày 1` cho `定期振込` (#39); hoàn GOLD chính xác cho 7 trạng thái lỗi.<br>• Kiểm tra `支払明細書` chỉ phát hành cho `14.14` với mã `PAY-{YYYYMM}-{6 digits}` (#17, #26). |
| **4. Phản hồi Hệ thống & Thông báo (Feedback & Errors)** | • **OAuth Result Dialogs:** `R1` (loader) → `R2` (200 OK) / `R3` (`access_denied`) / `R4` (error khác) / `R5` (`state_mismatch`) / `R6` (`invalid_grant`) / `R7` (`server_error`). Các mẫu lỗi `R3`–`R7` chỉ hiện `認可実施者`/`処理日時` trong dialog, **KHÔNG ghi đè** `6.6.1`/`6.6.2` (#30).<br>• **Retry Policy (Logic 13, B3, B9):** Lỗi `429 (WG_ERR_154)`, `500/503/504`, `Timeout` tự động thử lại; khi bấm `10.3` lỗi thì giữ nguyên timestamp `10.3.1` cũ (#33).<br>• **Polling tự động (Logic 6, B4–B7):** 10 phút sau gửi → mỗi 15 phút (`14.8`) → 8:30 sáng hôm sau → mỗi 30 phút (`14.11`/`14.12`). | • Verify không ghi đè `6.6.1/6.6.2` khi tái cấp quyền thất bại.<br>• Verify giữ nguyên `10.3.1` khi `最新状態を取得` bị lỗi.<br>• Verify hiển thị cột `エラー（GMO 応答）` ở `14.10` (#34) và `明細番号` ở `14.4` (#35). |

---

## IV. DANH MỤC API & PHẠM VI KIỂM THỬ (API SCOPE)

### 1. In-Scope (Backend Admin APIs & Tích hợp GMO)
- **Tích hợp GMO Aozora Net Bank (`https://api.gmo-aozora.com/ganb/api/...`):**
  1. `GET /ganb/api/auth/v1/authorization` — Endpoint cấp quyền OAuth 2.0 (`3.1 ②`)
  2. `POST /ganb/api/auth/v1/token` — Đổi `code` lấy `access_token` (`3.1 ④`)
  3. `GET /ganb/api/corporation/v1/accounts` & `/accounts/balances` — Lấy `accountId` & `支払可能残高` (`8.1`)
  4. `POST /ganb/api/corporation/v1/bulk-transfer/request` — Gửi lệnh `総合振込依頼` (kèm `Idempotency-Key`) (`B2`, `B3`)
  5. `GET /ganb/api/corporation/v1/bulk-transfer/request-result` — Tra kết quả tiếp nhận lệnh (`applyNo`)
  6. `GET /ganb/api/corporation/v1/bulk-transfer/status` — Tra trạng thái xử lý lô & từng khoản (`B4`–`B7`, `E20`)
- **Internal Admin APIs (Hệ thống SurrealDoll cần thiết kế & test):**
  1. API lấy trạng thái liên kết GMO (`未連携` / `連携済み` / `有効期限切れ`, hạn token, người thực hiện) (`E3`)
  2. API khởi tạo OAuth (`generate state` 10 phút) & xử lý OAuth callback (`E8`, `E9`)
  3. API lấy số dư tài khoản xuất tiền & tính cờ cảnh báo thiếu số dư (`E4`, `E11`)
  4. API lấy KPI `本日の振込依頼` (`8.2`) & `次回の定期振込` (`8.3`) (`E4`)
  5. API danh sách / tìm kiếm / phân trang theo lô (`振込依頼ごと`) & theo khoản (`明細ごと`) (`E13`–`E16`)
  6. API chi tiết lô (`振込依頼詳細`) & nút `最新状態を取得` (có kiểm tra cooldown 10 phút) (`E18`, `E20`, `E21`)
  7. API xuất CSV (`振込依頼ごと` / `明細ごと`) (`E17`)
  8. API xem & tải PDF `支払明細書` (`E24`, `E25`)

### 2. Out-of-Scope
- Thao tác duyệt (`承認`) hoặc hủy (`取消`) lệnh trực tiếp trên giao diện Web/App của GMO Aozora Net Bank (do khách hàng `承認者ユーザー` vận hành).
- API chuyển thưởng cho `事務所` (Agency) — nằm ngoài phạm vi `AS200` (Logic 1).

---

## V. BẢNG CÂU HỎI LÀM RÕ (Q&A CLARIFICATION — OPTION A / OPTION B)

Dù Spec `AS200` đã chốt rất chi tiết 44 điểm nghiệp vụ, vẫn còn một số điểm kỹ thuật / biên UI cần xác nhận để chuẩn hóa khi viết Test Case UI & API:

| No. | Control / Logic `[No. Spec]` | Vấn đề chưa rõ trong Spec | Câu hỏi làm rõ | Phương án đề xuất | Giả định tạm thời khi viết TC | Trạng thái |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: |
| `Q1` | `[E1] RBAC Direct URL` | Spec nêu `監視員` không thấy menu `振込管理`, nhưng chưa ghi rõ hành vi nếu `監視員` gõ trực tiếp URL màn `AS200` hoặc gọi thẳng API `AS200`. | Khi `監視員` truy cập trực tiếp URL `/payout` (AS200) thì hệ thống xử lý thế nào? | **Option A:** Chặn bằng HTTP `403 Forbidden` và redirect về trang chủ/trang báo lỗi quyền.<br>**Option B:** Vẫn mở màn hình nhưng ẩn toàn bộ nút thao tác (Read-only). | Tạm giả định theo **Option A** (Chặn `403` cả API lẫn Route). | `Pending` |
| `Q2` | `[9.1 / 10.6] Ô tìm kiếm` | Đã thống nhất tìm theo `ユーザー名` / ID (#21), nhưng chưa nêu rõ `maxlength`, cắt khoảng trắng đầu/cuối (`trim`), và phân biệt hoa/thường / full-width vs half-width. | Ô tìm kiếm `9.1` và `10.6` có áp dụng `trim` khoảng trắng, giới hạn ký tự và tìm kiếm không phân biệt hoa/thường (`case-insensitive`) theo `CommonSpec CMR02` không? | **Option A:** Áp dụng chuẩn `CMR02` (max 255 ký tự, trim 2 đầu, partial match, case-insensitive).<br>**Option B:** Exact match, không trim. | Tạm giả định theo **Option A** (Chuẩn `CommonSpec CMR02`). | `Pending` |
| `Q3` | `[9.20 / 12.2] CSV Export` | Đã chốt xuất CSV cho `振込依頼ごと` và `明細ごと` để nộp `税理士` (#10), nhưng chưa rõ encoding (UTF-8 with BOM hay Shift-JIS), quy tắc đặt tên file và giới hạn số dòng tối đa. | File CSV xuất từ `9.20` và `12.2` dùng encoding nào để mở không lỗi font tiếng Nhật trên Excel, và có áp dụng bộ lọc hiện tại khi xuất không? | **Option A:** UTF-8 with BOM, xuất theo đúng kết quả bộ lọc hiện tại (không chỉ trang hiện tại).<br>**Option B:** Shift-JIS, luôn xuất toàn bộ dữ liệu bỏ qua bộ lọc. | Tạm giả định theo **Option A** (UTF-8 with BOM, xuất toàn bộ bản ghi khớp bộ lọc hiện tại). | `Pending` |
| `Q4` | `[6.7 / E6] Concurrency OAuth` | Trường hợp 2 Admin (`マスター`/`管理者`) cùng mở `AS200` và thực hiện `再認可する` gần như đồng thời chưa được mô tả. | Nếu Admin A và Admin B cùng thực hiện `再認可する` cùng lúc, token nào sẽ được lưu? | **Option A:** Last-write-wins (lần đổi token 200 OK sau cùng ghi đè `access_token`, `6.5.1`, `6.6.1/6.6.2`).<br>**Option B:** Khóa optimistic lock, báo lỗi cho người thao tác sau. | Tạm giả định theo **Option A** (Last-write-wins, mỗi phiên có `state` độc lập). | `Pending` |
| `Q5` | `[11.x / E25] PDF 支払明細書` | Đã chốt mã số bảng kê `PAY-{YYYYMM}-{6 digits}` (#26), nhưng chưa ghi rõ định dạng tên file PDF khi tải về (`E25`). | Tên file PDF tải về khi bấm `PDF をダウンロード` theo định dạng nào? | **Option A:** `{明細書番号}.pdf` (VD: `PAY-202612-000001.pdf`).<br>**Option B:** `支払明細書_{user_id}_{YYYYMM}.pdf`. | Tạm giả định theo **Option A** (`PAY-{YYYYMM}-{6 digits}.pdf`). | `Pending` |

---

## VI. CHECKLIST NGHIỆM THU TRỤ CỘT 1 (ACCEPTANCE GATES)

- [x] Đã nạp 100% dữ liệu Spec trực tuyến từ Google Sheet `AS200` (380 dòng, lưu cục bộ tại `test_specs/AS200_online.json`).
- [x] Đã phủ 100% 13 khu vực UI Controls có `[No.]`, Bảng 14 (15 trạng thái), 27 Screen/App Events (`E1`–`E27`), 12 Batch Events (`B1`–`B12`).
- [x] Đã phủ đầy đủ 13 Logic nghiệp vụ ngầm định, 44 Điểm cần chốt, phân quyền RBAC và liên kết chéo App (`K9064`/`K9065`/`K9066`).
- [x] Đã bóc tách danh mục API In-Scope (6 GMO APIs + 8 Internal Admin APIs) vs Out-of-Scope.
- [x] Đã lập bảng Q&A 5 câu hỏi (`Q1`–`Q5`) đầy đủ Option A / Option B và Giả định tạm thời.
