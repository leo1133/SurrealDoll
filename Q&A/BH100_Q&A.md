# PHÂN TÍCH ĐẶC TẢ & Q&A LÀM RÕ — MÀN HÌNH BH100

> **Mã màn hình:** `BH100`
> **Tên màn hình:** Revenue Analysis — 売上管理 / 売上分析ダッシュボード *(Cổng Agency)*
> **Nguồn đặc tả:** Google Sheet Spec Tổng (`1pxox5GcjOXwKadMnzOa765ptG2huPJSxCiWsrH0_h7Y`, tab `BH100`, gid `2101085537`) & bản lưu cục bộ [BH100_online.json](../test_specs/BH100_online.json)
> **Cập nhật Spec:** `2026/12/07` — cập nhật theo 外部設計書 第2版 KH chốt
> **Tài liệu liên quan:**
> - HTML Prototype: https://drive.google.com/file/d/19U1LgplpthYYNXpNvbaJhMIPWjoBtOjD/view?usp=drive_link
> - Testcase tham chiếu: https://docs.google.com/spreadsheets/d/14zgW-_9ei3vn56LJCOKdblKWLyHWdN7-/edit
> **Áp dụng quy chuẩn:** `Universal_Rules/01_core_spec_analysis_rule.md`

---

## 1. TỔNG QUAN MÀN HÌNH & ĐỐI CHIẾU LIÊN KẾT CHÉO

### 1.1. Vai trò & Khác biệt cốt lõi so với AD303 (Admin)
- **Bản chất:** Phiên bản dành cho **Agency Portal** của màn hình Admin `AD303`, **CHỈ XEM (Read-Only)**.
  - Không có nút thêm record thưởng (`報酬記録追加` — AD303 `#38`).
  - Không có các thao tác xem bảng kê thanh toán (`支払明細書`), sửa hoặc xóa record thưởng (`AD303 #39〜41`).
- **Điểm thay đổi ở phiên bản v2 (khác AD303):**
  - **Đơn vị quy đổi:** Doanh thu hiển thị hoàn toàn bằng **`P`** (không hiển thị yên ở khối `#8` và bảng `#18`), tính cả `GP` với tỷ lệ **`1GP = 1P`** và **`1円 = 1P` (×100%)** cho giao dịch Familia.
  - **Loại bỏ dịch vụ:** Bỏ hoàn toàn `エール` (cổ vũ), `ギフトガチャ` (gacha quà), `宝箱` (rương báu).
  - **Bổ sung mới:** Ô tìm kiếm `利用者` (`#2`), nút chọn nhanh `昨日` (`#5`), bộ lọc mới `#47〜50` (`カテゴリー`, `サービス`, `配信状態`, `GP/P`), và cột `ランク` (`#51`) lưu theo thời điểm giao dịch.

### 1.2. Bản đồ Liên kết Chéo (Cross-Screen & Cross-Role)
| Hướng liên kết | Màn hình liên quan | Cơ chế tương tác |
| :--- | :--- | :--- |
| **Inbound (Đi vào BH100)** | Sidebar Agency | Mở mặc định: `#2` trống, `#3` = `全ライバー`, `#4` = `先月`, `#47〜50` = tất cả, sort `開始日時` mới → cũ, trang 1. |
| **Inbound (Deep-link)** | `BF200` (menu comment 「売上管理へ」 / tên người xem・người comment), `BF300` (danh sách người xem), `BF400`, `BG200` (người báo cáo) | Click user **không phải liver thuộc agency mình** → điền sẵn `userID` vào `#2` và tự động tìm kiếm luôn (các điều kiện khác giữ mặc định, kỳ = `先月`). *(Nếu là liver của agency mình thì điều hướng sang `BC200`.)* |
| **Outbound (Đi từ BH100)** | `BB101` (Trang chủ Agency) | Click breadcrumb `ホーム` (`#1`). |
| **Outbound (Đi từ BH100)** | `BC200` (Chi tiết Liver) | Click tên ở cột `利用者` (`#22`, chỉ khi là liver thuộc agency mình) hoặc cột `ライバー` (`#23`). |
| **Outbound (Đi từ BH100)** | `BF300` (Xem lại Archive) | Click mã Stream ID ở cột `元ソース` (`#27`). |
| **Cross-Role Sync (Admin ↔ Agency)** | `AD303`, `AD3031` (Tạo record thưởng), `AD3032` (Sửa/Xóa record thưởng) | Thao tác thêm/sửa/xóa record thưởng của Admin trên Master CMS tác động trực tiếp đến khối `未精算の報酬ポイント` (`#13〜17`) và bảng `報酬履歴` (`#33〜46`). |

---

## 2. PASS 1 — DANH MỤC ĐẦY ĐỦ UI CONTROLS CÓ `[No.]` (53 MỤC)

### 2.1. Điều hướng & Khởi tạo (`#0`, `#1`)
| No. | Value JP | Placeholder JP | Type | Required | Chi tiết hành vi & Quy tắc |
| :---: | :--- | :--- | :--- | :---: | :--- |
| `#0` | `-` | `-` | Screen Rule | `-` | Màn chỉ xem cho Agency; phạm vi dữ liệu lọc theo Agency **tại thời điểm giao dịch** (`所属済み` / `退所申請中` / `退所済み`; loại trừ `申請中`, trước khi vào, sau khi rời). Mọi admin trong cùng agency xem dữ liệu như nhau. |
| `#1` | `ホーム > 売上管理` | `-` | breadcrumb | `-` | Click `ホーム` → điều hướng về `BB101`. |
| `-` | `売上管理` | `-` | label | `-` | Tiêu đề chính của màn hình. |

### 2.2. Khu vực Bộ lọc & Tìm kiếm (`#2〜#7`, `#47〜#50`)
| No. | Value JP | Placeholder JP | Type | Required | Chi tiết hành vi & Quy tắc |
| :---: | :--- | :--- | :--- | :---: | :--- |
| `#2` | `-` | `利用者名・ID` | input(textbox) | `-` | Tìm theo 1 phần tên hoặc `ユーザーID` của người trả tiền (khớp 1 phần, không phân biệt hoa/thường). Trống = không lọc. Nhấn `Enter` = kích hoạt `#6 検索`. Đi từ `BF200/BF300/BF400/BG200` sẽ điền sẵn ID và tìm ngay. |
| `#3` | `全ライバー / {liver}` | `-` | pulldown | `-` | Chọn 1 liver thuộc agency (mặc định `全ライバー`). Gồm `所属済み`, `退所申請中`, `退所済み` (hiện `{tên}（退所済み）`). Không gồm `申請中`. |
| `#4` | `開始日 〜 終了日` | `開始日 / 終了日` | datepicker | `-` | Định dạng `yyyy/mm/dd` (JST, `CMR14`). Mặc định: ngày 1 〜 ngày cuối tháng trước (`先月`). Chặn chọn ngày ngược (`CMR38`). Không có nút xóa ngày (luôn có giá trị). Lọc bao gồm 2 đầu theo `#20 開始日時` (khối `#8`, bảng `#18`) và `振込日` (bảng `#33`). |
| `#5` | `今日 / 昨日 / 今週 / 今月 / 先月` | `-` | button | `-` | Chọn nhanh kỳ → điền vào `#4` và lọc ngay: `今日` (hôm nay), `昨日` (hôm qua — v2 thêm), `今週` (Thứ 2〜Chủ nhật tuần này), `今月` (ngày 1〜cuối tháng này), `先月` (ngày 1〜cuối tháng trước). Nút khớp kỳ đang chọn sẽ active/sáng lên. |
| `#6` | `検索` | `-` | button | `-` | Lọc AND theo `#2`, `#3`, `#4`, `#47〜50`; reset cả 2 bảng (`#18`, `#33`) về trang 1. |
| `#7` | `クリア` | `-` | button | `-` | Reset toàn bộ về mặc định (`#2` trống, `#3` = `全ライバー`, `#4` = `先月`, `#47〜50` = tất cả), sort bảng `#18` về `開始日時` mới → cũ, và gọi tìm kiếm lại. |
| `#47` | `カテゴリー / Vライバー / 2.5次元V` | `-` | pulldown | `-` | *(v2 thêm)* Lọc theo loại liver **tại thời điểm giao dịch** (`#24`). Mặc định hiện `カテゴリー` = tất cả. |
| `#48` | `全サービス / ギフト / ウィスパー / 2ショットチケット消費 / クラス参加 / バックナンバー購入` | `-` | pulldown | `-` | *(v2 thêm)* Lọc loại giao dịch (`#26`). Mặc định `全サービス`. Chọn giao dịch familia (`クラス参加` hoặc `バックナンバー購入`) → **disable `#49` và `#50`** (chưa lọc, chờ nhấn `検索`). |
| `#49` | `配信状態 / 通常 / 2ショット / ファミリア限定` | `-` | pulldown | `-` | *(v2 thêm)* Lọc loại stream (`#25`). Mặc định `配信状態` = tất cả. Chọn 1 giá trị → loại bỏ giao dịch familia. |
| `#50` | `GP/P / GP / P` | `-` | pulldown | `-` | *(v2 thêm)* Lọc loại point (`#28`). Mặc định `GP/P` = tất cả. Chọn `GP` hoặc `P` → loại bỏ giao dịch familia. |

### 2.3. Khối Doanh thu trong điều kiện lọc (`#8〜#12`)
| No. | Value JP | Type | Chi tiết hành vi & Công thức |
| :---: | :--- | :--- | :--- |
| `#8` | `条件内の売上` / `{yyyy/mm/dd} 〜 {yyyy/mm/dd}` / `{điều kiện}` | label | Đơn vị `P` (không hiện yên). Phụ thuộc đầy đủ `#2, #3, #4, #47〜50` = tổng các dòng của bảng `#18`. Dòng phụ: `全ライバー・全利用者` hoặc mô tả điều kiện đang lọc (VD: `利用者：Mika で絞り込み中`). |
| `#9` | `報酬ポイント合計（P）` | label | `= #10 + #11 + #12`. Gồm P/GP (1GP = 1P) và Familia (1円 = 1P). Không gồm エール / ギフトガチャ / 宝箱. Thanh ngang hiển thị tỷ lệ 3 khoản (khoản = 0 không vẽ; tổng = 0 → thanh màu xám). |
| `#10` | `カラオケ以外ポイント（P）` | label | Tổng `P + GP` tiêu trong stream không phải karaoke (`1GP = 1P`). |
| `#11` | `カラオケポイント（P）` | label | Tổng `P + GP` tiêu trong stream karaoke (`1GP = 1P`). |
| `#12` | `ファミリア報酬P換算（P）` | label | Tổng tiền giao dịch familia (`クラス参加` + `バックナンバー購入`), quy đổi `1円 = 1P (×100%)`. |

### 2.4. Khối Point thưởng chưa quyết toán (`#13〜#17`)
| No. | Value JP | Type | Chi tiết hành vi & Công thức |
| :---: | :--- | :--- | :--- |
| `#13` | `未精算の報酬ポイント` / `{yyyy/mm/dd hh:mm} 時点` | label | Số dư P chưa quyết toán của toàn agency (giống `AD303 #6〜9`). Timestamp là thời điểm mở/tải lại màn. **Không thay đổi theo bộ lọc** (`検索条件に関係なく、現時点の残高を表示します`). Quy đổi `1GP = 1P`, familia `1円 = 1P`. |
| `#14` | `報酬ポイント合計（P）` | label | `= #15 + #16 + #17`. |
| `#15` | `カラオケ以外ポイント（P）` | label | Số dư point ngoài karaoke còn lại. |
| `#16` | `カラオケポイント（P）` | label | Số dư point karaoke còn lại. |
| `#17` | `ファミリア報酬P換算（P）` | label | Số dư doanh thu familia quy ra P còn lại. |

### 2.5. Bảng Chi tiết từng giao dịch (`#18〜#32`, `#51`)
> **Thứ tự cột chuẩn:** `#20` → `#21` → `#22` → `#23` → `#51` → `#24` → `#25` → `#26` → `#27` → `#28` → `#29` → `#30` → `#31`.

| No. | Value JP | Type | Chi tiết hành vi & Quy tắc |
| :---: | :--- | :--- | :--- |
| `#18` | `各取引の詳細` | label | Tiêu đề bảng. Giao dịch trong stream chỉ ghi nhận **sau khi stream kết thúc**. Mặc định sort `#20 開始日時` mới → cũ. 10 dòng/trang (`CMR23`). Không có kết quả hiển thị `CMMSG47` (`一致する検索結果はありません。`). |
| `#19` | `CSV出力` | button | Tải toàn bộ dòng khớp điều kiện lọc (mọi trang), đủ các cột như bảng (gồm rank, số P). Tên file: `{start_date}-{end_date}.csv` (`YYYY-MM-DD-YYYY-MM-DD.csv`). Khi 0 dòng → `disabled`. |
| `#20` | `開始日時` | label | Stream: giờ bắt đầu stream; Familia: thời điểm giao dịch (`yyyy/mm/dd hh:mm`). Click header toggle sort mới → cũ ⇔ cũ → mới. |
| `#21` | `終了日時` | label | Stream: giờ kết thúc stream; Familia: `ー`. Sort được; dòng `ー` luôn nằm ở cuối. |
| `#22` | `利用者` | label | 2 dòng: `{username}` và `({userID})`. Nếu là liver của agency mình → gắn nhãn `ライバー` cạnh tên + link sang `BC200`; ngược lại không nhãn, không link. |
| `#23` | `ライバー` | label | `{tên} ({ID})` → click sang `BC200`. Nếu liver đã rời agency → gắn nhãn `退所済み` cạnh tên. |
| `#51` | `ランク` | label | *(v2 thêm)* Rank của liver **tại thời điểm giao dịch** (VD: `S0`, `A1`, `A2`, `B1`). Không hiển thị `報酬率`. |
| `#24` | `カテゴリー` | label | `Vライバー` / `2.5次元V` — lấy **tại thời điểm giao dịch**. |
| `#25` | `配信状態` | label | `通常` / `2ショット` / `ファミリア限定`; không phải stream → `ー`. |
| `#26` | `サービス` | badge | `ギフト` / `ウィスパー` / `2ショットチケット消費` / `クラス参加` / `バックナンバー購入` (màu badge như `AS100`). Không có `エール` / `ギフトガチャ` / `宝箱`. |
| `#27` | `元ソース` | link | Stream: Stream ID → click sang `BF300` (`配信アーカイブ閲覧`). Không phải stream → `ー`. |
| `#28` | `GP/P` | label | `{n} P` hoặc `{n} GP`; giao dịch familia → `ー`. |
| `#29` | `カラオケ以外ポイント（P）` | label | P/GP tiêu trong stream không phải karaoke (`1GP = 1P`); không thuộc → `ー`. |
| `#30` | `カラオケポイント（P）` | label | P/GP tiêu trong stream karaoke (`1GP = 1P`); không thuộc → `ー`. |
| `#31` | `ファミリア報酬P換算（P）` | label | Tiền giao dịch familia (`1円 = 1P`, ×100%); không thuộc → `ー`. |
| `#32` | `全 N 件中 a〜b 件を表示 « ‹前 1 次› »` | pagination | Phân trang 10 dòng/trang (`CMR23`). |

### 2.6. Bảng Lịch sử thưởng (`#33〜#46`)
| No. | Value JP | Type | Chi tiết hành vi & Quy tắc |
| :---: | :--- | :--- | :--- |
| `#33` | `報酬履歴` | label | Record thưởng do Admin tạo ở `AD3031` — **CHỈ XEM**. Dòng phụ: `運営から事務所への報酬の記録です。期間（振込日）のみで絞り込みます。`. **Chỉ lọc theo `#4` trên `振込日` (`paid_on`)**, KHÔNG lọc theo `#2, #3, #47〜50`. Sort cố định `振込日` mới → cũ. 10 dòng/trang. Không có kết quả: `CMMSG47`. |
| `#34` | `CSV出力` | button | Tải toàn bộ lịch sử thưởng khớp kỳ `#4`. Tên file `{start_date}-{end_date}.csv` (như `AD303 #37`). Khi 0 dòng → `disabled`. |
| `#35` | `振込日` | label | Ngày admin chuyển tiền (`yyyy/mm/dd`) — `AD303 #10`. |
| `#36` | `報酬月` | label | Tháng tính thưởng (`yyyy/mm`) — `AD303 #11`. |
| `#37` | `報酬ポイント・合計` | label | `= #38 + #39 + #40` — `AD303 #12`. |
| `#38` | `報酬ポイント・カラオケ以外` | label | Point thưởng ngoài karaoke — `AD303 #13`. |
| `#39` | `報酬ポイント・カラオケ` | label | Point thưởng karaoke — `AD303 #14`. |
| `#40` | `報酬ポイント・ファミリア` | label | Point thưởng familia — `AD303 #15`. |
| `#41` | `報酬率` | label | Tỷ lệ thưởng (`%`) do admin nhập — `AD303 #16`. |
| `#42` | `報酬額・合計（円）` | label | `= #43 + #44 + #45` — `AD303 #17`. |
| `#43` | `報酬額・カラオケ以外（円）` | label | `floor(#38 × #41)` (làm tròn xuống) — `AD303 #18`. |
| `#44` | `報酬額・カラオケ（円）` | label | `floor(#39 × #41)` (làm tròn xuống) — `AD303 #19`. |
| `#45` | `報酬額・ファミリア（円）` | label | `floor(#40 × #41)` (làm tròn xuống) — `AD303 #20`. |
| `#46` | `全 N 件中 a〜b 件を表示 « ‹前 1 次› »` | pagination | Phân trang 10 dòng/trang (`CMR23`). |

---

## 3. PASS 2 — NON-UI RULES, SCREEN EVENTS & COMMONSPEC

### 3.1. Danh mục 12 Screen Events
| No. | Screen Event | Trigger Timing | Navigated Screen | Ghi chú | API Mapping |
| :---: | :--- | :--- | :---: | :--- | :---: |
| `1` | Init Display | Mở từ sidebar | `-` | Mặc định (`#2` trống, `全ライバー`, `先月`, `#47〜50` tất cả), sort `開始日時` mới → cũ, trang 1. | `1` |
| `2` | Init từ màn khác | Click user không phải liver mình ở `BF200` / `BF300` / `BF400` / `BG200` | `-` | Điền ID user vào `#2` rồi tìm luôn; các điều kiện khác mặc định (kỳ = `先月`). | `1` |
| `3` | Search | Nhấn `#6 検索` / `Enter` ở `#2` | `-` | Lọc AND, về trang 1 cả 2 bảng. | `1` |
| `4` | Đặt nhanh kỳ | Nhấn `#5` (`今日`/`昨日`/`今週`/`今月`/`先月`) | `-` | Điền kỳ vào `#4` + lọc ngay. | `1` |
| `5` | Clear | Nhấn `#7 クリア` | `-` | Về mặc định + sort mặc định + tìm lại. | `1` |
| `6` | Sort | Click header `#20 開始日時` / `#21 終了日時` | `-` | Đảo chiều sort (`ー` luôn ở cuối khi sort `#21`). | `1` |
| `7` | Đổi trang | `#32` / `#46` | `-` | Chuyển trang độc lập từng bảng. | `1` |
| `8` | CSV | Nhấn `#19` / `#34` | `-` | Tải file CSV tương ứng. | `2` |
| `9` | Xem liver | Click `#22` (liver mình) / `#23` | `BC200` | Chuyển sang chi tiết liver. | `-` |
| `10` | Xem archive | Click `#27` | `BF300` | Chuyển sang xem lại archive. | `-` |
| `11` | ホーム | Nhấn `ホーム` (`#1`) | `BB101` | Về trang chủ Agency. | `-` |
| `12` | Chọn サービス familia | Chọn `クラス参加` / `バックナンバー購入` ở `#48` | `-` | `#49`, `#50` chuyển `disabled` (chưa lọc, chờ nhấn `検索`). | `-` |

### 3.2. Quy tắc dùng chung (CommonSpec & Non-UI)
- **`[0] Screen Access & Lifecycle`:** F5 reload giữ trạng thái session Agency; kiểm tra trực tiếp URL có query param từ `BF200/BF300/BF400/BG200`; kiểm tra phân quyền URL khi user chưa đăng nhập hoặc cố đổi `agency_id` khác trong API.
- **`CMR14` (Datepicker):** Định dạng `yyyy/mm/dd`, múi giờ chuẩn `JST (UTC+9)`.
- **`CMR38` (Date Range):** Chặn chọn `開始日 > 終了日` trên giao diện lịch.
- **`CMR23` (Pagination):** 10 dòng/trang, hiển thị `全 N 件中 a〜b 件を表示 « ‹前 1 次› »`, disable `« / ‹前` ở trang 1 và `次› / »` ở trang cuối.
- **`[Empty State]` (`CMMSG47`):** Cả 2 bảng `#18` và `#33` khi không có dữ liệu đều hiển thị `一致する検索結果はありません。` và disable nút `CSV出力` tương ứng (`#19`, `#34`).
- **`[Error Handling]`:** Mất mạng (`CMMSG8`), lỗi server 500 (`CMMSG1`), hoặc gọi trái phép endpoint `/rewards` (`403 Forbidden`).

---

## 4. MA TRẬN LOGIC NGHIỆP VỤ CỐT LÕI (TIER 2 — 4 NHÓM)

| Nhóm Logic | Quy tắc chi tiết & Phạm vi kiểm thử |
| :--- | :--- |
| **1. Precondition & RBAC** | • Chỉ tài khoản **Agency** truy cập; mọi admin thuộc cùng 1 agency xem dữ liệu giống nhau.<br>• **Data Isolation theo thời điểm giao dịch:** Chỉ hiển thị giao dịch phát sinh khi liver đang ở trạng thái `所属済み` hoặc `退所申請中` thuộc agency hiện tại. Không hiển thị giao dịch trước khi gia nhập, sau khi rời đi, hoặc liver đang `申請中`.<br>• Liver `退所済み`: vẫn hiển thị giao dịch cũ lúc còn thuộc agency + gắn nhãn `退所済み` ở `#3` và `#23`; nếu gia nhập lại thì tiếp tục ghi nhận giao dịch mới.<br>• **Read-Only Enforcement:** Toàn bộ API ghi `/rewards` (`POST/PUT/DELETE/preview/statement`) phải trả về **`403 Forbidden`** cho Agency. |
| **2. Validation & Boundaries** | • `#4` Datepicker: luôn có giá trị (không có nút clear), chặn chọn ngày ngược (`CMR38`), tính biên bao gồm cả 2 đầu ngày theo JST.<br>• `#2` Tìm kiếm partial match không phân biệt hoa/thường (`200105` sẽ khớp cả `2001050`).<br>• `#48` chọn `クラス参加` hoặc `バックナンバー購入` → disable `#49` và `#50`. Ngược lại, chọn giá trị cụ thể ở `#49` hoặc `#50` → loại bỏ toàn bộ giao dịch familia.<br>• Giao dịch trong stream chỉ xuất hiện **sau khi stream kết thúc**.<br>• Nút CSV `#19` / `#34` bị `disabled` khi bảng tương ứng có 0 bản ghi. |
| **3. State Change & Calculations** | • **Quy đổi đơn vị:** `1GP = 1P`, Familia `1円 = 1P (×100%)`. Loại trừ hoàn toàn `エール`, `ギフトガチャ`, `宝箱`.<br>• **Tổng hợp khối `#8`:** `#9 = #10 + #11 + #12` (bằng tổng các dòng bảng `#18` khớp bộ lọc).<br>• **Kho P chưa quyết toán (`#13〜17`):** `#14 = #15 + #16 + #17`, độc lập hoàn toàn với bộ lọc. Tăng khi có doanh thu mới; giảm khi Admin tạo record `AD3031`; hoàn lại P cũ và trừ P mới khi sửa `AD3032`; hoàn lại P khi xóa record.<br>• **Bảng Lịch sử thưởng (`#33〜46`):** Chỉ lọc theo `#4` trên `振込日`. `#37 = #38 + #39 + #40`; `#43/#44/#45 = floor(point × 報酬率)` (làm tròn xuống từng mục); `#42 = #43 + #44 + #45` (tổng của các phần đã làm tròn xuống, không lấy `floor(#37 × #41)`).<br>• **Snapshot tại thời điểm giao dịch:** `#51 ランク` và `#24 カテゴリー` phải phản ánh đúng giá trị tại lúc phát sinh giao dịch, không đổi khi liver đổi rank/category sau này. |
| **4. System Feedback & Error Codes** | • Không có dữ liệu ở bảng `#18` / `#33`: `CMMSG47` (`一致する検索結果はありません。`).<br>• Thanh ngang tỷ lệ ở `#9`: ẩn phần có giá trị `0`; khi tổng `= 0` hiển thị thanh màu xám.<br>• Badge `#26 サービス` hiển thị đúng màu tương ứng chuẩn `AS100`.<br>• Gọi trực tiếp `/rewards` → HTTP `403`. |

---

## 5. PHẠM VI API (API SCOPE IDENTIFICATION)

| No. | Endpoint | Method | Phạm vi | Ghi chú kiểm thử |
| :---: | :--- | :---: | :---: | :--- |
| `1` | `/api/v1/agency/{agency_id}/revenue/` | `GET` | **In-Scope** | Trả dữ liệu khối `#8〜12`, khối `#13〜17`, bảng `#18` (phân trang, sort, filter) và bảng `#33` (phân trang, filter theo `振込日`). Cần test IDOR khi thay `{agency_id}` của agency khác. |
| `2` | `/api/v1/agency/{agency_id}/revenue/export/{table}` | `GET` | **In-Scope** | Xuất CSV cho bảng chi tiết giao dịch (`#19`) và bảng lịch sử thưởng (`#34`). Kiểm tra đầy đủ dòng (all pages), header, encoding và tham số `{table}` không hợp lệ. |
| `-` | `/rewards` (`POST` / `PUT` / `DELETE` / `preview` / `statement`) | `POST/PUT/DELETE/GET` | **In-Scope (Security 403)** | Bắt buộc kiểm thử âm tính (Negative Security Test): Agency gọi bất kỳ endpoint nào trong nhóm này đều phải trả về **`403 Forbidden`**. |

---

## 6. BẢNG Q&A CLARIFICATION (OPTION A / OPTION B)

| No. | Control / Logic `[No. Spec]` | Vấn đề chưa rõ trong Spec | Câu hỏi làm rõ | Phương án đề xuất | Giả định tạm thời khi viết TC | Trạng thái |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: |
| `Q1` | `[#48] サービス` & `[#49] 配信状態` / `[#50] GP/P` | Spec có ghi chú đề xuất (`⚠ đề xuất tự về 「すべて」`) khi `#49/#50` đang chọn giá trị rồi người dùng mới đổi `#48` sang giao dịch Familia (`クラス参加`/`バックナンバー購入`). | Khi `#49` hoặc `#50` đang có giá trị lọc rồi user chọn giao dịch Familia ở `#48`, UI có tự reset giá trị `#49/#50` về mặc định trước khi disable hay giữ nguyên giá trị hiển thị nhưng bỏ qua khi gửi request? | **Option A:** Tự động reset `#49` về `配信状態`, `#50` về `GP/P` ngay lập tức đồng thời chuyển sang trạng thái `disabled`.<br>**Option B:** Giữ nguyên giá trị đang chọn trên UI ở trạng thái `disabled`, và khi nhấn `検索` sẽ không gửi tham số `#49/#50` lên API. | Tạm giả định theo **Option A** (tự reset về mặc định rồi disable, đúng như ghi chú đề xuất trong Spec). | `Pending` |
| `Q2` | `[#19]` & `[#34]` `CSV出力` | Cả 2 nút CSV (bảng Chi tiết giao dịch `#19` và bảng Lịch sử thưởng `#34`) đều quy định cùng một cấu trúc tên file `{start_date}-{end_date}.csv` (`YYYY-MM-DD-YYYY-MM-DD.csv`). | Tên file tải về của `#19` và `#34` có giống hệt nhau hay nên phân biệt bằng prefix/suffix để tránh trùng/ghi đè khi agency tải cả 2 báo cáo cho cùng một kỳ? | **Option A:** Giữ nguyên `{start_date}-{end_date}.csv` cho cả 2 bảng theo đúng Spec hiện tại (trình duyệt tự thêm `(1)` nếu trùng).<br>**Option B:** Tách tên file rõ ràng, VD: `transactions_{start_date}-{end_date}.csv` và `rewards_{start_date}-{end_date}.csv`. | Tạm giả định theo **Option A** (bám sát Spec hiện tại `{start_date}-{end_date}.csv`). | `Pending` |
| `Q3` | `[#51] ランク` & `[#24] カテゴリー` | Spec yêu cầu BE lưu/trả `ランク` và `カテゴリー` tại thời điểm giao dịch. Chưa rõ cách hiển thị đối với dữ liệu lịch sử cũ (trước khi nâng cấp v2) nếu trường snapshot bị `NULL`. | Nếu bản ghi giao dịch cũ chưa lưu snapshot `ランク` / `カテゴリー` trong DB thì UI và CSV hiển thị như thế nào? | **Option A:** Hiển thị dấu `ー` khi giá trị snapshot là `NULL`.<br>**Option B:** Fallback lấy theo `ランク` / `カテゴリー` hiện tại của liver. | Tạm giả định theo **Option A** (hiển thị `ー` để không làm sai lệch lịch sử). | `Pending` |
| `Q4` | `[#2] 利用者名・ID` (Deep-link từ `BF200/BF300/BF400/BG200`) | Spec cảnh báo `#2` dùng partial match nên khi deep-link truyền ID `200105` vẫn có thể trả ra thêm user có ID chứa chuỗi đó (VD: `2001050`). | Khi điều hướng từ `BF200/BF300/BF400/BG200` sang `BH100`, hệ thống cố ý giữ partial match hay nên hỗ trợ exact match theo `user_id`? | **Option A:** Giữ nguyên cơ chế partial match điền vào ô `#2` như Spec mô tả (chấp nhận hiển thị thêm ID chứa chuỗi con).<br>**Option B:** Khi mở qua deep-link truyền param `user_id` riêng để lọc chính xác 1 user, chỉ khi user tự gõ vào `#2` mới dùng partial match. | Tạm giả định theo **Option A** (bám sát Spec: điền vào `#2` và tìm partial match). | `Pending` |
| `Q5` | `[#4] Datepicker` & `[#5] 今週` | Nút `今週` điền `Thứ 2 〜 Chủ nhật tuần này`. Nếu hôm nay là Thứ 4 thì ngày kết thúc sẽ là ngày trong tương lai; Spec chưa nêu rõ datepicker `#4` có chặn chọn ngày tương lai hay không. | Datepicker `#4` có cho phép chọn ngày trong tương lai (`> Hôm nay`) không, đặc biệt khi bấm `今週` hoặc `今月`? | **Option A:** Cho phép chọn ngày tương lai (để tương thích với `今週` = Thứ 2〜CN và `今月` = ngày 1〜cuối tháng), dữ liệu tương lai trả về 0 dòng.<br>**Option B:** Chặn chọn ngày tương lai trên lịch và cắt `今週`/`今月` đến tối đa là hôm nay. | Tạm giả định theo **Option A** (cho phép chọn ngày tương lai để khớp định nghĩa `今週`/`今月` trong Spec). | `Pending` |
| `Q6` | `[#8] 条件内の売上` (Dòng phụ `{điều kiện}`) | Spec chỉ đưa 1 ví dụ đơn lẻ (`利用者：Mika で絞り込み中`), chưa định nghĩa quy tắc nối chuỗi khi lọc đồng thời nhiều điều kiện (`#2`, `#3`, `#47`, `#48`, `#49`, `#50`). | Khi người dùng áp dụng đồng thời nhiều bộ lọc, dòng phụ `{điều kiện}` ở `#8` hiển thị theo thứ tự và ký tự phân cách nào? | **Option A:** Nối tuần tự theo thứ tự control trên UI bằng dấu `・` (VD: `ライバー：A・利用者：Mika・サービス：ギフト で絞り込み中`).<br>**Option B:** Chỉ hiển thị trạng thái tổng quát hoặc chỉ hiện tối đa `#2` và `#3`. | Tạm giả định theo **Option A** (nối các điều kiện đang active bằng `・`). | `Pending` |
| `Q7` | `[#27] 元ソース` (Link sang `BF300`) | Cột `#27` gắn link Stream ID sang màn xem lại archive `BF300`. Chưa rõ hành vi khi video archive đã hết hạn lưu trữ, bị xóa hoặc đang xử lý. | Khi stream không còn archive khả dụng, cột `#27` có còn dạng link hay chuyển sang text thường / hiện thông báo khi mở `BF300`? | **Option A:** Vẫn hiển thị dạng link Stream ID; khi click sang `BF300` sẽ hiển thị trạng thái/thông báo không có archive tại `BF300`.<br>**Option B:** Hiển thị dạng text thường (không click được) nếu archive không tồn tại. | Tạm giả định theo **Option A** (luôn gắn link theo Stream ID, xử lý empty archive tại `BF300`). | `Pending` |
| `Q8` | `[#19]` & `[#34]` (Định dạng nội dung CSV) | Spec chưa quy định chi tiết bảng mã ký tự (encoding) và định dạng giá trị số/đơn vị trong file CSV xuất ra. | File CSV xuất ra có dùng `UTF-8 with BOM` (tránh lỗi font tiếng Nhật trên Excel) và cột số liệu xuất dạng số thuần (`10000`) hay kèm đơn vị/dấu phẩy (`10,000 P`)? | **Option A:** Mã hóa `UTF-8 with BOM`, số liệu xuất dạng số thuần (không kèm `P`/`円`) để kế toán tính toán trực tiếp trên Excel; giá trị rỗng xuất `ー` hoặc trống.<br>**Option B:** Xuất nguyên văn chuỗi hiển thị trên UI (kèm dấu phẩy và đơn vị). | Tạm giả định theo **Option A** (`UTF-8 with BOM`, số thuần phục vụ đối soát Excel). | `Pending` |

---

## 7. CHECKLIST NGHIỆM THU TRỤ CỘT 1 (ACCEPTANCE GATES)

- [x] Đã phủ 100% các mục có số `[No.]` trong Spec (`#0` đến `#51` + tiêu đề `売上管理`).
- [x] Đã phủ đầy đủ các mục không có số `[No.]` (`[0] Screen Access & Lifecycle`, `[Common] Business Rules`, `CMR14/23/38`, `CMMSG47`, `[Empty State]`, `[Error Handling]`).
- [x] Đã bóc tách đầy đủ 4 nhóm Logic Nghiệp vụ Cốt lõi (Tier 2) và Phạm vi API (kèm Security 403 cho `/rewards`).
- [x] Bảng Q&A có đủ Option A / Option B kèm Giả định tạm thời cho toàn bộ 8 điểm cần làm rõ (`Q1`–`Q8`).
