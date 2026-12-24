# PHÂN TÍCH ĐẶC TẢ & Q&A LÀM RÕ — MÀN HÌNH AS200

> **Mã màn hình:** `AS200`
> **Tên màn hình:** `AS200_振込管理` (Payout Management / Quản lý chuyển tiền thưởng) *(Cổng Admin)*
> **Nguồn đặc tả:** Google Sheet Spec Tổng (`1pxox5GcjOXwKadMnzOa765ptG2huPJSxCiWsrH0_h7Y`, tab `AS200`, gid `599387382`, 306 dòng) & bản lưu cục bộ [AS200_online.json](../test_specs/AS200_online.json)
> **Người tạo Spec:** Uyên (`December-8`, nhiều điểm cập nhật chốt đến `09/12`)
> **Tài liệu API GMO tham chiếu:**
> - `[法人口座編]` オープンAPI仕様書 法人口座編 v1.20.1 (74 trang, `api-spec-corporate.pdf`)
> - `[認可編]` オープンAPI仕様書 認可編（OAuth2.0） v1.20.0 (9 trang, `auth-OAuth.pdf`)
> - Thư mục tài liệu: https://drive.google.com/drive/folders/1As3EPK8pyVqmDxKvwicdirBKQHYBPGSX
> **Áp dụng quy chuẩn:** `Universal_Rules/01_core_spec_analysis_rule.md`

---

## 1. TỔNG QUAN MÀN HÌNH, LUỒNG NGHIỆP VỤ & LIÊN KẾT CHÉO

### 1.1. Mục đích & Phạm vi cốt lõi
- **Mục đích:** Màn hình dành cho Admin theo dõi toàn bộ tình trạng chuyển tiền thưởng (**`早期出金`** — rút sớm & **`定期振込`** — chuyển định kỳ) qua **GMOあおぞらネット銀行 (総合振込 — chuyển khoản tổng hợp)**, cấp quyền OAuth 2.0 cho hệ thống gọi API GMO, giám sát số dư tài khoản xuất tiền (`支払可能残高`) kèm cảnh báo thiếu tiền, tra cứu từng lệnh/từng user, xem bảng kê thanh toán (`支払明細書`) và xuất CSV cho kế toán thuế (`税理士`).
- **Phạm vi đối tượng (Scope):**
  - **CHỈ áp dụng cho `ユーザー` (user tự do, không thuộc `事務所` / agency).**
  - Tiền thưởng cho **`事務所` (agency) KHÔNG thuộc phạm vi chuyển tự động** ở màn hình này.
- **Đặc tính thao tác:** Màn hình **KHÔNG duyệt / KHÔNG huỷ lệnh** (việc duyệt `承認` do `承認者ユーザー (B)` thực hiện trực tiếp trên web/app GMO trước `11:59`). Các thao tác duy nhất trên màn gồm: `認可する／再認可する`, `再取得` (số dư), `最新状態を取得` (trạng thái lệnh), `CSV出力`, `PDFをダウンロード` (`支払明細書`).
- **Cấu trúc 4 Tab:**
  1. `GMO 連携設定` (Thiết lập liên kết GMO — OAuth 2.0)
  2. `振込一覧` *(Mặc định)* (Số dư TK xuất + 2 KPI Cards + Danh sách theo `振込依頼ごと` / `明細ごと` + Chi tiết lệnh + Popup `支払明細書`)
  3. `振込の仕組み` (Sơ đồ lịch 1 tháng tĩnh giải thích cơ chế chuyển tiền)
  4. `ステータス一覧` (Bảng định nghĩa 15 trạng thái `14.1〜14.15` & mapping GMO ↔ Admin ↔ App)

### 1.2. Tóm tắt 12 Quy tắc Nghiệp vụ Cốt lõi (Mục 3 trong Spec)
| No. | Chủ đề | Quy tắc cốt lõi |
| :---: | :--- | :--- |
| **1** | **Phạm vi** | Chỉ chuyển cho user tự do (không thuộc `事務所`). |
| **2** | **Gửi `早期出金` (Rút sớm)** | **9:00 mỗi ngày** (kể cả T7/CN/lễ): gom mọi yêu cầu từ `9:00 hôm trước 〜 9:00 hôm nay` (+ phần `期限切れ` lần trước) thành 1 `振込依頼` (`総合振込`), mỗi yêu cầu = 1 `明細`. `振込指定日` = ngày gửi. Không có yêu cầu → không gửi. **> 9,999 明細** → tách nhiều lệnh (`S{YYYYMMDD}`, `S{YYYYMMDD}-2`, ...). |
| **3** | **Gửi `定期振込` (Định kỳ)** | • **Ngày 1〜14 (TH1):** `0:00 ngày 1` chốt GOLD đến cuối tháng trước (chưa gửi GMO). Card `8.3` hiện kỳ ngày 15 tháng này. Từ **3 ngày trước ngày 15** (từ ngày 12) bắt đầu xét cảnh báo thiếu số dư (Logic 10-②).<br>• **Ngày 15 (TH2):** `9:00` gửi gộp `定期振込` + `早期出金` cùng ngày vào **1 lệnh chung** (`transferDateHolidayCode = 1` = `翌営業日` gửi tường minh). 1 user có cả 2 loại → **2 `明細` riêng, tính thuế riêng**.<br>• **Ngày 16〜cuối tháng (TH3):** Card `8.3` chuyển sang kỳ ngày 15 tháng sau, các số liệu `8.3.4〜8.3.7` hiện `—`, `8.3.8` hiện `…金額確定予定` (không hiện số dự kiến). `定期振込` bị `期限切れ` → vào lệnh `9:00 ngày 16`; bị lỗi khác → trả GOLD gộp vào kỳ tháng sau. |
| **4** | **`源泉徴収税` (Thuế khấu trừ)** | Tính **riêng từng `明細`** (bỏ phần lẻ dưới 1 yên — floor):<br>• `≤ 1,000,000円`: `振込金額 × 10.21%`<br>• `> 1,000,000円`: `(振込金額 − 1,000,000) × 20.42% + 102,100円`<br>• **`支払金額` (thực trả gửi GMO)** = `振込金額 − 源泉徴収税`. Phí `総合振込` công ty chịu 100% (`振込手数料 ¥0`). |
| **5** | **Duyệt phía GMO** | Tài khoản API = `申請者ユーザー (A)` (có `振込申請`, không có `自動承認権限`). Gửi xong lệnh ở `申請中`. `承認者ユーザー (B)` duyệt trên web/app GMO trước `11:59` (quy định vận hành; hệ thống không tự đánh `期限切れ` lúc `11:59`). |
| **6** | **Theo dõi kết quả** | Batch gọi `総合振込依頼結果照会` đến khi `resultCode = 1 (完了)`, sau đó gọi `総合振込状況照会`. Chi tiết từng `明細` (`detailInfoResult = true`) chỉ có sau **~10 phút**. Tần suất phải nằm trong giới hạn request của GMO. |
| **7** | **`期限切れ` → Gửi lại** | Quá ngày `振込指定日` chưa duyệt → GMO trả `期限切れ` → **trường hợp DUY NHẤT** tự gom vào lệnh `9:00 hôm sau`. Không trả GOLD, App giữ `処理中`. Bắt buộc chỉ gửi lại khi GMO đã xác nhận `期限切れ`. Lệnh gửi lại lấy thông tin TK ngân hàng **mới nhất** của user. |
| **8** | **Chống chuyển trùng (`Idempotency-Key`)** | Mỗi nội dung lệnh = 1 UUID v4 `Idempotency-Key`. Retry cùng nội dung (timeout, 5xx, 429) → **dùng lại key cũ** trong 24h. Nội dung đổi (loại `明細` lỗi 14.4, lệnh mới sau `期限切れ`) → **tạo key mới**. Gặp timeout → **bắt buộc tra trạng thái trước khi gửi lại**. |
| **9** | **Trả GOLD** | Trả GOLD & **KHÔNG tự gửi lại** với: `送信エラー` (`14.4`, `14.5`, `14.6`, `14.7`), `振込中止` (`14.10`), `振込失敗` (`14.13`, `14.15`). `早期出金` → user xin lại ở `K9065`; `定期振込` → cộng vào kỳ tháng sau. Không trả GOLD khi `期限切れ` (`14.9`) và `残高不足` (`14.12`). |
| **10** | **Số dư TK xuất (`支払可能残高`)** | Gọi `GET /accounts/balances` khi mở tab `振込一覧` hoặc bấm `再取得` (`8.1.3`), **không polling**. Cảnh báo cam 「残高が不足する可能性があります」 (chỉ trên màn, không gửi mail/Slack) khi:<br>① `支払可能残高 < 8.2.5` (lệnh hôm nay chưa gửi GMO hoặc đang `承認待ち`)<br>② `支払可能残高 < 8.3.5` (trong vòng 3 ngày trước ngày 15, tức từ ngày 12〜14). |
| **11** | **Đồng bộ Admin ↔ App** | Mọi trạng thái trên App `K9064` (`振込履歴`), `K9065` (xin rút GOLD), `K9066` (`支払履歴` / PDF `支払明細書`) đều tham chiếu 1 nguồn duy nhất từ Bảng `14.1〜14.15`. Số tiền trên App = `支払金額` (sau thuế). Nếu `振込完了` sau đó bị `資金返却` (hoàn tiền) → đổi sang `14.15`, trả GOLD, `K9064` đổi sang `振込失敗` và dòng đó biến mất khỏi `K9066`. |
| **12** | **API GMO sử dụng** | Base URL `https://api.gmo-aozora.com/ganb/api/corporation/v1`, header `x-access-token`. Dùng 2 scope: `private:account` và `private:bulk-transfer`. **Không dùng** `refresh_token` (hết hạn ~30 ngày phải `再認可` thủ công) và **không dùng** `POST /bulktransfer/transferfee`. |

### 1.3. Bản đồ Liên kết Chéo (Cross-Screen & Cross-Role)
| Hướng liên kết | Màn hình / Hệ thống | Cơ chế tương tác |
| :--- | :--- | :--- |
| **Inbound (Sidebar Admin)** | Menu `売上管理` → `振込管理` (`1.1`) | Chỉ hiện với `マスター` và `管理者`. `監視員` không thấy menu và bị chặn truy cập. Mở mặc định tab `振込一覧`. |
| **Inbound (OAuth Callback)** | GMO Aozora OAuth (`redirect_uri`) | Prod: `https://admin.surrealdolls.com/transfers/gmo-settings`<br>STG/Dev: `https://admin-stg.surrealdolls.com/transfers/gmo-settings`<br>Redirect kèm `code` + `state` (hoặc `error`) → hiển thị `認可結果ダイアログ` (`R1〜R7`). |
| **Outbound (User Detail)** | `AE200` (`利用者詳細`) | Click tên user ở cột `ユーザー` (`10.11` / `12.7`) → mở `AE200` ở **tab mới**. |
| **Cross-System (App User)** | `K9064` (`振込履歴`), `K9065` (Xin rút GOLD), `K9066` (`支払履歴` / `支払明細書`) | User gửi `早期出金` ở `K9065` (trừ GOLD ngay) → gom vào `AS200`. Trạng thái lệnh/明細 ở `AS200` đồng bộ 1:1 sang `K9064` & `K9066`. Popup `支払明細書` (`11`) dùng chung dữ liệu/mẫu PDF với `K9066`. |
| **Cross-System (External)** | GMO Aozora Net Bank (Web/App & Open API) | Hệ thống tự động gửi `総合振込` lúc 9:00; `承認者ユーザー (B)` duyệt trên web/app GMO; hệ thống polling & admin bấm `最新状態を取得` để cập nhật trạng thái. |

---

## 2. PASS 1 — DANH MỤC ĐẦY ĐỦ UI CONTROLS CÓ `[No.]` (239 MỤC + BẢNG 14)

### 2.1. Phần chung trên cùng màn hình (`1.1〜1.7`)
| No. | Value JP | Type | Chi tiết hành vi & Quy tắc |
| :---: | :--- | :--- | :--- |
| `1.1` | `振込管理` *(Sidebar)* | menu | Thuộc nhóm `売上管理`. Chỉ hiện với `マスター` / `管理者`; `監視員` ẩn & chặn truy cập. Mặc định mở tab `振込一覧`. |
| `1.2` | `GMO 連携の有効期限まで残り {N} 日です（{YYYY}年{M}月{D}日 {HH}:{MM} まで）` | banner (label) | Banner cảnh báo hiện trên **mọi tab** khi `6.3 = 連携済み` (ẩn khi `未連携` / `有効期限切れ`). `{N}` làm tròn lên theo ngày. *(Xem Q1 về ngưỡng số ngày hiển thị banner).* |
| `1.3` | `期限を過ぎると振込処理（毎日 9:00 の送信）が実行できなくなります。期限までに「再認可する」…` | label (static) | Nội dung giải thích nằm trong banner `1.2`. |
| `1.4` | `再認可する` | button | Bấm → chuyển sang tab `GMO 連携設定` (`2〜7`) để thao tác cấp quyền lại. |
| `1.5` | `ホーム › 売上管理 › 振込管理` | breadcrumb | Breadcrumb điều hướng. |
| `1.6` | `振込管理` | label (`h1`) | Tiêu đề màn hình. |
| `1.7` | `GMO 連携設定 / 振込一覧 / 振込の仕組み / ステータス一覧` | tab | 4 tab theo thứ tự. Mặc định mở `振込一覧`. |

### 2.2. Tab `GMO 連携設定` (`2.x`, `3.1`, `4.x`, `5.1`, `R1〜R7`, `6.x`, `7.1`)
| No. | Value JP | Type | Chi tiết hành vi & Quy tắc |
| :---: | :--- | :--- | :--- |
| `2.1〜2.3` | `連携ステータス` / `GMOあおぞらネット銀行 — 振込API` / `未連携` | label / badge | Trạng thái **chưa liên kết** (badge xám). |
| `2.4〜2.5` | `銀行との連携が行われていません` / Hướng dẫn `申請者ユーザー（A）` | label (static) | Thông báo chưa liên kết & hướng dẫn đăng nhập GMO bằng user A. |
| `2.6` | `認可する` | button | Bấm → chạy `【認可フロー (3)】`. Thành công → chuyển sang bố cục `連携済み (6)`. |
| `2.7〜2.7.4` | `連携の仕組み（ビジネスID）` (Thẻ A, Thẻ B, 5 bước chuẩn bị) | label / list (static) | Card tĩnh giải thích cơ chế 2 user A (API) & B (duyệt). Hiện giống hệt ở cả 3 trạng thái (`2` / `6` / `7`). |
| `3.1` | `【認可フロー】` | flow | ① Bấm `認可する`/`再認可する` → mở `認可確認ダイアログ (4)`. ② Bấm `認可画面へ進む` → redirect cùng tab sang `GET /ganb/api/auth/v1/authorization` (`client_id`, `redirect_uri`, `response_type=code`, `scope`, `state`). ③ User A đăng nhập & chọn `許可`/`許可しない`. ④ GMO redirect về kèm `code`+`state` (hoặc `error`) → kiểm tra `state` → gọi `POST /ganb/api/auth/v1/token` (client_secret_basic) → hiện `認可結果ダイアログ (5: R1〜R7)`. |
| `4.1〜4.4` | `銀行の認可画面に移動します` / Text hướng dẫn / `キャンセル` / `認可画面へ進む` | modal | Dialog xác nhận trước khi sang GMO. `キャンセル` đóng dialog; `認可画面へ進む` chuyển cùng tab sang GMO. |
| `5.1` | `【認可結果ダイアログ】` `{タイトル}` | modal | Quy tắc chung khối chi tiết `R3〜R7`: `認可実施者` = email admin bấm nút, `処理日時` = thời điểm nhận lỗi, `エラーコード` = giá trị `error` GMO trả (`R5` = `state_mismatch`). **Không lưu đè** vào `6.6.1`/`6.6.2` *(đề xuất, chờ chốt — xem Q2)*. |
| `R1 (R1.1〜1.2)` | `処理中です` | pattern (loading) | Hiện khi redirect về có `code` + `state` hợp lệ, đang gọi Token Endpoint. Tự chuyển sang `R2` / `R4` / `R6` / `R7`. |
| `R2 (R2.1〜2.4)` | `連携が完了しました` (`✓` xanh) / `閉じる` | pattern (success) | Token endpoint trả `200 OK`. Cập nhật trạng thái → `連携済み (6)`, lưu `6.5.1`/`6.5.2` & `6.6.1`/`6.6.2`. Không có dòng `エラーコード`. |
| `R3 (R3.1〜3.5)` | `認可がキャンセルされました` (`⊘` cam) / `閉じる`・`もう一度認可する` | pattern (`access_denied`) | User chọn 「許可しない」 trên GMO. Giữ nguyên trạng thái liên kết cũ. |
| `R4 (R4.1〜4.5)` | `権限が不足しています` (`🔒` đỏ) / `閉じる` | pattern (`invalid_scope`) | Lỗi cấu hình scope phía GMO/App. Chỉ có nút `閉じる` (không có nút thử lại). |
| `R5 (R5.1〜5.5)` | `セキュリティ検証に失敗しました` (`⚠` đỏ) / `閉じる`・`もう一度認可する` | pattern (`state_mismatch`) | `state` không khớp hoặc hết hạn *(thời hạn state chưa chốt, đề xuất 10 phút — xem Q3)*. |
| `R6 (R6.1〜6.5)` | `トークンの発行に失敗しました` (`ⓘ` đỏ) / `閉じる`・`もう一度認可する` | pattern (`invalid_grant`) | Authorization `code` hết hạn hoặc dùng lại (Back/Reload trình duyệt). |
| `R7 (R7.1〜7.5)` | `銀行側でエラーが発生しました` (phích cắm đỏ) / `閉じる`・`もう一度認可する` | pattern (`server_error`) | Lỗi hệ thống phía GMO (5xx / `server_error`). |
| `6.1〜6.3` | `連携ステータス` / Badge `連携済み` (xanh) / `未連携` (xám) / `有効期限切れ` (xám đậm) | label / badge | `有効期限切れ` khi quá hạn hoặc gọi API GMO nhận HTTP `401`. |
| `6.4〜6.4.3` | `許可された権限`: `総合振込 private:bulk-transfer`, `口座情報の照会 private:account` | label (static) | Chỉ hiển thị tĩnh. Khi `有効期限切れ` hiện thêm cảnh báo `6.4.3` (token đã hết hiệu lực, các quyền trên không dùng được). |
| `6.5〜6.5.3` | `有効期限`: `{YYYY}年{M}月{D}日 {HH}:{MM} まで有効` (hoặc `に失効`) / `残り {N}日` (hoặc `期限切れ`) | label | `有効期限 = thời điểm 認可 + expires_in`. `N` làm tròn lên theo ngày (VD còn 2 giờ → `残り 1日`). Kèm ghi chú `自動では延長されません…` (`6.5.3`). |
| `6.6〜6.6.2` | `認可実施者`: `{メールアドレス}` / `管理画面のログインアカウント・{YYYY}年{M}月{D}日 {HH}:{MM} に認可操作` | label | Lưu email admin & thời điểm thực hiện `認可` thành công gần nhất. |
| `6.7〜6.8` | `再認可する` / Card `連携の仕組み（ビジネスID）` | button / static | Hiện ở cả `連携済み (6)` và `有効期限切れ (7)`. Bấm `6.7` chạy lại `【認可フロー (3)】`. |
| `7.1` | `アクセストークンの有効期限が切れています。現在、振込処理は実行できません。…` | alert (static) | Banner đỏ trên cùng tab `GMO 連携設定` khi ở trạng thái `有効期限切れ`. |

### 2.3. Tab `振込一覧` — Khu vực KPI: Số dư TK xuất & 2 Card Lệnh chuyển (`8.1〜8.3`)
| No. | Value JP | Type | Chi tiết hành vi & Quy tắc |
| :---: | :--- | :--- | :--- |
| `8.1.1〜8.1.4` | `出金口座残高（支払可能残高） ¥{金額}` / `基準日時：{YYYY}/{MM}/{DD} {HH}:{MM}（GMO 取得）` / `再取得` / Message so sánh | card | Lấy từ `GET /accounts/balances` (`withdrawableAmount`, `baseDate`+`baseTime`) khi mở tab hoặc bấm `再取得` (`8.1.3` → toast `GMO から残高を取得しました`). Không polling. |
| `8.1.5.1〜8.1.5.4` | **4 trạng thái hiển thị Card số dư:**<br>① **Đủ số dư** (`8.1.5.1`, nền xanh, hiện `再取得`)<br>② **Có thể thiếu** (`8.1.5.2`, nền cam, hiện `再取得`, ghi chú chưa gồm phí, duyệt khi thiếu thành `振込予定（残高不足）`)<br>③ **Lỗi lấy số dư** (`8.1.5.3`, hiện `—` / `取得できませんでした`, hiện `再取得`)<br>④ **Chưa liên kết / Hết hạn** (`8.1.5.4`, hiện `—` / `GMO と連携していません`, **ẩn `再取得`**, hiện link `GMO 連携設定` chuyển sang tab 1) | state | Điều kiện cảnh báo cam ② tuân thủ Logic 10 (so với `8.2.5` hoặc `8.3.5` trong 3 ngày trước ngày 15). |
| `8.2.1〜8.2.9` | **Card `本日の振込依頼` (Trái):** Ngày hôm nay (`8.2.1`), Tiêu đề + Trạng thái gửi (`8.2.2.1〜8.2.2.6`), Hướng dẫn duyệt trước `11:59` (`8.2.3`), `件数 {n} 件` (`8.2.4`), `支払金額合計 ¥{金額}` (`8.2.5`), `振込金額 ¥{金額}` (`8.2.6`), `源泉徴収税 -¥{金額}` (`8.2.7`), `受付：{M}/{D} 9:00〜{M}/{D} 9:00` (`8.2.8`), `・うち再送 {n} 件` (`8.2.9`) | card | Dòng trạng thái gửi hiển thị 1 trong 4 dạng:<br>• Trước 9:00: `9:00 に GMO へ送信` (`8.2.2.2`)<br>• Gửi OK (có `applyNo`): `9:00 に GMO へ送信済み` (`8.2.2.3`)<br>• `14.3 再送待ち`: chữ đỏ `GMO への送信に失敗しました。自動で再送します` (`8.2.2.4`) + link `詳細` (`8.2.2.6`)<br>• `14.5/14.6/14.7`: chữ đỏ `GMO への送信に失敗しました` (`8.2.2.5`) + link `詳細` (`8.2.2.6`).<br>`14.4` (lỗi từng `明細`) phần còn lại gửi OK → vẫn hiện `送信済み`. |
| `8.3.1〜8.3.8` | **Card `次回の定期振込` (Phải):** `次回の定期振込日` (ngày 15 gần nhất, `8.3.1`), `{M}/{D} 9:00 に GMO へ送信` (`8.3.2`), Hướng dẫn `11:59` (`8.3.3`), `件数` (`8.3.4`), `支払金額合計` (`8.3.5`), `振込金額` (`8.3.6`), `源泉徴収税` (`8.3.7`), `対象：{M}/{D} までの GOLD（…）` (`8.3.8`) | card | • **Ngày 1〜14:** hiện số đã chốt (`{M}/1 金額確定済み`).<br>• **Ngày 15:** gộp vào Card `8.2`.<br>• **Ngày 16〜cuối tháng:** chuyển sang ngày 15 tháng sau; `8.3.4〜8.3.7` = `—`; `8.3.8` = `対象：{M}/{D} までの GOLD（{M}/1 0:00 金額確定予定）` (không hiện số dự kiến). |

### 2.4. Tab `振込一覧` — Bộ lọc & Bảng `振込依頼ごと` (`9.1〜9.20`)
| No. | Value JP | Type | Chi tiết hành vi & Quy tắc |
| :---: | :--- | :--- | :--- |
| `9.1` | Ô tìm kiếm từ khoá | textbox | Tìm đồng thời 4 loại (OR giữa 4 loại, AND với `9.2〜9.4`): ① `振込依頼ID` (khớp 1 phần, không phân biệt hoa/thường), ② `受付番号` (khớp 1 phần, chỉ xét khi toàn số), ③ `ユーザー名` (khớp 1 phần), ④ `ユーザーID` (khớp phần đầu). **Auto-switch view:** khớp ID/受付番号 → `振込依頼ごと (9)`; khớp User → `明細ごと (12)` kèm nhãn tên+ID user hoặc `該当ユーザー n 名`. |
| `9.2` | `種別` (`全ての種別` / `早期出金` / `定期振込`) | dropdown | Mặc định `全ての種別`. |
| `9.3` | `ステータス` | dropdown | Lọc theo trạng thái lệnh. Prototype hiện có 7 lựa chọn *(chưa có `14.9 期限切れ` và `14.10 振込中止` — xem Q4 / Điểm cần chốt 14)*. |
| `9.4` | `期間（申請日／振込指定日）` + 2 ô ngày + 5 nút nhanh (`今日`/`昨日`/`今週`/`今月`/`先月`) | dropdown + date range + buttons | Mặc định `申請日` *(chú ý: `定期振込` không có `申請日` nên sẽ không ra khi lọc theo `申請日`)*. Tính cả 2 đầu, cho nhập 1 đầu. Bấm lại nút nhanh đang chọn → bỏ chọn & xoá khoảng ngày. |
| `9.5` | `検索` / `クリア` | button | Dùng chung điều kiện lọc giữa 2 chế độ xem `9` và `12`. |
| `9.6` | `振込依頼ごと` / `明細ごと` | toggle | Mặc định `振込依頼ごと`. |
| `9.7〜9.17` | Các cột bảng `振込依頼ごと`: `振込依頼` (`S{YYYYMMDD}` hoặc `-2/-3` khi >9,999 明細, `9.7`), `進捗` (thanh 5 bước `集計 → GMO送信 → 承認 → 振込 → 完了`, `9.8`), `種別` (`9.9`), `集計日時` (`9.10`), `GMO 送信日時` (`9.11`), `振込指定日` (`9.12`), `受付番号` (`未送信` / `—（受付なし）` / `{applyNo}`, `9.13`), `件数` (`9.14`), `金額` (`振込金額`, `源泉徴収税`, `支払金額`, `9.15.1〜9.15.3`), `明細エラー` (chữ đỏ hoặc `—`, `9.16`), `詳細` (link mở `10`, `9.17`) | table | `集計日時` / `GMO 送信日時` chưa diễn ra có hậu tố `（予定）`. 3 cột tiền đơn vị `円`, có dấu phẩy, không có `¥`; `源泉徴収税` số âm; `支払金額` chữ đậm. |
| `9.18〜9.19` | `振込依頼 全 N 件中 a〜b 件を表示` / Pager | label / pager | `10 dòng / trang`, lệnh mới nhất lên đầu. 0 bản ghi → thông báo không có dữ liệu. |
| `9.20` | `CSV出力` | button | Xuất **toàn bộ các trang** theo điều kiện lọc hiện tại và chế độ xem hiện tại (`振込依頼ごと` / `明細ごと`) để nộp `税理士`. *(Xem Q7 về encoding UTF-8 BOM, tên file & cột CSV).* |

### 2.5. Chi tiết lệnh chuyển `振込依頼詳細` (`10.1〜10.15`) & Popup `支払明細書` (`11.1〜11.6`)
| No. | Value JP | Type | Chi tiết hành vi & Quy tắc |
| :---: | :--- | :--- | :--- |
| `10.1〜10.2.2` | `振込依頼一覧へ戻る` / `{振込依頼ID}` / Tag `早期出金`・`定期振込` | link / label / tag | Quay về `9` **giữ nguyên điều kiện lọc**. Lệnh ngày 15 hiện cả 2 tag. |
| `10.3` & `10.3.1` | `最新状態を取得` / `未取得` hoặc `最終取得 {YYYY}/{MM}/{DD} {HH}:{MM}` | button / label | **Chỉ hiện** khi lệnh đã gửi GMO (có `受付番号`: `14.8〜14.15`); ẩn khi `14.1〜14.7`. Gọi `GET /bulktransfer/status` (`queryKeyClass=1`, `detailInfoNecessity=true`).<br>• Khoá nút **1 phút / lệnh** (server cùng chặn — *đề xuất, xem Q5*).<br>• **10 phút đầu** sau khi gửi GMO: `detailInfoResult = false`, chưa có chi tiết `明細`.<br>• Gặp lỗi GMO / timeout / HTTP 429 (`WG_ERR_154`) → giữ nguyên `10.3.1` cũ *(đề xuất)*; lưu `10.3.1` vào DB theo lệnh để admin khác mở vẫn thấy *(đề xuất — xem Q6)*. |
| `10.4` & `10.5.1〜10.5.8` | Thanh tiến trình `進捗` (`10.4`) & Khối tóm tắt: `支払金額合計`, `件数` (`明細エラー {m} 件は除外` màu đỏ nếu có), `振込金額`, `源泉徴収税`, `集計日時`, `GMO 送信日時`, `振込指定日`, `受付番号` | progress / summary | Khớp với dữ liệu bảng `9`. Không tính các `明細` bị loại vào tổng. |
| `10.6〜10.7` | `キーワード検索` (`ユーザー名` khớp 1 phần / `ユーザーID` **khớp chính xác**) & `ステータス` (`全てのステータス` / `正常` / `エラー・失敗のみ`) | textbox / dropdown | **Lọc tức thì (live filter)** không cần nút `検索`, reset về trang 1, kết hợp AND. Quay lại `9` rồi mở lại → reset về mặc định. 0 kết quả → `該当するデータがありません。`. |
| `10.8〜10.15` | Bảng chi tiết `明細`: `ステータス` (`10.8.1` badge, `10.8.2` `↻ {n}回目`, `10.8.3` lý do/link `→ S{ID} で再送`, `10.8.4` tag `GOLD 返却済み`), `早期出金 申請日時` (`定期振込` = `—`, `10.9`), `種別` (`10.10`), `ユーザー` (link mở `AE200` tab mới, `10.11`), `金額` (`10.12.1〜10.12.3`, `明細` bị loại gạch ngang + tooltip `振込対象外（合計から除外）`), `振込先` (ngân hàng · chi nhánh · 3 số cuối TK snapshot lúc gửi GMO, `10.13`), `明細番号 (itemId)` (đánh từ 1 liên tiếp; `14.14` là link mở popup `11`; bị loại thêm `（除外）`, `10.14`), `エラー（GMO 応答）` (`10.15`) | table | Ghi chú quan trọng: `10.13 振込先` hiển thị **snapshot TK tại thời điểm gửi GMO** (user đổi TK sau khi gửi không làm đổi cột này). |
| `11.1〜11.6` | **Popup `支払明細書`** (mở từ `10.14` / `12.11` khi `14.14 振込完了`): Tiêu đề + ghi chú giống app `K9066` (`11.1〜11.2`), nút `×` (`11.3`), Nội dung (`11.4.1〜11.4.15`: `明細書番号 PAY-{YYYYMM}-{6桁}`, `発行日`, `支払日`, `{ユーザー名} 様`, `ユーザーID`, `支払金額 ¥{金額}（税込み）`, `支払元 サリアル合同会社`, `報酬（定期振込：{YYYY}年{M}月分）` hoặc `報酬（早期出金）`, `源泉徴収税`, `振込手数料 ¥0`, `支払金額`, ghi chú thuế, `入金先口座` snapshot 3 số cuối, `備考`), `閉じる` (`11.5`), `PDF をダウンロード` (`11.6` → toast `支払明細書（PDF）をダウンロードしました`) | modal | `明細書番号` cấp 1 lần khi sang `14.14`, **không đổi / không tái sử dụng** kể cả khi sau đó bị `資金返却` (`14.15`). *(Xem Q8 & Q9 về `発行日`/`支払日` và tháng của `定期振込` gộp kỳ sau).* |

### 2.6. Chế độ xem `明細ごと` (`12.1〜12.14`), Tab `振込の仕組み` (`13`) & Tab `ステータス一覧` (`14.1〜14.15`)
| No. | Value JP | Type | Chi tiết hành vi & Quy tắc |
| :---: | :--- | :--- | :--- |
| `12.1〜12.14` | Bảng `明細ごと` (chọn toggle `9.6`): Dùng chung bộ lọc `9.1〜9.5`, nút `CSV出力` (`12.2`), cột `振込依頼` (link mở `10`, `12.3`), `ステータス` (`12.4`), `早期出金 申請日時` (`12.5`), `種別` (`12.6`), `ユーザー` (link `AE200`, `12.7`), `金額` (`12.8.1〜12.8.3`), **`残GOLD（申請後）`** (`12.9` — cột riêng chỉ có ở `12`, số dư GOLD ngay sau khi trừ cho `明細` này), `振込先` (`12.10`), `明細番号` (`12.11`), `エラー（GMO 応答）` (`12.12`), Bộ đếm `明細 全 N 件中 a〜b 件を表示` (`12.13`), Pager (`12.14`) | table | Gộp tất cả `明細` từ mọi `振込依頼` (phục vụ tra cứu lịch sử chuyển tiền của 1 user). |
| `13` | Tab `振込の仕組み` | static | Trang tĩnh chứa hình minh hoạ dạng lịch 1 tháng, không thao tác, không dữ liệu thật. |
| `14.1〜14.15` | Tab `ステータス一覧` (Bảng chuẩn 15 trạng thái) | reference table | Xem bảng ánh xạ đầy đủ 15 trạng thái ngay bên dưới. |

#### Bảng Ánh xạ 15 Trạng thái Chuẩn (`14.1〜14.15`)
| No. | Tên trạng thái Admin | Đơn vị | Phản hồi GMO | Lọc `9.3` | Lọc `10.7` | Nút `10.3` | Trả GOLD | App `K9064` | App `K9066` |
| :---: | :--- | :---: | :--- | :--- | :--- | :---: | :---: | :--- | :--- |
| `14.1` | `送信待ち（定期）` | Lệnh | Chưa gọi GMO | `送信待ち・再送待ち` | `正常` | Ẩn | Không | `処理中` | Ẩn |
| `14.2` | `送信待ち（早期出金）` | Lệnh | Chưa gọi GMO | `送信待ち・再送待ち` | `正常` | Ẩn | Không | `処理中` | Ẩn |
| `14.3` | `再送待ち` | Lệnh | HTTP `429 (WG_ERR_154)` / `500` / `503` / `504` / timeout | `送信待ち・再送待ち` | `エラー・失敗のみ` | Ẩn | Không | `処理中` | Ẩn |
| `14.4` | `送信エラー（明細）` | **明細** | HTTP `400` + `transferErrorDetails` (`itemId`) | `送信エラー` | `エラー・失敗のみ` | Theo lệnh | **Có** | `振込失敗` | Ẩn |
| `14.5` | `送信エラー（全体）` | Lệnh | HTTP `400` không có `transferErrorDetails` | `送信エラー` | `エラー・失敗のみ` | Ẩn | **Có** | `振込失敗` | Ẩn |
| `14.6` | `送信エラー（認可切れ）` | Lệnh | HTTP `401 invalid_token` / `403 insufficient_scope` | `送信エラー` | `エラー・失敗のみ` | Ẩn | **Có** | `振込失敗` | Ẩn |
| `14.7` | `送信エラー（設定）` | Lệnh | HTTP `404/405/406/411/412/415`... | `送信エラー` | `エラー・失敗のみ` | Ẩn | **Có** | `振込失敗` | Ẩn |
| `14.8` | `承認待ち` | Lệnh | `POST /bulktransfer/request` OK (`applyNo`); `resultCode=1` | `承認待ち` | `正常` | **Hiện** | Không | `処理中` | Ẩn |
| `14.9` | `期限切れ` | Lệnh | `resultCode=8 期限切` / `transferStatus=5 期限切れ` | *Chưa có (Q4)* | `エラー・失敗のみ` | **Hiện** | **Không** *(gửi lại 9:00 hôm sau)* | `処理中` | Ẩn |
| `14.10` | `振込中止` | Lệnh | `transferStatus`: `3 差戻` / `4 取下げ` / `8 承認取消・中止` | *Chưa có (Q4)* | `エラー・失敗のみ` | **Hiện** | **Có** | `振込失敗` | Ẩn |
| `14.11` | `振込予定` | Lệnh | `transferStatus`: `11 予約中` / `12 手続中` | `振込予定` | `正常` | **Hiện** | Không | `処理中` | Ẩn |
| `14.12` | `振込予定（残高不足）` | Lệnh | `transferStatus`: `13 リトライ中` | `振込予定` | `正常` | **Hiện** | Không *(GMO tự retry)* | `処理中` | Ẩn |
| `14.13` | `振込失敗（当社側）` | Lệnh | `transferStatus`: `40 手続不成立` (gồm vượt hạn mức) | `振込失敗` | `エラー・失敗のみ` | **Hiện** | **Có** | `振込失敗` | Ẩn |
| `14.14` | `振込完了` | Lệnh | `transferStatus`: `20 手続済` | `振込完了` | `正常` | **Hiện** *(check 資金返却)* | Không | `振込済` | **Hiện + PDF** |
| `14.15` | `振込失敗（ユーザー側）` | **明細** | `transferStatus=30 不能・組戻あり` + `unableDetailInfos` (kể cả `資金返却` sau `14.14`) | `振込失敗` | `エラー・失敗のみ` | Theo lệnh | **Có** | `振込失敗` *(đổi từ 振込済 nếu 資金返却)* | **Ẩn** *(ẩn cả dòng đã hiện)* |

---

## 3. PASS 2 — NON-UI RULES & MA TRẬN 4 NHÓM LOGIC NGHIỆP VỤ CỐT LÕI

### 3.1. Các mục Non-UI chuẩn hoá
- **`[0] Screen Access & Lifecycle`:**
  - Truy cập từ Sidebar `売上管理` → `振込管理`. Mặc định mở tab `振込一覧`, chế độ `振込依頼ごと`, gọi `GET /accounts/balances` 1 lần khi mở tab (nếu `連携済み`).
  - OAuth callback URL `/transfers/gmo-settings?code=...&state=...` (hoặc `?error=...`) mở thẳng tab `GMO 連携設定` và kích hoạt `認可結果ダイアログ` (`R1〜R7`).
  - Back từ `10 振込依頼詳細` về `9` giữ nguyên điều kiện lọc `9.1〜9.5`; mở lại `10` reset `10.6` và `10.7`.
- **`[Common] Business Rules`:**
  - Múi giờ chuẩn **JST**, ngày lễ/T7/CN không bỏ qua batch 9:00 (`transferDateHolidayCode = 1`).
  - Chặn chuyển trùng bằng `Idempotency-Key` (UUID v4, hiệu lực 24h) và cơ chế tra trạng thái trước khi retry khi timeout.
  - Snapshot thông tin tài khoản ngân hàng user tại thời điểm gửi GMO lúc 9:00 (lệnh đã gửi giữ TK cũ; chưa gửi hoặc gửi lại sau `期限切れ` lấy TK mới nhất).
- **`[Empty State]`:**
  - Danh sách `9` / `12` / `10` không có bản ghi khớp điều kiện lọc → hiển thị `該当するデータがありません。`, bộ đếm `0 件`.
  - Ngày không có yêu cầu `早期出金` (và không phải ngày 15) → batch 9:00 không tạo lệnh gửi GMO.
  - Tab `GMO 連携設定` lần đầu (`未連携`) → hiển thị layout `2.x`; Card số dư `8.1` hiển thị `8.1.5.4` (`—` / ẩn `再取得`).
- **`[Error Handling]`:**
  - OAuth lỗi → 5 mẫu dialog `R3` (`access_denied`), `R4` (`invalid_scope`), `R5` (`state_mismatch`), `R6` (`invalid_grant`), `R7` (`server_error`), không làm thay đổi trạng thái liên kết hiện tại.
  - API lấy số dư lỗi → `8.1.5.3` (`—` / `取得できませんでした` / giữ nút `再取得`).
  - API `最新状態を取得` (`10.3`) gặp HTTP `429 (WG_ERR_154)` / timeout / 5xx → thông báo lỗi, giữ nguyên `最終取得` cũ.
  - Batch 9:00 gặp `401/403` → `14.6` + đổi trạng thái liên kết sang `有効期限切れ` + trả GOLD.

### 3.2. Ma trận 4 Nhóm Logic Nghiệp vụ Cốt lõi (Tier 2)
| Nhóm Logic | Phạm vi kiểm tra trọng yếu |
| :--- | :--- |
| **1. Precondition & RBAC** | • `マスター` & `管理者`: Full access màn `AS200` *(cần xác nhận thêm có phân biệt quyền bấm `認可する/再認可する` giữa `マスター` và `管理者` không — xem Q11)*.<br>• `監視員`: Ẩn menu `1.1`, truy cập trực tiếp URL bị chặn (403/redirect).<br>• Điều kiện liên kết GMO: `未連携` / `連携済み` / `有効期限切れ` quyết định banner `1.2`, nút `再取得`, cảnh báo `7.1`, khả năng chạy batch 9:00.<br>• Chỉ user tự do (non-agency) mới xuất hiện trong `AS200`. |
| **2. Validation & Boundaries** | • **Biên thuế `源泉徴収税`:** `振込金額 = 1,000,000円` (`102,100円`), `1,000,001円` (`102,100円` do làm tròn xuống `0.2042`), `1,000,005円` (`102,101円`), làm tròn xuống dưới 1 yên, tính **riêng từng `明細`** kể cả khi 1 user có cả `早期出金` và `定期振込` ngày 15.<br>• **Biên số lượng `明細`:** `0` (không gửi), `1`, `9,999` (1 lệnh `S{YYYYMMDD}`), `10,000` (tách 2 lệnh `S{YYYYMMDD}` & `S{YYYYMMDD}-2`, đánh lại `itemId` từ `1`).<br>• **Biên thời gian:** `0:00 ngày 1`, `9:00 hằng ngày`, `3 ngày trước ngày 15` (ngày 12〜14), ngày `15`, ngày `16〜cuối tháng`, `11:59` (chỉ text hướng dẫn), `10 phút đầu` sau khi gửi GMO (`detailInfoResult=false`), khoá nút `10.3` `1 phút`.<br>• **Biên số dư:** `支払可能残高 == 8.2.5` (đủ, nền xanh) vs `支払可能残高 == 8.2.5 - 1` (thiếu, nền cam).<br>• **Tìm kiếm `9.1` vs `10.6`:** `9.1` tìm `ユーザーID` khớp **phần đầu** (prefix), trong khi `10.6` tìm `ユーザーID` khớp **chính xác toàn bộ** (exact match). |
| **3. State Change & Calculations** | • Vòng đời lệnh GMO: `14.1/14.2` → `14.8` → `14.11` (hoặc `14.12`) → `14.14` (có thể rẽ sang `14.15` nếu `資金返却`).<br>• Vòng đời lỗi & Retry: `14.3` (cùng `Idempotency-Key`), `14.4` (loại `明細` lỗi, đánh lại `itemId` từ 1, key mới, trả GOLD cho `明細` lỗi), `14.9` (không trả GOLD, tự gom vào lệnh 9:00 hôm sau với `↻ 2回目`, key mới, lấy TK ngân hàng mới nhất).<br>• **Đối soát DB (`Rule 07`):** Số dư GOLD user (`残GOLD`), bảng `振込依頼`, `明細`, `支払明細書` (`PAY-{YYYYMM}-{6桁}` không tái sử dụng), snapshot TK ngân hàng, đồng bộ trạng thái sang `K9064`/`K9066`. |
| **4. System Feedback & Error Codes** | • OAuth Dialogs: `R1〜R7` (`access_denied`, `invalid_scope`, `state_mismatch`, `invalid_grant`, `server_error`).<br>• Toasts: `GMO から残高を取得しました` (`8.1.3`), `支払明細書（PDF）をダウンロードしました` (`11.6`).<br>• Error GMO trên bảng: `10.15` / `12.12 エラー（GMO 応答）`, mã `WG_ERR_154` (HTTP 429).<br>• Card `8.2` báo lỗi đỏ (`8.2.2.4` / `8.2.2.5`) + link `詳細` (`8.2.2.6`). |

---

## 4. DANH MỤC API & PHẠM VI KIỂM THỬ (API SCOPE)

### 4.1. In-Scope — GMO Aozora Open API (7 APIs)
*Base URL:* `https://api.gmo-aozora.com/ganb/api/corporation/v1` (OAuth: `/ganb/api/auth/v1/...`), Header: `x-access-token`

| # | API GMO | Endpoint | Scope | Vị trí sử dụng trên AS200 |
| :---: | :--- | :--- | :--- | :--- |
| 1 | 認可エンドポイント | `GET /ganb/api/auth/v1/authorization` | OAuth 2.0 | `3.1 ②` (`認可する`/`再認可する`) |
| 2 | トークンエンドポイント | `POST /ganb/api/auth/v1/token` | OAuth 2.0 (`client_secret_basic`) | `3.1 ④` (đổi `code` → `access_token`, `expires_in`) |
| 3 | 口座一覧照会 | `GET /accounts` | `private:account` | Lấy `accountId` tài khoản xuất ngay sau khi liên kết |
| 4 | 残高照会 | `GET /accounts/balances` | `private:account` | Card `8.1` (mở tab `振込一覧` & nút `8.1.3 再取得`) |
| 5 | 総合振込依頼 | `POST /bulktransfer/request` | `private:bulk-transfer` | Batch 9:00 (`Idempotency-Key`, `transferDateHolidayCode=1`) |
| 6 | 総合振込依頼結果照会 | `GET /bulktransfer/request-result` | `private:bulk-transfer` | Batch polling sau gửi đến khi `resultCode=1` hoặc `8` |
| 7 | 総合振込状況照会 | `GET /bulktransfer/status` | `private:bulk-transfer` | Batch polling + Nút `10.3 最新状態を取得` (`queryKeyClass=1`, `detailInfoNecessity=true`) |

### 4.2. In-Scope — API Nội bộ Hệ thống (Backend Admin cần thiết kế & kiểm thử)
1. **GMO OAuth & Setting APIs:** Lấy trạng thái liên kết + hạn token + người cấp quyền (`1.2`, `6.3〜6.6`); khởi tạo `state` & URL redirect (`3.1`); xử lý OAuth callback (`R1〜R7`).
2. **Balance & KPI APIs:** Proxy lấy số dư TK xuất (`8.1`); lấy dữ liệu Card `本日の振込依頼` (`8.2`) & Card `次回の定期振込` (`8.3`).
3. **Transfer List & Detail APIs:** Danh sách `振込依頼ごと` (`9.x`); Danh sách `明細ごと` (`12.x`); Chi tiết 1 lệnh `振込依頼詳細` (`10.x`); Trigger đồng bộ trạng thái thủ công `最新状態を取得` (`10.3` + rate-limit 1 phút/lệnh).
4. **Export & Statement APIs:** Xuất CSV (`9.20`, `12.2`); Lấy dữ liệu & tải PDF `支払明細書` (`11.4`, `11.6`, dùng chung với App `K9066`).

### 4.3. Out-of-Scope
- `POST /bulktransfer/transferfee` (総合振込手数料事前照会) — **Đã chốt không sử dụng** (Điểm cần chốt 6).
- `grant_type=refresh_token` — **Đã chốt không sử dụng** (Điểm cần chốt 2).
- Thao tác đăng nhập `承認者ユーザー (B)` và bấm `承認` / `差戻` / `取下げ` trực tiếp trên cổng Web/App của ngân hàng GMO (thuộc hệ thống bên thứ 3).

---

## 5. TỔNG HỢP ĐIỂM ĐÃ CHỐT TRONG SPEC & BẢNG Q&A CLARIFICATION

### 5.1. Các quyết định ĐÃ CHỐT trong Spec (Căn cứ cố định khi viết Testcase)
1. **Không xét ngày nghỉ (25/11 & 09/12):** Batch 9:00 chạy cả T7/CN/lễ; `定期振込` luôn gửi ngày 15; luôn truyền tường minh `transferDateHolidayCode = 1` (`翌営業日`).
2. **OAuth 2.0 không dùng Refresh Token (25–26/11):** Hết hạn token (~30 ngày) admin `再認可` thủ công; không dùng OpenID Connect.
3. **Cảnh báo số dư `定期振込` (08/12):** Cảnh báo từ **3 ngày trước ngày 15**; chỉ hiển thị trên màn hình, **không gửi email/Slack**.
4. **Hạn mức chuyển `振込限度額` (09/12):** Không hỏi thêm KH; vượt hạn mức → cả lệnh thành `14.13 振込失敗（当社側）` và trả GOLD.
5. **Phí `総合振込` & API tra phí (09/12):** KH chịu 100% phí (`振込手数料 ¥0`); không gọi `POST /bulktransfer/transferfee`, gửi thẳng `POST /bulktransfer/request` và xử lý `400 + transferErrorDetails` (`14.4`).
6. **User đổi TK ngân hàng (09/12):** Chưa gửi GMO → dùng TK mới; Đã gửi GMO → giữ snapshot TK cũ; Gửi lại sau `期限切れ` → lấy TK mới nhất.
7. **Card `8.3` từ ngày 16〜cuối tháng (09/12):** `8.3.4〜8.3.7` hiện `—`, `8.3.8` hiện `…金額確定予定`, không hiện số dự kiến.
8. **RBAC cơ bản (09/12):** Chỉ `マスター` và `管理者` được vào `AS200`; `監視員` không thấy menu và không vào được.
9. **Xuất CSV (02/12):** Hỗ trợ xuất CSV cho cả `振込依頼ごと` (`9.20`) và `明細ごと` (`12.2`).
10. **Mốc `11:59` (08/12):** Chỉ là quy định vận hành hiển thị trên UI; `14.9 期限切れ` chỉ xác định theo kết quả GMO trả về (hết ngày `振込指定日`).
11. **Lỗi gửi lúc 9:00 trên Card `8.2` (09/12):** `14.3` hiện chữ đỏ tự gửi lại (`8.2.2.4`); `14.5〜14.7` hiện chữ đỏ gửi thất bại (`8.2.2.5`) + link `詳細` (`8.2.2.6`); `14.4` phần còn lại gửi OK nên hiện `送信済み`.
12. **Quy tắc `振込依頼ID` khi tách > 9,999 `明細` (08/12):** Lệnh 1 là `S{YYYYMMDD}`, lệnh sau thêm `-2`, `-3`… (VD `S20261203-2`).

---

### 5.2. Bảng Q&A Clarification (Option A / Option B + Giả định tạm thời)

| No. | Control / Logic [No. Spec] | Vấn đề chưa rõ trong Spec | Câu hỏi làm rõ | Phương án đề xuất | Giả định tạm thời khi viết TC | Trạng thái |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: |
| `Q1` | `[1.2]` Banner cảnh báo hết hạn GMO | Spec ghi banner `1.2` hiện khi `6.3 = 連携済み` (còn hạn) để nhắc sắp hết hạn, nhưng **chưa chốt ngưỡng số ngày `{N}`** bắt đầu hiện banner (luôn hiện suốt 30 ngày hay chỉ hiện khi còn ≤ 7 ngày / ≤ 5 ngày?). | Banner cảnh báo `1.2` luôn hiển thị trong suốt thời gian `連携済み` hay chỉ hiển thị khi còn ≤ X ngày trước hạn (VD ≤ 7 ngày)? | **Option A:** Chỉ hiển thị banner khi còn `≤ 7 ngày` trước hạn (tránh gây nhiễu liên tục 23 ngày đầu).<br>**Option B:** Luôn hiển thị banner ở mọi tab miễn là trạng thái = `連携済み` (đúng nguyên văn mô tả hiện tại). | Tạm giả định theo **Option A** (hiển thị khi `N ≤ 7 ngày`, hoặc cập nhật ngay khi dev chốt ngưỡng cụ thể). | `Pending` |
| `Q2` | `[5.1]` / `[6.6.1〜6.6.2]` Người thực hiện & thời điểm `認可` khi lỗi (`R3〜R7`) | Spec đang ghi `(đề xuất, chờ chốt)`: khi `再認可` bị lỗi (`R3〜R7`), `認可実施者` và `処理日時` chỉ hiện trong dialog, **không lưu đè** lên `6.6.1 / 6.6.2`. | Xác nhận khi `再認可` thất bại (`R3〜R7`), hệ thống có giữ nguyên `6.6.1 / 6.6.2` của lần thành công gần nhất và không ghi đè không? | **Option A:** Giữ nguyên `6.6.1 / 6.6.2` của lần `認可` thành công gần nhất; thông tin lần lỗi chỉ hiện tạm trên dialog `R3〜R7`.<br>**Option B:** Lưu lịch sử/ghi đè cả lần thất bại lên màn hình. | Tạm giả định theo **Option A** (theo đúng đề xuất trong Spec). | `Pending` |
| `Q3` | `[R5]` Thời hạn hiệu lực của OAuth `state` | Spec ghi: *"Thời hạn hiệu lực state: chưa chốt (đề xuất 10 phút)"*. | Thời gian sống (TTL) của `state` chống CSRF trong luồng OAuth là bao nhiêu phút, và có vô hiệu hoá ngay sau 1 lần dùng (one-time use) không? | **Option A:** TTL = `10 phút`, one-time use (dùng xong hoặc quá 10 phút → trả `R5 state_mismatch`).<br>**Option B:** TTL = `30 phút`, gắn theo session đăng nhập admin. | Tạm giả định theo **Option A** (TTL `10 phút`, one-time use). | `Pending` |
| `Q4` | `[9.3]` Dropdown lọc `ステータス` *(Điểm cần chốt 14)* | Prototype hiện có 7 lựa chọn, **chưa có lựa chọn cho `14.9 期限切れ` và `14.10 振込中止`**. | `14.9 期限切れ` và `14.10 振込中止` sẽ được thêm thành 2 lựa chọn riêng trong dropdown `9.3` hay gộp vào nhóm có sẵn? | **Option A:** Thêm 2 lựa chọn riêng `期限切れ` và `振込中止` vào dropdown `9.3` (tổng 9 lựa chọn, rõ ràng cho vận hành).<br>**Option B:** Gộp `14.9 期限切れ` vào `承認待ち` và `14.10 振込中止` vào `振込失敗`. | Tạm giả định theo **Option A** (tách riêng để admin lọc chính xác các lệnh quá hạn/huỷ). | `Pending` |
| `Q5` | `[10.3]` Giới hạn request GMO & Khoá nút `最新状態を取得` *(Điểm cần chốt 16)* | Chưa có con số giới hạn rate-limit chính thức từ `接続通知書` của GMO; thời gian khoá nút `10.3` đang là đề xuất (`1 phút / lệnh`, chặn cả server); chưa rõ hành vi khi có 2 admin cùng bấm cho 1 lệnh. | (a) Giới hạn request của GMO là bao nhiêu req/phút (để tính tần suất batch & nút `10.3`)? (b) Chốt khoá nút `10.3` trong `1 phút / lệnh` (global theo lệnh hay theo từng user admin)? | **Option A:** Khoá `1 phút / lệnh` ở mức Server (global cho mọi admin đang xem cùng lệnh), trả về trạng thái cooldown hoặc thông báo đợi; nếu GMO trả `429 (WG_ERR_154)` hiện toast lỗi nhẹ và giữ nguyên dữ liệu cũ.<br>**Option B:** Khoá `1 phút` riêng theo từng phiên admin (FE + BE per-user). | Tạm giả định theo **Option A** (khoá global `1 phút / lệnh` phía Server + disable nút phía FE). | `Pending` |
| `Q6` | `[10.3.1]` Lưu trữ `最終取得` khi lỗi & xuyên phiên | Spec ghi `(đề xuất)`: lưu `10.3.1` vào DB theo từng lệnh để admin khác mở vẫn thấy (prototype chỉ giữ trong phiên), và khi bấm lỗi/timeout thì giữ giá trị cũ. | Xác nhận `10.3.1 最終取得` được lưu persistent trong DB theo từng `振込依頼` và chỉ cập nhật khi gọi GMO thành công (`200 OK`)? | **Option A:** Lưu DB theo `振込依頼` (mọi admin thấy đồng bộ), chỉ cập nhật khi gọi GMO thành công; lỗi/timeout giữ nguyên timestamp cũ.<br>**Option B:** Chỉ lưu trạng thái tạm trên FE theo phiên mở màn hình. | Tạm giả định theo **Option A** (lưu DB theo lệnh, chỉ update khi thành công). | `Pending` |
| `Q7` | `[9.20]` / `[12.2]` Quy chuẩn xuất file `CSV出力` | Spec đã chốt có xuất CSV toàn bộ các trang cho `税理士` nhưng chưa quy định cụ thể: tên file, bảng mã (UTF-8 with BOM / Shift-JIS), danh sách cột chính xác (có gồm cột ẩn / ID / thuế tách cột không), giới hạn số dòng tối đa. | Format file CSV của `9.20` (`振込依頼ごと`) và `12.2` (`明細ごと`) dùng encoding nào, quy tắc đặt tên file, và có bao gồm các `明細` bị loại (`除外`) không? | **Option A:** Encoding `UTF-8 with BOM` (mở Excel JP không lỗi font), tên file `transfers_requests_{YYYYMMDD_HHMMSS}.csv` / `transfers_details_{YYYYMMDD_HHMMSS}.csv`, xuất đúng các cột hiển thị trên bảng + có cột trạng thái để kế toán phân biệt `明細` bị loại.<br>**Option B:** Encoding `Shift-JIS`, loại bỏ hoàn toàn các `明細` lỗi khỏi file CSV. | Tạm giả định theo **Option A** (`UTF-8 with BOM`, xuất đủ cột bảng theo đúng bộ lọc đang chọn). | `Pending` |
| `Q8` | `[11.4.3]` / `[11.4.4]` Ngày `発行日` & `支払日` trên `支払明細書` *(Điểm cần chốt 17)* | Bảng kê dùng nộp `税理士`. Chưa chốt: (a) `発行日` = `振込指定日` hay ngày chuyển sang `14.14 振込完了`? (b) Khi `振込指定日` rơi ngày nghỉ và GMO dời sang `翌営業日` (`transferDateHolidayCode=1`), `支払日` ghi ngày đã gửi hay ngày chuyển thực tế? | Xác nhận nguồn ngày cho `11.4.3 発行日` và `11.4.4 支払日` (đối chiếu đồng bộ với App `K9066`)? | **Option A:** Cả `発行日` và `支払日` đều lấy theo ngày chuyển thực tế GMO hoàn tất (`transferDate` / ngày sang `振込完了` khi rơi ngày nghỉ chuyển sang `翌営業日`).<br>**Option B:** Cả hai lấy cố định theo `transferDesignatedDate` (`振込指定日`) như prototype hiện tại. | Tạm giả định theo **Option B** (theo prototype hiện tại cho đến khi chốt đối chiếu `K9066`). | `Pending` |
| `Q9` | `[11.4.9.1]` Nhãn tháng của `定期振込` khi bị trả GOLD gộp sang kỳ sau | Spec ghi `(đề xuất)`: `定期振込` bị lỗi trả GOLD rồi gộp vào kỳ tháng sau vẫn ghi `{YYYY}年{M}月分` theo tháng trước tháng của `振込指定日` thực tế. | Khi khoản `定期振込` tháng 11 bị lỗi và gộp vào kỳ chuyển ngày 15/01, `支払明細書` ghi `2026年12月分` (1 dòng gộp) hay tách rõ `11月分`? | **Option A:** Gộp thành 1 `明細` duy nhất và ghi theo tháng chốt trước `振込指定日` thực tế (`2026年12月分`, theo đề xuất Spec).<br>**Option B:** Ghi chú thêm trong mục `11.4.15 備考` rằng có bao gồm phần kỳ trước chuyển sang. | Tạm giả định theo **Option A** (theo đúng đề xuất Spec). | `Pending` |
| `Q10` | `[Logic 3 / 14.9]` Hạn duyệt khi `振込指定日` rơi ngày nghỉ *(Điểm cần chốt 18)* | Khi `振込指定日` là T7/CN/lễ và bị GMO dời sang `翌営業日` (`transferDateHolidayCode=1`), spec GMO không nêu rõ `承認者` phải duyệt trong ngày gốc hay được duyệt đến hết `翌営業日`. | Xác nhận phía GMO/KH: lệnh có `振込指定日` rơi ngày nghỉ sẽ bị đánh `期限切れ` sau ngày nghỉ gốc hay sau `翌営業日`? | **Option A:** Hệ thống không tự tính thời điểm hết hạn mà phụ thuộc 100% vào `resultCode = 8 (期限切)` / `transferStatus = 5` do GMO trả về.<br>**Option B:** Nếu GMO bắt buộc duyệt trong ngày gốc, cần cập nhật text hướng dẫn `8.2.3 / 8.3.3` nhắc duyệt trước `11:59` kể cả ngày lễ. | Tạm giả định theo **Option A** (hệ thống chỉ chuyển `14.9` khi GMO trả `期限切れ`, đúng Logic 7 & Điểm chốt 11). | `Pending` |
| `Q11` | `[1.1]` / `[2.6]` / `[6.7]` Phân quyền chi tiết giữa `マスター` và `管理者` | Điểm chốt 9 xác nhận cả `マスター` và `管理者` đều vào được `AS200` (`監視員` bị chặn), nhưng chưa nêu rõ `管理者` có được bấm `認可する / 再認可する` và `CSV出力` giống `マスター` không. | `管理者` có đầy đủ mọi quyền trên `AS200` (gồm `認可する/再認可する`, `再取得`, `最新状態を取得`, `CSV出力`) giống `マスター`, hay chỉ `マスター` mới được `認可する/再認可する`? | **Option A:** Cả `マスター` và `管理者` có quyền thao tác giống nhau hoàn toàn trên `AS200`.<br>**Option B:** Chỉ `マスター` được bấm `認可する/再認可する` (`2.6`, `6.7`, `1.4`); `管理者` chỉ xem, `再取得`, `最新状態を取得` và `CSV出力`. | Tạm giả định theo **Option A** (quyền ngang nhau giữa `マスター` và `管理者`). | `Pending` |
| `Q12` | `[Logic 8]` / `[14.3]` Chính sách Retry tối đa của Batch 9:00 | Khi batch 9:00 gặp `429/5xx/timeout` → lệnh vào `14.3 再送待ち` và tự gửi lại cùng `Idempotency-Key`. Tuy nhiên Spec chưa nêu rõ **số lần retry tối đa / khoảng giãn cách (backoff)** và **sau khi hết lượt retry sẽ chuyển sang trạng thái nào** (`14.5` hay giữ `14.3` đến hết ngày?). | Batch tự động retry `14.3 再送待ち` tối đa bao nhiêu lần / trong bao lâu, và nếu vẫn thất bại toàn bộ thì có chuyển sang `14.5 送信エラー（全体）` để trả GOLD không? | **Option A:** Retry theo exponential backoff (VD 3〜5 lần trong vòng 30〜60 phút trước 11:59); nếu hết lượt vẫn lỗi → chuyển sang `14.5 送信エラー（全体）` và trả GOLD.<br>**Option B:** Retry định kỳ đến 11:59 (hoặc hết ngày), sau đó chuyển `14.5` và trả GOLD. | Tạm giả định theo **Option A** (retry hữu hạn với cùng `Idempotency-Key`, hết lượt → `14.5` + trả GOLD). | `Pending` |

---

## 6. CHECKLIST NGHIỆM THU TRỤ CỘT 1 (ACCEPTANCE GATES)

- [x] **Gate 1:** Đã trích xuất và phủ 100% toàn bộ 306 dòng Spec `AS200` (12 mục Logic nghiệp vụ, 239 mục UI Controls `1.x〜13`, 15 trạng thái `14.1〜14.15`, 18 điểm chốt/ghi chú) và lưu chuẩn hoá tại [AS200_online.json](../test_specs/AS200_online.json).
- [x] **Gate 2:** Đã bóc tách đầy đủ Non-UI Rules (`[0] Screen Access & Lifecycle`, `[Common] Business Rules`, `[Empty State]`, `[Error Handling]`) và Ma trận 4 Nhóm Logic Cốt lõi.
- [x] **Gate 3:** Đã phân định rõ Danh mục API In-Scope (7 API GMO Open API + API nội bộ) và Out-of-Scope (`transferfee`, `refresh_token`, duyệt trên cổng GMO).
- [x] **Gate 4:** Bảng Q&A Clarification gồm 12 câu hỏi (`Q1〜Q12`) đều có đủ **Option A / Option B** kèm **Giả định tạm thời** để sẵn sàng triển khai Trụ cột 2 (Testcase UI) và Trụ cột 3 (Testcase API) mà không bị nghẽn.
