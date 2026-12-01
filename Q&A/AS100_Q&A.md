# TÀI LIỆU BÓC TÁCH ĐẶC TẢ KỸ THUẬT & LÀM RÕ YÊU CẦU (SPEC ANALYSIS & CLARIFICATION REPORT)
## Màn hình: AS100 — Sales Analysis Dashboard (売上管理_売上) & Modal AS101 (まとめストア手数料変更)
### Phạm vi phân tích: Toàn bộ màn hình AS100 & Modal AS101 (`[0]` đến `[48]`, 6 API, 9 Screen Events, Batch/CSV/Store Fee)
### Áp dụng: Trụ Cột 1 ([Universal Spec Analysis & Clarification Rule - Rule 01](../Universal_Rules/01_core_spec_analysis_rule.md))

---

## BẢNG THÔNG TIN TỔNG QUAN ĐẶC TẢ (SPECIFICATION METADATA)

| Thuộc tính | Chi tiết |
| :--- | :--- |
| **Mã màn hình** | `AS100` (kèm Modal con `AS101` định nghĩa chung trong tab Spec `AS100`) |
| **Tên màn hình** | `AS100_Sale analysis dashboard` / `売上管理` (`売上分析ダッシューボード`) |
| **Phân hệ / Module** | Admin CMS (`Master Admin Portal`) — Cụm `14.1 Phân tích Doanh thu, Tỷ giá & Duyệt Yêu cầu Rút tiền` (`AS100`, `AS200`, `AS300`, `AS500`) |
| **Người tạo / Cập nhật Spec** | `Ly` · Created: `02/10/2026` · Updated: `13/10/2026` (+ `CR15/10/2026` cột `振込日`, `CR03/11/2026` Batch Timestamp) |
| **Ngày rà soát & phân tích** | `01/12/2026` (Mở rộng toàn bộ `[0]~[48]` thay thế bản cũ chỉ phủ `13.01~14.13`) |
| **Trạng thái Overview** | Spec: `Spec done` · BE: `Done` · FE: `Done` · DEVST: `Done` · TC: `Done` · Test: `Done` · UAT STG: `Done` · Release: `12/3` |
| **Nguồn Spec Google Sheets** | [Tab `AS100` (gid=1263482685)](https://docs.google.com/spreadsheets/d/1pxox5GcjOXwKadMnzOa765ptG2huPJSxCiWsrH0_h7Y/edit?gid=1263482685#gid=1263482685) |
| **Tab Tham chiếu Nghiệp vụ** | [`Input + Công thức doanh thu` (gid=974356085)](https://docs.google.com/spreadsheets/d/1pxox5GcjOXwKadMnzOa765ptG2huPJSxCiWsrH0_h7Y/edit?gid=974356085#gid=974356085) · [`AD303` (gid=2071307331)](https://docs.google.com/spreadsheets/d/1pxox5GcjOXwKadMnzOa765ptG2huPJSxCiWsrH0_h7Y/edit?gid=2071307331#gid=2071307331) · [`AE200` (gid=1248726250)](https://docs.google.com/spreadsheets/d/1pxox5GcjOXwKadMnzOa765ptG2huPJSxCiWsrH0_h7Y/edit?gid=1248726250#gid=1248726250) · `CommonSpec` · `Common MSG` · `MSG` |
| **Nguồn Thiết kế Figma** | [AS100 Main Layout (`10210-13756`)](https://www.figma.com/design/r5RjkwIfMhChaq83OsBkf8/Admin-Layout---Spec-PDF?node-id=10210-13756&t=RGRYEMvEhz0TzLfo-0) · [Sidebar (`2569-7481`)](https://www.figma.com/design/r5RjkwIfMhChaq83OsBkf8/Admin-Layout---Spec-PDF?node-id=2569-7481&t=cFvXtv83y8HhC1PP-0) · [Modal AS101 (`2569-7735`)](https://www.figma.com/design/r5RjkwIfMhChaq83OsBkf8/Admin-Layout---Spec-PDF?node-id=2569-7735&t=cFvXtv83y8HhC1PP-0) |
| **HTML Prototype / Spec File** | [Google Drive Standalone Preview](https://drive.google.com/file/d/1Pfd1-UajcCWGYJWzj8NNtbQAcwosoDDq/view?usp=drive_link) |
| **Liên kết chéo (Cross-Role)** | Inbound từ `AE200` (tab `売上`), `AD303` (thưởng Agency), `AS300` (Master tỉ giá `exchange_type = 1, 2, 6, 3`) · Outbound tới `AE200` (User/Liver detail), `AG500` (Stream archive), đối chiếu với `AE800` & Agency `BD500` |
| **Ngôn ngữ hiển thị chính** | Tiếng Nhật (`JA`) · Múi giờ chuẩn: **JST (UTC+9)** |

---

## I. KẾT QUẢ QUÉT ĐẶC TẢ 2 BƯỚC BẮT BUỘC (2-PASS SCANNING PROTOCOL)

```mermaid
flowchart TD
    Spec["Spec AS100 + Input & Công thức doanh thu + CommonSpec / Common MSG / MSG"]
    
    Pass1["Pass 1: Quét 100% UI Controls có [No.]<br>• [0]~[12]: Navigation, Filter, Presets, Dependent Pulldowns<br>• [13.01]~[13.16]: 16 thẻ KPI Overall (Release ~ End Date)<br>• [14.01]~[14.13]: 13 thẻ KPI Period (Start ~ End Date)<br>• [15]~[36]: Nút AS101 & 21 cột Bảng Chi tiết Giao dịch<br>• [37]~[39]: Khối Cấu hình % Phí Store (APPLE/GOOGLE/GMO)<br>• [40]~[48]: Modal AS101 Cập nhật % Phí Store hàng loạt"]
    
    Pass2["Pass 2: Quét Text / Logic KHÔNG CÓ [No.]<br>• [0] Inbound AE200 Deep-link & Lifecycle / Snapshot Token<br>• [Header-Batch] CR03/11/2026 Batch 15p/lần (yyyy/mm/dd hh:mm:ss)<br>• [-] 各取引の詳細: Kết toán sau khi Live kết thúc, Paging 10/page (CMR23)<br>• [-] CSV出力: Xuất toàn bộ dòng khớp filter + snapshot_token<br>• [Common] RBAC AC400, Filter Independence, CMR02/03/04/08/13/14/15/38/48<br>• [Empty/Error] CMMSG1, CMMSG8, CMMSG10, CMMSG13, CMMSG29, CMMSG41, CMMSG42, CMMSG47, MSG247"]
    
    Spec --> Pass1
    Spec --> Pass2
    Pass1 --> Combine["Danh mục Kiểm thử Toàn diện AS100 + AS101 (Full Scope Inventory)"]
    Pass2 --> Combine
```

---

### 1. Pass 1 — Danh Mục Đầy Đủ UI Controls Có Mã Số `[No.]`

#### A. Nhóm 1: Điều hướng & Bộ lọc Tìm kiếm (`[0]` ~ `[12]`)

| No. | Label / Placeholder (JP) | Loại UI | Default / Required | Quy tắc Hiển thị & Nghiệp vụ (Details) | Request Data | Response Data |
| :---: | :--- | :--- | :--- | :--- | :--- | :--- |
| `[0]` | Sidebar / Inbound | `navigation` | `-` | • Sidebar chung theo Figma `2569-7481` (Nhóm `売上管理`).<br>• **Inbound từ `AE200`:** Click tab `売上 (売上管理_売上へ)` → mở `AS100`, tự động điền `userID` vào Item `[2]` và thực thi search.<br>• Logic tính toán tham chiếu `Input + Công thức doanh thu` (`gid=974356085`). | `1.user_keyword` (nếu từ AE200) | `1.transactions` |
| `[1]` | `＞売上管理` | `breadcrumb` | `-` | Breadcrumb điều hướng vị trí màn hình `AS100`. | `-` | `-` |
| `[2]` | PH: `利用者名・ID` | `input(textbox)` | Optional | Tìm theo User thực hiện giao dịch: **search đúng 1 phần** `username` hoặc **search chính xác** `system ID` (CMR02: case-insensitive, hỗ trợ ký tự đặc biệt/emoji, nút X xóa). | `1.user_keyword` | `-` |
| `[3]` | PH: `ライバー名・ID` | `input(textbox)` | Optional | Tìm theo Streamer: **search đúng 1 phần** `username` hoặc **search chính xác** `system ID`. | `1.streamer_keyword` | `-` |
| `[4]` | Start Date | `datepicker` | Ngày 1 tháng trước (JST) | Định dạng hiển thị `yyyy/mm/dd`. Chặn chọn ngày ngược `start_date > end_date` ngay trên UI (`CMR38`). | `1.start_date` (`YYYY-MM-DD`, JST) | `-` |
| `[5]` | End Date | `datepicker` | Ngày cuối tháng trước (JST) | Định dạng `yyyy/mm/dd`, tính đến hết `23:59:59` (JST). Chặn chọn ngày ngược (`CMR38`). Đồng thời điều khiển mốc kết thúc của Khối 13 và Khối 14. | `1.end_date` (`YYYY-MM-DD`, JST) | `-` |
| `[6]` | `昨日` / `今日` / `今週` / `今月` / `先月` | `button` (5 nút) | Optional | Nút chọn nhanh khoảng ngày: Hôm qua / Hôm nay / Tuần này / Tháng này / Tháng trước. FE tự tính cặp `start_date` & `end_date`. | `1.start_date`, `1.end_date` | `-` |
| `[7]` | `全てのカテゴリー` | `pulldown` | `全てのカテゴリー` | Lọc phân loại Streamer: `全てのカテゴリー` (bỏ qua) · `Vライバー` (`1`) · `2.5次元V` (`2`). Khi chọn 1 type, các giao dịch không có streamer không hiển thị. | `1.streamer_category` (`1`, `2`) | `-` |
| `[8]` | `全てのサービス` | `pulldown` | `全てのサービス` | Lọc 19 loại dịch vụ giao dịch (`service_type = 1..19` + All):<br>`1` ウィスパー · `2` ギフト · `3` ギフトガチャ · `4` 期間限定ガチャチケット消費 · `5` ノーマルガチャチケット消費 · `6` 2ショットチケット消費 · `7` 宝箱 · `8` エステチケット消費 · `9` クラス参加 · `10` バックナンバー購入 · `11` エール · `12` ポイント購入 · `13` マンスリーパス · `14` シルバープラン · `15` ゴールドプラン · `16` プラチナプラン · `17` ロイヤルプラン · `18` 退会放棄 · `19` 事務所報酬.<br>**Điều khiển phụ thuộc Item `[9]` và `[10]`.** | `1.service_type` (`1..19`) | `-` |
| `[9]` | `全ての配信状態` | `pulldown` | `全ての配信状態` | Lọc loại phòng Live: `全ての配信状態` (All) · `通常` (`1`) · `ファミリア限定` (`2`) · `2ショット` (`3`).<br>• **Disable** nếu Item `[8]` chọn loại giao dịch **non-livestream** (Group B, C, D, E).<br>• Khi chọn 1 type, giao dịch không có cột stream type sẽ bị ẩn. | `1.stream_type` (`1`, `2`, `3`) | `-` |
| `[10]` | `GP/P` | `pulldown` | `GP/P` | Lọc loại tiền tệ: `GP/P` (All) · `GP` (`1`) · `P` (`2`).<br>• Danh sách option **thay đổi động theo Item `[8]`**:<br>  - `P + GP`: All, `1, 2, 3, 4, 6, 7, 18`<br>  - Chỉ `P`: `5` (ノーマルガチャチケット消費), `8` (エステチケット消費)<br>  - Chỉ `GP`: `11` (エール)<br>  - **Disable**: `9, 10, 12, 13, 14, 15, 16, 17, 19`<br>• Nếu đang chọn `GP` mà đổi Item `[8]` sang loại chỉ có `P` → tự động chuyển Item `[10]` sang `P`. | `1.currency_type` (`1`, `2`) | `-` |
| `[11]` | `検索` | `button` | `-` | Thực thi tìm kiếm (API 1) với toàn bộ filter hiện tại, reset `page = 1`, **bỏ `snapshot_token`** để lấy snapshot mới. (CMR15: loading + chống double click). | All filters, `page=1` | `overall_summary`, `period_summary`, `transactions`, `snapshot` |
| `[12]` | `クリア` | `button` | `-` | Reset toàn bộ bộ lọc về giá trị mặc định (Start/End = tháng trước, các pulldown = All, text = rỗng), `page = 1`, bỏ `snapshot_token`, gọi lại API 1. | Reset filters, `page=1` | `overall_summary`, `period_summary`, `transactions` |

---

#### B. Nhóm 2: Khối KPI Tích Lũy Toàn Hệ Thống — Overall Summary (`[13.01]` ~ `[13.16]`)

> **Quy tắc cô lập bộ lọc:** Toàn bộ `[13.02]~[13.16]` tính từ lúc Release hệ thống đến hết `23:59:59` của `End Date` (`[5]`), **KHÔNG bị ảnh hưởng** bởi `Start Date` (`[4]`) và các bộ lọc `[2], [3], [7]~[10]`.

| No. | Label (Value JP) | Loại UI | Nội dung Nghiệp vụ & Mapping Response (`1.overall_summary.*`) |
| :---: | :--- | :--- | :--- |
| `[13.01]` | `集計期間：リリース 〜 {yyyy/mm/dd}` | `label` | `{yyyy/mm/dd}` lấy theo Item `[5]` (`end_date`). Response tham chiếu mốc đầu: `snapshot.reporting_started_at`. |
| `[13.02]` | `前受金総合計（円）：{amount}` | `label` | Tổng số dư nhận trước hệ thống (`prepaid_yen.value`): `+` giá gốc mua point/plan (Group D), `-` doanh thu quy đổi khi tiêu P hoặc xóa tài khoản sau 30 ngày. Mua vé chưa tiêu không trừ. |
| `[13.03]` | `未消費P合計（P）：{amount}` | `label` | Tổng P chưa tiêu (`unconsumed_point.value`): `+` mua P/plan & đổi GOLD→P, `-` khi tiêu P hoặc xóa tài khoản sau 30 ngày. |
| `[13.04]` | `未消費GP合計（GP）：{amount}` | `label` | Tổng GP chưa tiêu (`unconsumed_gift_point.value`): `+` tại thời điểm user nhận GP (kể cả plan phát theo ngày), `-` khi tiêu GP hoặc xóa tài khoản sau 30 ngày. |
| `[13.05]` | `売上合計（円）：{amount}` | `label` | Tổng doanh thu (`total_revenue.value`) = `13.06 + 13.07 + 13.08`. Chỉ tính giao dịch dùng P / tiền Yên thực (GP không tính doanh thu). |
| `[13.06]` | `カラオケ配信以外売上（円）：{amount}` | `label` | Doanh thu phi-Karaoke (`non_karaoke_revenue.value`): Live OFF karaoke, vé thẩm mỹ/gacha, P/G tồn sau 30 ngày xóa tài khoản. |
| `[13.07]` | `カラオケ配信売上（円）：{amount}` | `label` | Doanh thu Karaoke (`karaoke_revenue.value`): Gift/Whisper/2shot (accept lúc ON)/Hòm kho báu (gửi lúc ON, không phải countdown) phát sinh khi bật mode Karaoke. |
| `[13.08]` | `ファミリア売上（円）：{amount}` | `label` | Doanh thu Familia (`familia_revenue.value`): Đăng ký Class + Mua Backnumber (`giá chủ set × 1.43`). Yell/Donate (GP) không tính. |
| `[13.09]` | `課金額合計（円）：{amount}` | `label` | Tổng tiền nạp (`charged_amount.value`): Số tiền user thực trả qua cổng thanh toán (mua point, plan, class, backnumber). |
| `[13.10]` | `消費P合計（P）：{amount}` | `label` | Tổng P đã tiêu (`consumed_point.value`): Group A, B + `退会放棄` sau 30 ngày (vé chưa dùng không cộng). |
| `[13.11]` | `消費GP合計（GP）：{amount}` | `label` | Tổng GP đã tiêu (`consumed_gift_point.value`): Group A, B + Yell/Donate + `退会放棄` sau 30 ngày. |
| `[13.12]` | `ライバー報酬支払（円）：{amount}` | `label` | Thưởng trả Streamer tự do (`streamer_reward.value`): Chỉ tính streamer **không thuộc agency** (Group A trừ Hòm kho báu & Gift Gacha; Group C gồm Class/Backnumber/Yell 70%). |
| `[13.13]` | `事務所報酬支払（円）：{amount}` | `label` | Thưởng trả Agency (`agency_reward.value`): Tổng các bản ghi admin nhập tay ở `AD303`. |
| `[13.14]` | `ストア手数料支払（円）：{amount}` | `label` | Tổng phí Store (`store_fee.value`): Phí thanh toán GMO / Apple / Google tính trên giao dịch qua Store. |
| `[13.15]` | `カラオケ手数料（円）：{amount}` | `label` | Phí bản quyền Karaoke (`karaoke_fee.value`): `(Doanh thu karaoke - Phí store phần karaoke - Thưởng phần karaoke) × 30%`. |
| `[13.16]` | `粗利益（円）：{amount}` | `label` | Lợi nhuận gộp (`gross_profit.value`): `13.05 - (13.14 + 13.15) - (13.12 + 13.13)`. |

---

#### C. Nhóm 3: Khối KPI Trong Kỳ Lọc — Period Summary (`[14.01]` ~ `[14.13]`)

> **Quy tắc cô lập bộ lọc:** Toàn bộ `[14.02]~[14.13]` tính trong dải `[Start Date, End Date]` (`[4]` & `[5]`), **KHÔNG bị ảnh hưởng** bởi bộ lọc `[2], [3], [7]~[10]`. Không có 3 chỉ số tồn quỹ (`前受金`, `未消費P`, `未消費GP`).

| No. | Label (Value JP) | Mapping Response (`1.period_summary.*`) |
| :---: | :--- | :--- |
| `[14.01]` | `条件内期間：{yyyy/mm/dd} 〜 {yyyy/mm/dd}` | Lấy theo `start_date` (`[4]`) và `end_date` (`[5]`). |
| `[14.02]` | `売上合計（円）：{amount}` | `period_summary.total_revenue.value` (= `14.03 + 14.04 + 14.05`) |
| `[14.03]` | `カラオケ配信以外売上（円）：{amount}` | `period_summary.non_karaoke_revenue.value` |
| `[14.04]` | `カラオケ配信売上（円）：{amount}` | `period_summary.karaoke_revenue.value` |
| `[14.05]` | `ファミリア売上（円）：{amount}` | `period_summary.familia_revenue.value` |
| `[14.06]` | `課金額合計（円）：{amount}` | `period_summary.charged_amount.value` |
| `[14.07]` | `消費P合計（P）：{amount}` | `period_summary.consumed_point.value` |
| `[14.08]` | `消費GP合計（GP）：{amount}` | `period_summary.consumed_gift_point.value` |
| `[14.09]` | `ライバー報酬支払（円）：{amount}` | `period_summary.streamer_reward.value` |
| `[14.10]` | `事務所報酬支払（円）：{amount}` | `period_summary.agency_reward.value` |
| `[14.11]` | `ストア手数料支払（円）：{amount}` | `period_summary.store_fee.value` |
| `[14.12]` | `カラオケ手数料（円）：{amount}` | `period_summary.karaoke_fee.value` |
| `[14.13]` | `粗利益（円）：{amount}` | `period_summary.gross_profit.value` |

---

#### D. Nhóm 4: Bảng Chi Tiết Giao Dịch `各取引の詳細` (`[15]` ~ `[36]`, gồm 21 cột)

| No. | Label (Value JP) | Loại UI | Quy tắc Hiển thị, Điều hướng & Sort | Mapping API 1 (`1.transactions.data[]`) |
| :---: | :--- | :--- | :--- | :--- |
| `[15]` | `まとめストア手数料変更` | `button` | Click mở modal **`AS101`** (gọi API 4 tải giao dịch qua store theo filter mặc định). | Request API 4: `start_date`, `end_date`, `page`, `items_per_page` |
| `[16]` | `開始日時` | `label` (Sortable) | • Live: thời điểm bắt đầu live.<br>• Non-live & Familia: thời điểm phát sinh giao dịch.<br>• Agency (`AD303`): hiển thị `yyyy/mm` (sort key nội bộ `yyyy/mm/99 00:00`).<br>• **Sort mặc định:** `desc` (mới → cũ). Dùng làm mốc lọc date filter cho bảng. | `started_at` (`sort_by=started_at`, `sort_order=desc`) |
| `[17]` | `終了日時` | `label` (Sortable) | • Live: thời điểm kết thúc live.<br>• Non-live & Familia: hiển thị `"ー"`.<br>• **Sort:** `asc` (cũ → mới) / `desc` (mới → cũ). *(Đã phát hiện bug `[AS100-355]` không đảo chiều khi `ended_at = null`)*. | `ended_at` (`sort_by=ended_at`, `sort_order=asc\|desc`) |
| `[18]` | `利用者` | `label` (Link) | `{username} ({userID})`. Click điều hướng tới **`AE200`** của user tương ứng. Giao dịch thưởng agency: `"ー"`. | `dimensions.payer_id`, `payer_name` |
| `[19]` | `消費前の前受金（円）` | `label` | Số dư nhận trước của user **ngay trước giao dịch**. Thưởng agency: `"ー"`. | `prepaid_before` |
| `[20]` | `消費前の所持P（P）` | `label` | Tổng P user sở hữu **ngay trước giao dịch** (gồm P trong ví + P đã đổi vé chưa dùng). Thưởng agency: `"ー"`. | `point_before` |
| `[21]` | `ライバー` | `label` (Link) | `{username} ({userID})` cho giao dịch Live & Familia; click đi tới **`AE200`**. Non-live: `"ー"`. | `dimensions.streamer_id`, `streamer_name` |
| `[22]` | `報酬率（ランク）` | `label` | • Streamer tự do nhận thưởng: `{rate}% ({rank})` (VD `60% (S0)`).<br>• Streamer thuộc agency: `ー ({rank})` (VD `ー (S0)`).<br>• Thưởng agency: hiển thị tỷ lệ thưởng admin nhập ở `AD303`.<br>• Giao dịch khác: `"ー"`. *(Đã verify fix bug `SURREALDOLLS-14776` thiếu dấu `%`)*. | `rank_id`, `rank_name`, `reward_rate` |
| `[23]` | `事務所` | `label` | Snapshot **tại thời điểm phát sinh giao dịch**: Streamer tự do → `なし`; Streamer thuộc agency hoặc thưởng agency → `{agency_name} ({agencyID})`; Không có streamer → `"ー"`. | `dimensions.agency_id`, `agency_name` |
| `[24]` | `カテゴリー` | `label` | Loại streamer tại thời điểm giao dịch (`Vライバー` / `2.5次元V`). Không có streamer: `"ー"`. | `dimensions.streamer_category` |
| `[25]` | `配信状態` | `label` | Loại livestream (`通常` / `2ショット` / `ファミリア限定`). Non-live: `"ー"`. | `dimensions.stream_type` |
| `[26]` | `サービス` | `label` | Tên loại dịch vụ giao dịch (tương ứng 19 giá trị ở `[8]`). | `service_type` |
| `[27]` | `元ソース` | `label` (Link) | Live: hiển thị `stream ID`, click điều hướng sang **`AG500`** xem archive. Non-live: `"ー"`. | `dimensions.stream_id` |
| `[28]` | `支払方法` | `label` | Giao dịch qua store (mua point, plan, class, backnumber): `GMO` / `Apple` / `Google`. Giao dịch khác: `"ー"`. | `provider` |
| `[29]` | `振込日` | `label` | `CR15/10/2026`: Giao dịch thưởng agency hiển thị **thời gian admin nhập ở AD303** *(⚠️ Spec còn sót dòng cũ ghi "thời gian record được tạo `yyyy/mm/dd`" — xem Q10)*. Giao dịch khác: `"ー"`. | `agency_paid_at` |
| `[30]` | `GP/P` | `label` | `{amount} P` hoặc `{amount} GP`. Giao dịch không dùng P/GP hoặc thưởng agency: `"ー"`. | `currency_type`, `measures.consumed_point`, `measures.consumed_gift_point` |
| `[31]` | `カラオケ配信以外売上` | `label` | Số Yên doanh thu thường. Không thuộc nhóm này: `"ー"`. | `measures.non_karaoke_revenue` |
| `[32]` | `カラオケ配信売上` | `label` | Số Yên doanh thu karaoke. Không thuộc nhóm này: `"ー"`. | `measures.karaoke_revenue` |
| `[33]` | `ファミリア売上` | `label` | Số Yên doanh thu familia. Không thuộc nhóm này: `"ー"`. | `measures.familia_revenue` |
| `[34]` | `GOLD（G）` | `label` | Streamer tự do: `GOLD thực nhận = GOLD quy đổi từ P/GP × tỷ lệ GOLD` (Familia không bị ảnh hưởng bởi tỷ lệ GOLD theo rank, áp dụng cố định 70%). Streamer thuộc agency / giao dịch không thưởng: `"ー"`. | `gold` |
| `[35]` | `報酬支払（円）` | `label` | Streamer tự do: Yên quy đổi từ GOLD thực nhận. Thưởng agency: số tiền admin nhập ở `AD303`. Streamer thuộc agency / giao dịch khác: `"ー"`. | `measures.streamer_reward`, `measures.agency_reward` |
| `[36]` | `ストア手数料` | `label` | Giao dịch qua store (`GMO`/`Google`/`Apple`): phí store tính theo `[37]~[39]` (hoặc giá trị override ở `AS101`). Khác: `"ー"`. *(Đã phát hiện bug `[AS100-354]` trả `null` do `MISSING_PAYMENT_RECEIPT`)*. | `measures.store_fee` |

---

#### E. Nhóm 5: Cấu hình Tỷ lệ % Phí Store (`[37]` ~ `[39]`)

| No. | Platform | Components | Required / Default | Quy tắc Validate & Nghiệp vụ | Request / Response |
| :---: | :--- | :--- | :---: | :--- | :--- |
| `[37]` | `APPLE` | Label `APPLE` + `input(textbox)` + `%` + Button `変更` | **YES** · Default: `10` | • Chỉ nhập số nguyên hoặc số thập phân (`0–100`, tối đa **6 chữ số thập phân**).<br>• Trống → **`CMMSG29`** · `< 0` → **`CMMSG41`** · `> 100` → **`CMMSG42`** · Thành công → **`CMMSG13`**.<br>• Áp dụng **forward-only** cho các giao dịch phát sinh **từ sau thời điểm lưu** (không sửa ngược quá khứ). | GET API 2: `rates.APPLE`<br>PUT API 3: `platform=APPLE`, `rate` → `updated_count`, `version` |
| `[38]` | `GOOGLE` | Label `GOOGLE` + `input(textbox)` + `%` + Button `変更` | **YES** · Default: `10` | Giống `[37]` áp dụng cho nền tảng `GOOGLE`. | GET API 2: `rates.GOOGLE`<br>PUT API 3: `platform=GOOGLE`, `rate` |
| `[39]` | `GMO` | Label `GMO` + `input(textbox)` + `%` + Button `変更` | **YES** · Default: `10` | Giống `[37]` áp dụng cho cổng `GMO`. | GET API 2: `rates.GMO`<br>PUT API 3: `platform=GMO`, `rate` |

---

#### F. Nhóm 6: Modal `AS101` — Cập nhật Hàng loạt % Phí Store (`[40]` ~ `[48]`, Figma `2569-7735`)

| No. | Label (Value JP) | Loại UI | Default / Required | Quy tắc Hiển thị & Nghiệp vụ | Request / Response |
| :---: | :--- | :--- | :--- | :--- | :--- |
| `[40]` | `期間` (Start) | `label` + `timepicker` | Ngày 1 tháng trước `00:00:00` (JST) | Chọn ngày + giờ phút giây (`yyyy/mm/dd hh:mm:ss`). | `4.start_date` (ISO datetime `+09:00`) |
| `[41]` | End DateTime | `timepicker` | Ngày cuối tháng trước `23:59:59` (JST) | Chọn ngày + giờ phút giây (`yyyy/mm/dd hh:mm:ss`). | `4.end_date` (ISO datetime `+09:00`) |
| `[42]` | `全ての支払方法` | `pulldown` | `全ての支払方法` | Lọc phương thức thanh toán qua Store: `全ての支払方法` (All) · `APPLE` · `GOOGLE` · `GMO`. | `4.platform` (bỏ qua khi All) |
| `[43]` | `検索` | `button` | `-` | Tìm kiếm giao dịch Store trong `AS101` (API 4), `page = 1`, bỏ `snapshot_token`. | `4.start_date`, `4.end_date`, `4.platform`, `page=1` |
| `[44]` | `クリア` | `button` | `-` | Reset điều kiện lọc trong `AS101`, `page = 1`, bỏ `snapshot_token`, gọi API 4. | Reset filters API 4 |
| `[45]` | Select All / Row Checkbox | `checkbox` | Unchecked | • **Checkbox cha (Select All):** Check → chọn **toàn bộ kết quả search** (cross-page: `all_matching=true` + `excluded_row_keys[]` + `snapshot_token`); Uncheck → bỏ chọn tất cả.<br>• **Auto-sync trạng thái:** Tất cả con check → Cha Check; Tất cả con uncheck → Cha Uncheck; **Một phần con check → Cha Uncheck**.<br>• **Checkbox con:** chọn từng giao dịch (`row_keys[]` lấy từ `transactions.data[].key`). | `5.row_keys[]` hoặc `5.all_matching=true` + `5.excluded_row_keys[]`, `5.filters`, `5.snapshot_token` |
| `[46]` | Bảng giao dịch Store | `table` | 10 rows/page | • Chỉ hiển thị giao dịch thanh toán qua Store: mua point, plan, backnumber, đăng ký class.<br>• Cột thời gian bắt buộc hiển thị đầy đủ **giờ phút giây** (`yyyy/mm/dd hh:mm:ss`). | `4.transactions.data[]`, `total_count`, `page`, `items_per_page`, `has_more`, `4.snapshot.token` |
| `[47]` | Input `%` + Button `変更` | `input(textbox)` + `button` | **YES** · Default: `10` | • Validate giống `[37]~[39]`: `0–100`, tối đa 6 số lẻ; Trống → **`CMMSG29`** · `< 0` → **`CMMSG41`** · `> 100` → **`CMMSG42`**.<br>• Chưa chọn giao dịch nào mà bấm `変更` → báo **`MSG247`** (`取引を選択してください。`).<br>• Thành công → báo **`CMMSG13`**, chỉ cập nhật các giao dịch được chọn (**KHÔNG ảnh hưởng** giá trị cấu hình ở `[37]~[39]`), đóng modal, gọi lại **API 1 & API 4** (bỏ token cũ) để cập nhật lại toàn bộ KPI & bảng doanh thu. | PUT API 5: `rate`, `snapshot_token`, `filters`, `row_keys[]` / `all_matching` + `excluded_row_keys[]` → `updated_count`, `version` |
| `[48]` | `キャンセル` | `button` | `-` | Hủy thao tác và đóng modal `AS101`, quay về `AS100` không làm thay đổi dữ liệu. | `-` |

---

### 2. Pass 2 — Logic Ẩn, Thành Phần Không Có `[No.]` & Bộ Ba Sheet Dùng Chung (`CommonSpec`, `Common MSG`, `MSG`)

| Mã Định Danh | Thành Phần / Khối Logic | Phân Loại | Quy Tắc Kỹ Thuật & Nghiệp Vụ Chuẩn Hóa |
| :--- | :--- | :--- | :--- |
| **`[0] Screen Access & Snapshot`** | Khởi tạo, F5 & `snapshot_token` | Lifecycle | • Vào từ Sidebar: gọi đồng thời **API 1** (`GET /sales-dashboard`, default tháng trước JST, `page=1`) và **API 2** (`GET /sales-dashboard/store-fees`).<br>• Vào từ `AE200` (tab `売上`): auto-fill `userID` vào `[2]` và tìm kiếm ngay.<br>• **Snapshot Consistency:** Khi chuyển trang (`page=2..N`) hoặc nhấn `CSV出力`, bắt buộc truyền kèm `snapshot_token` từ lần search gần nhất để tránh lệch dòng khi batch 15p vừa chạy; khi bấm `検索` / `クリア` hoặc cập nhật xong ở `AS101`, bắt buộc **bỏ `snapshot_token`** để lấy snapshot mới. |
| **`[Header-Batch]`** | Nhãn thời gian chạy Batch (`CR03/11/2026`) | UI Display | • Hiển thị thời gian hoàn thành batch cập nhật doanh thu gần nhất theo định dạng `(yyyy/mm/dd hh:mm:ss)` (JST).<br>• Chu kỳ chạy batch: **15 phút/lần**. Giao dịch trong livestream chỉ được tổng kết sau khi livestream đã kết thúc. |
| **`[-] 各取引の詳細`** | Quy tắc Bảng & Phân trang (`CMR23`, `CMR03`) | Table / Paging | • Phân trang **10 dòng/trang** (`items_per_page` default `10`, max `100`).<br>• Hành vi phân trang tuân thủ `CMR23`: `<<前` disable ở trang 1, `次>>` disable ở trang cuối; 1–7 trang hiện đủ số trang, `> 7` trang hiện `1..5 ... last` (click `...` nhập số trang).<br>• Không có kết quả → hiển thị **`CMMSG47`**: `一致する検索結果はありません。`. |
| **`[-] CSV出力`** | Xuất file CSV toàn bộ kết quả lọc | Export | • Gọi **API 6** (`GET /sales-dashboard/export.csv`) kèm **`snapshot_token` (bắt buộc)** và toàn bộ bộ lọc giống API 1.<br>• Xuất toàn bộ các dòng khớp điều kiện (không giới hạn trang hiện tại), đủ **21 cột tiếng Nhật** khớp 1:1 với bảng UI (đã xác nhận qua `SURREALDOLLS-13433`).<br>• ⚠️ Spec ghi tên file `{startdate}-{endate}.csv` nhưng cột Response ghi `sales.csv` (xem **Q9**). |
| **`[Common-CMR]`** | Quy chuẩn CommonSpec áp dụng | Common Rules | `CMR02` (Search box partial/case-insensitive/nút X/Enter) · `CMR03` (Label tĩnh, format số phẩy hàng nghìn) · `CMR04` (Numeric input blocking) · `CMR08/CMR13` (Single dropdown) · `CMR14/CMR14A` (Date/Timepicker `yyyy/mm/dd hh:mm`) · `CMR15` (Submit button loading & debounce) · `CMR23` (Pagination) · `CMR38` (Date range chặn ngày ngược) · `CMR48` (Text overflow `...`). |
| **`[Common-MSG]`** | Danh mục mã thông báo chuẩn | Feedback | • **`CMMSG1`:** `予期しないサーバーエラーが発生しました。` (500)<br>• **`CMMSG8`:** `ネットワークエラー。接続を確認してください。` (Mất mạng)<br>• **`CMMSG10`:** `セッションの有効期限が切れました。再度ログインしてください。` (Hết phiên)<br>• **`CMMSG13`:** `正常に更新されました。` (Cập nhật phí store / AS101 thành công)<br>• **`CMMSG29`:** `{Field}は空欄にできません。` (Để trống ô phí store)<br>• **`CMMSG41`:** `{Field}は{min}以上の値を入力してください。` (`< 0`)<br>• **`CMMSG42`:** `{Field}は{max}以下の値を入力してください。` (`> 100`)<br>• **`CMMSG47`:** `一致する検索結果はありません。` (Bảng không có kết quả)<br>• **`MSG247`:** `取引を選択してください。` (Bấm `変更` ở `AS101` khi chưa chọn dòng nào) |

---

## II. ĐỐI CHIẾU THIẾT KẾ & BẢNG SỰ KIỆN MÀN HÌNH (DESIGN & SCREEN EVENTS CROSS-CHECK)

### 1. Đối chiếu Thiết kế 1:1 (Spec vs Figma / Live CSV)

| Vùng / Mục | Chuỗi / Cấu trúc trong Spec | Đối chiếu Thiết kế / Thực tế | Đánh giá | Ghi chú |
| :--- | :--- | :--- | :---: | :--- |
| **Breadcrumb (`[1]`)** | `＞売上管理` | `ホーム > 売上管理` (theo cấu trúc Admin CMS) | `[Minor Diff]` | Spec chỉ ghi vắn tắt `＞売上管理`; thực tế có gốc `ホーム`. |
| **Filter Presets (`[6]`)** | `昨日`, `今日`, `今週`, `今月`, `先月` | 5 nút chọn nhanh cạnh cặp DatePicker | `[Matched]` | Cần chốt định nghĩa mốc `今週` (xem **Q12**). |
| **KPI Khối 13 & 14** | 16 thẻ Overall + 13 thẻ Period + CR03/11 Batch Timestamp | Figma Node `10210-13756` | `[Matched]` | Khớp nhãn, đơn vị `（円）`/`（P）`/`（GP）` và format phân cách hàng nghìn. |
| **21 cột Bảng & CSV** | Item `[16]`~`[36]` | CSV verify STG (`SURREALDOLLS-13433`): đủ 21 cột tiếng Nhật khớp thứ tự `[16]~[36]` | `[Matched]` | Header CSV có thêm đơn vị `（円）` ở các cột tiền (`カラオケ配信以外売上 （円）`, `ストア手数料 （円）`...). |
| **Modal AS101 (`[40]~[48]`)** | `期間` (`hh:mm:ss`), `全ての支払方法`, Select All, input `%` + `変更` / `キャンセル` | Figma Node `2569-7735` | `[Matched]` | Cột thời gian trong modal hiển thị đủ `hh:mm:ss` khác với bảng ngoài. |

### 2. Bảng Sự Kiện Màn Hình (`3. List Screen Events`) — Kèm Phát Hiện Thiếu Sót

| No. Spec | Screen Event | Trigger Timing | Navigated Screen | API Mapping | Ghi chú Rà soát |
| :---: | :--- | :--- | :---: | :--- | :--- |
| `1` | Update phí % store | Click `変更` (`[37]~[39]`) | `AS100` | `API 3 → API 2` | Reload lại giá trị rate sau khi update. |
| `2` | Search theo điều kiện | Click `検索` (`[11]`) | `AS100` | `API 1` (bỏ `snapshot_token`) | Reset `page = 1`. |
| `3` | Bỏ điều kiện search | Click `クリア` (`[12]`) | `AS100` | `API 1` (reset filter, bỏ token) | Reset `page = 1`. |
| `4` | Xem chi tiết User/Liver | Click username (`[18]`, `[21]`) | `AE200` | FE Navigation | Đi tới `AE200` đúng `userID`. |
| `5` | Xem Stream Archive | Click stream ID (`[27]`) | `AG500` | FE Navigation | Đi tới `AG500` đúng `stream_id`. |
| `6` | Search trong AS101 | Click `検索` (`[43]`) | `AS101` | `API 4` (bỏ `snapshot_token`) | Reset `page = 1`. |
| `7` | Clear trong AS101 | Click `クリア` (`[44]`) | `AS101` | `API 4` (reset filter, bỏ token) | Reset `page = 1`. |
| `8` *(trùng số)* | Update hàng loạt phí store | Click `変更` (`[47]`) | `AS100` | `API 5 → API 1, API 4` | Lấy snapshot mới, đóng modal, refresh KPI & bảng. |
| `8` *(trùng số)* | Đóng modal AS101 | Click `キャンセル` (`[48]`) | `AS100` | FE only | Đánh trùng số `8` trong Spec (nên là `9`). |
| *(Thiếu trong Spec)* | **Init Display / Mở AS101 / CSV Export / Pagination / Sort** | Load trang / Click `[15]` / Click `CSV出力` / Chuyển trang / Click header `[16],[17]` | `AS100` / `AS101` | `API 1+2` / `API 4` / `API 6` / `API 1` (giữ token) | Spec thiếu 5 sự kiện vận hành thực tế này trong bảng mục 3 (xem **Q18**). |

---

## III. BÓC TÁCH MA TRẬN LOGIC NGHIỆP VỤ CỐT LÕI (BUSINESS LOGIC MATRIX — TIER 2)

### 1. Điều Kiện Tiên Quyết & Phân Quyền (`Precondition & RBAC — AC400`)

| Vai trò (Role) | Truy cập `AS100` | Xem KPI & Bảng `[13]~[36]` | Xuất CSV | Sửa phí Store `[37]~[39]` & Modal `AS101` |
| :--- | :---: | :---: | :---: | :---: |
| **Master Admin (`マスター`)** | Có | Đầy đủ | Có | Có |
| **Admin Tài chính / Có quyền `売上管理` (`AC400`)** | Theo ma trận `AC400` | Theo quyền Read/Write | Theo quyền | Chỉ khi có quyền chỉnh sửa |
| **Role không có quyền `売上管理` / Agency / App User** | **Chặn (403 / Ẩn menu)** | Không | Không | Không |

### 2. Ràng Buộc Dữ Liệu, Phụ Thuộc Bộ Lọc & Cận Biên (`Validation & Boundaries`)

1. **Ma trận Phụ thuộc giữa `[8] サービス` $\rightarrow$ `[9] 配信状態` & `[10] GP/P`:**

| Nhóm (`Input + Công thức`) | `service_type` (`[8]`) | Trạng thái `[9] 配信状態` | Options khả dụng ở `[10] GP/P` |
| :--- | :--- | :--- | :--- |
| **All** | `全てのサービス` | Enabled (`All/1/2/3`) | `GP/P`, `GP`, `P` |
| **Group A (Livestream)** | `1` ウィスパー, `2` ギフト, `3` ギフトガチャ, `6` 2ショットチケット消費, `7` 宝箱 | **Enabled** | `GP/P`, `GP`, `P` |
| **Group B (Non-live)** | `4` 期間限定ガチャチケット消費 | **Disabled** | `GP/P`, `GP`, `P` |
| **Group B (Non-live)** | `5` ノーマルガチャチケット消費, `8` エステチケット消費 | **Disabled** | **Chỉ `P`** *(auto-switch nếu đang chọn `GP`)* |
| **Group C (Familia)** | `9` クラス参加, `10` バックナンバー購入 | **Disabled** | **Disabled** |
| **Group C (Familia)** | `11` エール | **Disabled** | **Chỉ `GP`** |
| **Group D (Mua Point/Plan)** | `12` ポイント購入, `13~17` Monthly/Silver/Gold/Platinum/Royal | **Disabled** | **Disabled** |
| **Group E (Other)** | `18` 退会放棄 | **Disabled** | `GP/P`, `GP`, `P` |
| **Group E (Other)** | `19` 事務所報酬 | **Disabled** | **Disabled** |

2. **Cận biên Nhập liệu Phí Store (`[37]~[39]` & `[47]`):**
   - Hợp lệ: `0`, `0.000001`, `10`, `15.5`, `30.123456`, `100` (số thực thuộc `[0, 100]`, tối đa 6 chữ số sau dấu thập phân).
   - Không hợp lệ: rỗng (`CMMSG29`), `< 0` như `-0.01` (`CMMSG41`), `> 100` như `100.000001` (`CMMSG42`), > 6 chữ số thập phân, ký tự chữ/ký tự đặc biệt.
3. **Cận biên Thời gian:** `start_date <= end_date` (`CMR38`), múi giờ **JST (`+09:00`)**; tại `AS100` tính theo ngày (`00:00:00` ~ `23:59:59`), tại `AS101` tính chính xác tới giây (`hh:mm:ss`).

### 3. Biến Đổi Trạng Thái & Công Thức Tính Toán Cốt Lõi (`Input + Công thức doanh thu`)

```mermaid
flowchart TD
    subgraph INFLOW["Dòng Tiền Nạp & Tồn Quỹ (Group D)"]
        Charge["課金額合計 (13.09 / 14.06)<br>User thực trả: Point, Plan, Class, Backnumber"]
        Prepaid["前受金総合計 (13.02)<br>+ Giá gốc gói nạp | - Doanh thu quy đổi P"]
        Uncons["未消費P (13.03) / 未消費GP (13.04)<br>Vé đã mua chưa tiêu KHÔNG trừ"]
    end

    subgraph REVENUE["3 Trụ Cột Doanh Thu (Chỉ tính P & Yên thực — GP không tính)"]
        RevNonKara["カラオケ配信以外売上 (13.06 / 14.03)<br>Live OFF Karaoke + Group B + 退会放棄 (sau 30 ngày)"]
        RevKara["カラオケ配信売上 (13.07 / 14.04)<br>Live ON Karaoke (Whisper, Gift, 2shot accept ON, 宝箱 gửi ON)"]
        RevFam["ファミリア売上 (13.08 / 14.05)<br>Class + Backnumber = Giá chủ set × 1.43"]
        TotalRev["売上合計 (13.05 / 14.02) = NonKara + Kara + Fam"]
    end

    subgraph DEDUCT["Chi Phí & Chi Trả Thưởng"]
        RewLiver["ライバー報酬支払 (13.12 / 14.09)<br>Streamer tự do: Group A (trừ 宝箱/Gift Gacha) + Group C (70%)"]
        RewAgency["事務所報酬支払 (13.13 / 14.10)<br>Record nhập tay từ AD303"]
        FeeStore["ストア手数料支払 (13.14 / 14.11)<br>Σ (Tiền thực trả qua Store × % Store Fee)"]
        FeeKara["カラオケ手数料 (13.15 / 14.12)<br>(Doanh thu Karaoke - Phí Store Karaoke - Thưởng Karaoke) × 30%"]
    end

    Profit["粗利益 (13.16 / 14.13) = TotalRev - (FeeStore + FeeKara) - (RewLiver + RewAgency)"]

    Charge --> Prepaid --> Uncons --> RevNonKara & RevKara
    Charge --> RevFam
    RevNonKara & RevKara & RevFam --> TotalRev --> Profit
    RewLiver & RewAgency & FeeStore & FeeKara --> Profit
```

- **Quy đổi vé mua bằng C / GP / P:** Thứ tự ưu tiên trừ `C → GP → P`. Nếu 1 hành động tiêu 2 loại vé khác nhau (VD 1 vé P + 1 vé GP) → hệ thống **tách thành 2 record độc lập**.
- **Doanh thu tiêu P (Group A & B):**
  $$\text{Doanh thu} = \frac{\text{Số P đã tiêu}}{\text{Số P sở hữu trước giao dịch (ví + vé chưa dùng)}} \times \text{Số dư tiền nhận trước (前受金)}$$
- **Doanh thu Familia (Group C):**
  $$\text{Doanh thu Familia} = \text{Giá Class / Backnumber chủ set} \times 1.43$$
- **Doanh thu xóa tài khoản (`退会放棄`, Group E — sau 30 ngày):**
  $$\text{Doanh thu} = \text{P tồn quy đổi theo công thức Group A/B} + \big(\text{G tồn} \times \text{Rate}(G \to \text{円})\big)$$
- **Phí Karaoke (`13.15` / `14.12`):**
  $$\text{Phí Karaoke} = \Big(\text{Doanh thu Karaoke} - \frac{\text{Tổng P tiêu Karaoke}}{\text{Tổng P mua qua Store}} \times \text{Tổng Phí Store} - (\text{Thưởng Liver} + \text{Thưởng Agency})_{\text{Karaoke}}\Big) \times 30\%$$
- **Lợi nhuận gộp (`13.16` / `14.13`):**
  $$\text{粗利益} = \text{売上合計} - (\text{ストア手数料支払} + \text{カラオケ手数料}) - (\text{ライバー報酬支払} + \text{事務所報酬支払})$$

### 4. Liên hệ Lỗi Đã Ghi Nhận Thực Tế ([AS100_bugs.md](../bugs/AS100/AS100_bugs.md))
- `[AS100-355]` *(Open - Minor)*: Click header cột `[17] 終了日時` 2 lần không đảo chiều sort ASC/DESC khi dữ liệu có `ended_at = null` (`"ー"`).
- `[AS100-354]` *(Open - Major)*: Giao dịch nạp Point qua `APPLE` / `GOOGLE` hiển thị `"ー"` ở cột `[36] ストア手数料` do API trả `store_fee: null` và `missing_data: ["MISSING_PAYMENT_RECEIPT", "MISSING_STORE_FEE_EVIDENCE"]`.
- `SURREALDOLLS-14776` *(Verified PASS DEV)*: Thiếu ký hiệu `%` ở cột `[22] 報酬率（ランク）` (đã fix thành `70% (Rookie 3)`).
- `SURREALDOLLS-13433` *(Verified PASS STG)*: CSV xuất ra thiếu cột (đã fix đủ 21 cột tiếng Nhật khớp bảng UI).

---

## IV. BÓC TÁCH DANH MỤC API & PHẠM VI (API SCOPE IDENTIFICATION)

### 1. Danh mục 6 API In-Scope (`Swagger: /docs#/Sales Dashboard`)

| No. | Method & Endpoint | Trigger trên UI | Tham số Chính (Request) | Dữ liệu Trả về Chính (Response) |
| :---: | :--- | :--- | :--- | :--- |
| `1` | `GET /sales-dashboard` | Init, `検索`, `クリア`, Paging, Sort, Refresh sau `AS101` | `start_date`, `end_date` (JST), `user_keyword`, `streamer_keyword`, `streamer_category`, `service_type`, `stream_type`, `currency_type`, `sort_by`, `sort_order`, `page`, `items_per_page` (10..100), `snapshot_token` | `snapshot` (`token`, `reporting_started_at`), `overall_summary`, `period_summary`, `transactions` (`data[]`, `total_count`, `page`, `items_per_page`, `has_more`), `missing_sources` |
| `2` | `GET /sales-dashboard/store-fees` | Init, sau khi gọi API 3 | `-` | `rates`: `{ APPLE, GOOGLE, GMO }` |
| `3` | `PUT /sales-dashboard/store-fees/{platform}` | Click `変更` ở `[37]`, `[38]`, `[39]` | Path: `platform` (`APPLE`\|`GOOGLE`\|`GMO`); Body: `rate` (`0..100`, max 6 số lẻ) | `updated_count`, `version` |
| `4` | `GET /sales-dashboard/store-transactions` | Mở modal `AS101`, `検索`, `クリア`, Paging trong `AS101` | `start_date`, `end_date` (ISO datetime `+09:00`), `platform`, `page`, `items_per_page`, `snapshot_token` | `transactions.data[]` (có `key`), `total_count`, `page`, `items_per_page`, `has_more`, `snapshot.token` |
| `5` | `PUT /sales-dashboard/store-transactions/fees` | Click `変更` ở `[47]` trong modal `AS101` | `rate` (`0..100`, max 6 số lẻ), `snapshot_token`, `filters`, `row_keys[]` hoặc (`all_matching: true` + `excluded_row_keys[]`) | `updated_count`, `version` |
| `6` | `GET /sales-dashboard/export.csv` | Click `CSV出力` | **`snapshot_token` (bắt buộc)** + các filter giống API 1 | Stream file CSV (UTF-8) gồm toàn bộ các dòng thỏa điều kiện & 21 cột |

### 2. Out-of-Scope
- Các API thanh toán gốc từ bên thứ 3 (Apple IAP, Google Play Billing, GMO Payment Gateway) và API tạo bản ghi `AD303` / API đọc bảng master `AS300` (`/exchange/`) chỉ kiểm tra ở mức **tích hợp dữ liệu đầu vào**.

---

## V. BẢNG Q&A CLARIFICATION TRỰC QUAN (OPTION A / OPTION B)

### Phần A — Điểm mở & Nghiệp vụ Khối KPI (`[13.01]` ~ `[14.13]`)

| No. | Control / Logic [No. Spec] | Vấn đề chưa rõ / mâu thuẫn trong Spec | Câu hỏi làm rõ gửi BA / Dev | Phương án đề xuất (Options) | Giả định tạm thời khi viết TC | Trạng thái |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: |
| `Q1` | `[13.01] 集計期間` | Spec ghi text `集計期間：リリース 〜 {yyyy/mm/dd}` nhưng API trả `snapshot.reporting_started_at`. | Từ `リリース` hiển thị cố định hay thay bằng ngày cụ thể từ `reporting_started_at`? | **Option A:** Giữ chữ tĩnh `リリース` đúng Spec & Figma.<br>**Option B:** Render ngày từ `reporting_started_at`. | Tạm giả định **Option A**. | `Pending` |
| `Q2` | `[13.01 & 14.01] End Date` | Datepicker chỉ chọn ngày `YYYY/MM/DD`. | Mốc chốt của `End Date` là `23:59:59` JST hay cắt tại thời điểm hiện tại nếu chọn hôm nay? | **Option A:** Luôn gửi đến `23:59:59` JST của `End Date` (hôm nay tự động lấy tới lần batch gần nhất).<br>**Option B:** Cắt theo giờ hiện tại phía FE. | Tạm giả định **Option A**. | `Pending` |
| `Q3` | `[13.16 & 14.13] 粗利益` | Lợi nhuận gộp có thể âm khi chi phí + thưởng > doanh thu. | Khi `粗利益 < 0`, định dạng hiển thị và màu chữ như thế nào? | **Option A:** Hiển thị `-1,500` kèm dấu trừ, màu chữ tiêu chuẩn.<br>**Option B:** Hiển thị dấu trừ kèm tô đỏ cảnh báo. | Tạm giả định **Option A**. | `Pending` |
| `Q4` | `[13.14, 13.15, 14.11, 14.12]` | Phí store (`%`) và phí karaoke (`30%`) phát sinh số thập phân lẻ. | Quy tắc làm tròn số tiền Yên ở cả KPI lẫn từng dòng bảng? | **Option A:** Làm tròn xuống (Floor / `切り捨て`) về số nguyên Yên.<br>**Option B:** Làm tròn chuẩn (Round half-up / `四捨五入`). | Tạm giả định **Option A**. | `Pending` |
| `Q5` | `[13.02] 前受金総合計` | User nạp 10,000 Yên qua Apple/Google, store thu phí nền tảng. | `前受金総合計` cộng 100% giá gốc (Gross) hay giá sau trừ phí store (Net)? | **Option A:** Cộng 100% giá gốc (Gross); phí store hạch toán riêng ở `13.14`.<br>**Option B:** Cộng theo tiền thực nhận (Net). | Tạm giả định **Option A**. | `Pending` |
| `Q6` | `[13.06 & 14.03] 退会放棄` | Point/GOLD tồn của tài khoản bị xóa chuyển thành doanh thu sau 30 ngày. | Giao dịch `退会放棄` ghi nhận vào `period_summary` theo ngày user xóa hay ngày tròn 30 ngày? | **Option A:** Ghi nhận theo ngày tròn 30 ngày (khi batch sinh doanh thu).<br>**Option B:** Ghi nhận theo ngày user bấm xóa tài khoản. | Tạm giả định **Option A**. | `Pending` |
| `Q7` | `[13.13 & 14.10] 事務所報酬` | Record từ `AD303` lưu dạng tháng `yyyy/mm` (sort key `yyyy/mm/99 00:00`). | Khi lọc giữa tháng (VD `01/10 ~ 15/10`), thưởng agency tháng 10 có được cộng vào `14.10` không? | **Option A:** Chỉ cộng khi khoảng lọc bao gồm ngày cuối tháng (do sort key ngày 99).<br>**Option B:** Cộng theo ngày `振込日` admin nhập ở `AD303`. | Tạm giả định **Option A**. | `Pending` |
| `Q8` | `[13.02~14.13] Giá trị 0` | Chưa quy định rõ hiển thị khi một chỉ số KPI bằng `0`. | Thẻ KPI hiển thị `0` hay `"ー"` khi chưa có phát sinh? | **Option A:** Hiển thị số `0` (kèm đơn vị ở nhãn).<br>**Option B:** Hiển thị `"ー"` giống ô trống trong bảng. | Tạm giả định **Option A**. | `Pending` |

---

### Phần B — Mâu thuẫn & Điểm mở Toàn màn hình AS100 + Modal AS101 (`[0]~[12]`, `[15]~[48]`, CSV, Công thức)

| No. | Control / Logic [No. Spec] | Vấn đề chưa rõ / mâu thuẫn trong Spec | Câu hỏi làm rõ gửi BA / Dev | Phương án đề xuất (Options) | Giả định tạm thời khi viết TC | Trạng thái |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: |
| `Q9` | `[-] CSV出力` *(R82)* | **Mâu thuẫn nội tại Spec:** Cột Details yêu cầu tên file `{startdate}-{endate}.csv`, nhưng cột Response Data ngay bên cạnh ghi `tên file hiện tại: sales.csv`. | Tên file CSV chuẩn cần kiểm thử là `{startdate}-{endate}.csv` (VD `20261101-20261130.csv`) hay `sales.csv`? | **Option A:** Chuẩn hóa theo Details `{YYYYMMDD}-{YYYYMMDD}.csv` (khớp bản verify STG `SURREALDOLLS-13433`).<br>**Option B:** Chấp nhận tên tĩnh `sales.csv` và cập nhật lại cột Details. | Tạm giả định **Option A** (`{YYYYMMDD}-{YYYYMMDD}.csv`). | `Pending` |
| `Q10` | `[29] 振込日` *(R97)* | **Mâu thuẫn nội tại Spec (`CR15/10/2026`):** Cột Details vẫn giữ song song 2 dòng: dòng mới ghi *"thời gian admin nhập ở AD303"*, dòng cũ ghi *"thời gian record được tạo `yyyy/mm/dd`"*. | Cột `振込日` lấy theo ngày chuyển khoản admin nhập tay ở `AD303` hay `created_at` của record? | **Option A:** Theo `CR15/10/2026`, lấy ngày admin nhập ở `AD303` (`agency_paid_at`, format `yyyy/mm/dd`) và xóa dòng spec cũ.<br>**Option B:** Fallback về `created_at` nếu `agency_paid_at` trống. | Tạm giả định **Option A**. | `Pending` |
| `Q11` | `[-] 各取引の詳細` & `[16]/[17]` *(R81, R84)* | Live chỉ được ghi nhận **sau khi kết thúc**, nhưng bộ lọc ngày lại lọc theo `[16] 開始日時`. Nếu live bắt đầu `31/10 23:50` và kết thúc `01/11 00:30` thì số liệu tháng 10 bị biến động sau khi sang tháng 11. | Livestream vắt qua mốc `00:00` chuyển ngày/tháng được hạch toán vào kỳ của `開始日時` hay `終了日時`? | **Option A:** Theo đúng Spec R81: chỉ xuất hiện sau khi live kết thúc, và khi lọc date thì lọc theo `開始日時` (chấp nhận tháng trước thay đổi nhẹ sau khi live kết thúc).<br>**Option B:** Lọc & hạch toán doanh thu live theo `終了日時`. | Tạm giả định **Option A** (đúng văn bản Spec R81). | `Pending` |
| `Q12` | `[6] Nút 今週` *(R14~R18)* | Spec ghi `今週 - tuần này` nhưng không quy định ngày đầu tuần và ngày cuối khoảng lọc. | Khi bấm `今週`, `start_date` bắt đầu từ Thứ 2 hay Chủ Nhật? `end_date` là hôm nay hay cuối tuần? | **Option A:** Thứ 2 tuần hiện tại (JST) → Hôm nay (hoặc Chủ Nhật tuần hiện tại theo chuẩn ISO tuần làm việc).<br>**Option B:** Chủ Nhật tuần hiện tại → Thứ 7 tuần hiện tại (chuẩn lịch Nhật). | Tạm giả định **Option A** (Thứ 2 → Hôm nay/Chủ Nhật). | `Pending` |
| `Q13` | `[8] → [9] & [10]` *(R42, R46)* | Spec chỉ quy định 1 chiều auto-switch (`GP` → `P` khi `[8]` chỉ có `P`), chưa quy định chiều ngược lại và hành vi khi `[9]` hoặc `[10]` chuyển sang `disable`. | (1) Đang chọn `P` mà đổi `[8]` sang `エール` (chỉ có `GP`) có tự chuyển sang `GP` không?<br>(2) Khi `[9]`/`[10]` bị disable, UI có tự reset về giá trị All và bỏ param khỏi API request không? | **Option A:** Tự động đồng bộ 2 chiều (`P→GP` cho `エール`) và khi chuyển sang `disable` thì reset hiển thị về default + không gửi param lên API.<br>**Option B:** Giữ nguyên giá trị hiển thị khi disable nhưng BE bỏ qua param. | Tạm giả định **Option A**. | `Pending` |
| `Q14` | `[17] 終了日時` *(Sort NULL — Bug `[AS100-355]`)* | Spec ghi sort `mới → cũ, cũ → mới` nhưng chưa quy định vị trí các dòng non-live (`ended_at = null`, hiển thị `"ー"`). | Khi sort `終了日時` theo ASC và DESC, các bản ghi `null` (`"ー"`) phải nằm cố định cuối danh sách (`NULLS LAST`) hay đảo chiều cùng? | **Option A:** Luôn đặt `NULLS LAST` (các dòng có thời gian hợp lệ đảo chiều ASC/DESC ở trên, `"ー"` luôn ở dưới).<br>**Option B:** Đảo toàn bộ (ASC: `NULLS FIRST`, DESC: `NULLS LAST`). | Tạm giả định **Option A** (`NULLS LAST`, khắc phục bug `[AS100-355]`). | `Pending` |
| `Q15` | `[37]~[39] & [47]` *(Validate `%` Store Fee)* | Spec yêu cầu `0–100`, tối đa **6 chữ số thập phân**, lỗi `CMMSG29/41/42`. Chưa nêu rõ lỗi khi nhập quá 6 số lẻ hoặc nhập chữ (mâu thuẫn nhẹ với `CMR04` chỉ cho `0-9`). | Nếu nhập `10.1234567` (7 số lẻ) hoặc ký tự chữ/dấu âm, FE chặn gõ ngay hay trả lỗi từ BE (mã lỗi nào)? | **Option A:** FE cho nhập chữ số và 1 dấu `.`, chặn ký tự chữ/ký tự đặc biệt; nếu > 6 số lẻ hoặc sai khoảng thì trả lỗi validation từ BE (`CMMSG41/42` hoặc `CMMSG54`).<br>**Option B:** FE tự động cắt/làm tròn còn 6 số lẻ khi blur. | Tạm giả định **Option A**. | `Pending` |
| `Q16` | `[45] & [47] Modal AS101` *(Select All & Missing Data)* | (1) Checkbox cha chọn 1 phần con lại hiển thị **Uncheck** thay vì Indeterminate (`-`).<br>(2) Giao dịch lỗi `MISSING_PAYMENT_RECEIPT` (`store_fee: null`, bug `[AS100-354]`) có cập nhật được từ `AS101` không?<br>(3) Mở lại modal `AS101` ô `[47]` có reset về `10` không? | Xác nhận 3 hành vi của `AS101`: trạng thái checkbox bán phần, xử lý record `missing_data`, và reset ô rate khi mở lại modal. | **Option A:** (1) Giữ Uncheck đúng Spec (nhưng nên cân nhắc Indeterminate); (2) Bỏ qua/báo lỗi các dòng thiếu dữ liệu thanh toán; (3) Reset về `10` mỗi lần mở modal.<br>**Option B:** Cho phép ghi đè `store_fee` kể cả dòng thiếu receipt dựa trên `base_price`. | Tạm giả định **Option A**. | `Pending` |
| `Q17` | `Input + Công thức` *(R160 vs R204 & AS300)* | **Mâu thuẫn công thức giữa AS100 và AE800:** Trong cùng tab `Input + Công thức doanh thu`, giao dịch `エール (100GP)` ở bảng AS100 (R160) tính `70G` (`70%`), nhưng ở bảng AE800 (R204) lại ghi `60G` (`60%`). Ngoài ra R130 ghi cứng `1G = 1円` thay vì đọc master `AS300`. | Xác nhận tỷ lệ GOLD của `エール` là **70% cố định** (đọc `exchange_type=3` từ master `AS300`) đồng nhất trên cả `AS100` và `AE800`, không theo tỷ lệ rank 60%? | **Option A:** Thống nhất **70%** đọc từ master DB (`exchange_type = 3`) cho cả `AS100` và `AE800` (khớp kết luận Kou 08/09 & 27/11 ở tab `AS300`), không hardcode `1G = 1円`.<br>**Option B:** Giữ khác biệt theo rank ở `AE800`. | Tạm giả định **Option A**. | `Pending` |
| `Q18` | `3. List Screen Events` *(R133~R142)* | Bảng Screen Events đánh **trùng 2 dòng số `8`** và thiếu 5 sự kiện (`Init Display`, `Mở modal AS101`, `CSV出力`, `Pagination`, `Sort`). | BA có cập nhật lại số thứ tự & bổ sung đủ 5 event vào bảng mục 3 để đồng bộ mapping API không? | **Option A:** Bổ sung đủ các event vào Spec để QA/Dev map 1:1 với 6 API.<br>**Option B:** Giữ nguyên Spec, QA tự bao phủ đầy đủ khi viết testcase. | Tạm giả định **Option B** (QA vẫn phủ 100% các event này trong testcase). | `Pending` |

---

## VI. BỘ TIÊU CHÍ NGHIỆM THU ĐẦU RA (ACCEPTANCE GATES — RULE 01)

- [x] **Tiêu chí 1:** Đã quét và phân tích 100% các mục có số `[No.]` trong Spec `AS100` & modal `AS101` (từ `[0]` đến `[48]`, gồm 13 filter/nav, 16 KPI Overall, 13 KPI Period, 21 cột bảng, 3 cấu hình phí store và 9 mục modal `AS101`).
- [x] **Tiêu chí 2:** Đã phủ đầy đủ toàn bộ các mục không có `[No.]` (`[0] Screen Access & Snapshot`, `[Header-Batch]` CR03/11, `各取引の詳細` Paging `CMR23`, `CSV出力`, `CommonSpec`, `Common MSG`, `MSG247`).
- [x] **Tiêu chí 3:** Đã đối chiếu 1:1 với Figma (`10210-13756`, `2569-7481`, `2569-7735`), tab `Input + Công thức doanh thu`, `AS300`, và các bug thực tế tại [AS100_bugs.md](../bugs/AS100/AS100_bugs.md).
- [x] **Tiêu chí 4:** Đã thiết lập 18 câu hỏi Q&A (`Q1`–`Q18`) với đầy đủ **Option A / Option B** và **Giả định tạm thời**.
