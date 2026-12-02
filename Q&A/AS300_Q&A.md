# TÀI LIỆU BÓC TÁCH ĐẶC TẢ KỸ THUẬT & LÀM RÕ YÊU CẦU (SPEC ANALYSIS & CLARIFICATION REPORT)
## Màn hình: AS300 — Sales - Exchange Rate (`交換レート` / Tỉ giá quy đổi)
### Phạm vi phân tích: Toàn bộ màn hình AS300 (`[0]` đến `[10]`, API `GET/PUT /exchange/`, Quy tắc Master DB & Đối chiếu trực tiếp DEV)
### Áp dụng: Trụ Cột 1 ([Universal Spec Analysis & Clarification Rule - Rule 01](../Universal_Rules/01_core_spec_analysis_rule.md))

---

## BẢNG THÔNG TIN TỔNG QUAN ĐẶC TẢ (SPECIFICATION METADATA)

| Thuộc tính | Chi tiết |
| :--- | :--- |
| **Mã màn hình** | `AS300` |
| **Tên màn hình** | `Sales - Exchange Rate` / `交換レート` (`AS300_交換レート`) |
| **Phân hệ / Module** | Admin CMS (`Master Admin Portal`) — Cụm `14.1 Phân tích Doanh thu, Tỷ giá & Duyệt Yêu cầu Rút tiền` (`AS100`, `AS200`, `AS300`, `AS500`) |
| **URL Thực tế (DEV/STG)** | `https://admin-dev.surrealdolls.com/exchange-rate` · `https://admin-stg.surrealdolls.com/exchange-rate` |
| **Người tạo / Cập nhật Spec** | `Ly` · Created: `19/12` · Updated: `24/11/2026` *(+ bổ sung dòng 4 & khoá `PUT /exchange/` ngày `27/11/2026`)* |
| **Ngày rà soát & phân tích** | `01/12/2026` |
| **Nguồn Spec Google Sheets** | [Tab `AS300` (gid=1042835528)](https://docs.google.com/spreadsheets/d/1pxox5GcjOXwKadMnzOa765ptG2huPJSxCiWsrH0_h7Y/edit?gid=1042835528#gid=1042835528) |
| **Trạng thái Overview** | Spec: `Spec done` · BE: `Done` (`12/2`) · FE: `Done` (`12/2`) · TC: `Done` *(chưa có tab `AS300` trên Admin Master Sheet)* · Test: `WIP` (`12/1`) |
| **Nguồn Thiết kế / Prototype** | Figma: **Chưa có** · HTML mẫu: `Live2D/redesign/exchange_rate_standalone.html` · 外部設計: `gaibu_sekkei/交換レート_外部設計書.html` |
| **Tickets Backlog liên quan** | • Test: [`SURREALDOLLS-15166`](https://issoh.backlog.com/view/SURREALDOLLS-15166) (`Open`, Assignee: `Mume_ガー`, Due: `Dec 2, 2026`, Milestone: `0212 (T4) - Release`)<br>• BE: [`SURREALDOLLS-15164`](https://issoh.backlog.com/view/SURREALDOLLS-15164) (`WaitBuid(STG)-PM`, đã lên DEV & PASS Dev 30/11, chưa lên STG)<br>• FE: [`SURREALDOLLS-15165`](https://issoh.backlog.com/view/SURREALDOLLS-15165) (`Closed`, đã lên DEV & STG, PASS STG 27/11)<br>• Q&A Chốt Spec: [`SURREALDOLLS-14408`](https://issoh.backlog.com/view/SURREALDOLLS-14408) (`Closed` — chốt chỉ xem + khoá `PUT /exchange/` trả `403`)<br>• Bug BE liên quan: [`SURREALDOLLS-15472`](https://issoh.backlog.com/view/SURREALDOLLS-15472) (`Open` — khoá hoàn toàn `PUT /exchange/` cho cả role `マスター`), [`SURREALDOLLS-15311`](https://issoh.backlog.com/view/SURREALDOLLS-15311) (`Open` — Tech Debt helper fail-closed exchange rate) |
| **Liên kết chéo (Cross-Role)** | Master DB bảng `exchange` cấp tỉ giá cho: Admin (`AS100`, `AS200`, `AE800`), Mobile App (`K601`, `K6012`, `K9065`), phân quyền `AC400` |
| **Ngôn ngữ hiển thị chính** | Tiếng Nhật (`JA`) |

---

## I. KẾT QUẢ QUÉT ĐẶC TẢ 2 BƯỚC BẮT BUỘC (2-PASS SCANNING PROTOCOL)

```mermaid
flowchart TD
    Spec["Spec Tab AS300 + CommonSpec / Common MSG + Backlog 14408 / 15164 / 15165 / 15166"]
    
    Pass1["Pass 1: Quét 100% UI Controls có [No.]<br>• [0] Sidebar (売上管理 › 交換レート active)<br>• [1] Breadcrumb (ホーム › 売上管理 › 交換レート)<br>• [2] Title h1 (交換レート) & [3] Badge (閲覧のみ)<br>• [4] Note-bar thông báo cố định chỉ xem<br>• [5] Card Header (GOLD 交換レート) & [6] Mô tả khối<br>• [7] P/GP→G (type=1) · [8] G→P (type=2)<br>• [9] THIẾU TRONG BẢNG SPEC (G→円, type=6)<br>• [10] ファミリア売上報酬分配率 70% (type=3 — New 27/11)<br>• [-] Ràng buộc Read-only (0 input, 0 nút sửa/lưu, 0 filter/paging)"]
    
    Pass2["Pass 2: Quét Text / Logic KHÔNG CÓ [No.]<br>• [0] Screen Access, Init Display (API 1 GET /exchange/) & F5 Reload<br>• [Common-RBAC] Phân quyền AC400 & Khoá PUT /exchange/ trả 403<br>• [Common-MasterDB] Lưu bảng exchange, cấm hardcode, loại bỏ type 4/5/7/8<br>• [Empty/Missing Data] Xử lý khi API trả rỗng hoặc thiếu exchange_type<br>• [Error Handling] CMMSG1 (500), CMMSG4 (401), CMMSG5 (403), CMMSG8 (Network), CMMSG10 (Session)"]
    
    Spec --> Pass1
    Spec --> Pass2
    Pass1 --> Combine["Danh mục Kiểm thử Toàn diện AS300 (Full Scope Inventory)"]
    Pass2 --> Combine
```

---

### 1. Pass 1 — Danh Mục Đầy Đủ UI Controls Có Mã Số `[No.]`

| No. | Value JP (Spec) | Placeholder | Loại UI | Required | Quy tắc Hiển thị & Nghiệp vụ (Details) | Status Spec | Mapping API |
| :---: | :--- | :---: | :--- | :---: | :--- | :---: | :--- |
| `[0]` | `-` | `-` | `sidebar` | `-` | Sidebar chung (`sidebar.html`). Nhóm `売上管理` › mục `交換レート` ở trạng thái **active**. Thứ tự trong nhóm ghi trong Spec: `売上管理` (`AS100`) / `換金リクエスト` (`AS200`) / `交換レート` (`AS300`). *(⚠️ Thực tế DEV/STG đã đổi AS200 thành `振込管理` disabled — xem Q6)*. | `OK` | `-` |
| `[1]` | `ホーム › 売上管理 › 交換レート` | `-` | `breadcrumb` | `-` | Breadcrumb điều hướng:<br>• Click `ホーム` → Trang chủ Admin (`/`).<br>• Click `売上管理` → Màn `AS100` (`/sales/analysis-dashboard`).<br>• `交換レート` → Trang hiện tại (không click được). | `OK` | `-` |
| `[2]` | `交換レート` | `-` | `label` (`h1`) | `-` | Tiêu đề chính của màn hình (`h1`): Tỉ giá quy đổi. | `OK` | `-` |
| `[3]` | `閲覧のみ` | `-` | `badge` | `-` | Badge màu xám nằm bên phải tiêu đề (Chỉ xem): biểu thị màn hình chỉ đọc, không có thao tác chỉnh sửa. | `OK` | `-` |
| `[4]` | `交換レートはシステムで固定された値です。この画面では確認のみ可能で、変更はできません。` | `-` | `label (note-bar)` | `-` | Thanh ghi chú thông báo tỉ giá là giá trị cố định trong hệ thống, màn này chỉ xác nhận không thể thay đổi. | `OK` | `-` |
| `[5]` | `GOLD 交換レート` | `-` | `label` | `-` | Tiêu đề khối (card header): Tỉ giá quy đổi GOLD. | `OK` | `-` |
| `[6]` | `ライバー報酬（GOLD）の換算・交換に使用するレート` | `-` | `label` | `-` | Mô tả dưới tiêu đề khối: Tỉ giá dùng để quy đổi / trao đổi thù lao của liver (GOLD). | `OK` | `-` |
| `[7]` | `交換レート P/GP → G`<br>`1P = 1G`<br>`ライバーが受け取った P / GP を GOLD に換算` | `-` | `label` | `-` | **Dòng 1 — Tỉ giá P/GP → GOLD:**<br>• Hiển thị: `1P = {value}G` (đọc từ master `exchange_type = 1`, giá trị hiện tại: `1`).<br>• Dùng ở: BE quy đổi quà P/GP liver nhận trong livestream thành GOLD (`Input doanh thu` → `gold_balance` ở `K601` No.3). | `OK` | `GET /exchange/` (`exchange_type = 1`) |
| `[8]` | `交換レート G → P`<br>`1G = 1P`<br>`GOLD をポイントに交換` | `-` | `label` | `-` | **Dòng 2 — Tỉ giá GOLD → Point:**<br>• Hiển thị: `1G = {value}P` (đọc từ master `exchange_type = 2`, giá trị hiện tại: `1`).<br>• Dùng ở: `K601` No.6 (`gold_to_point`), `K6012` (đổi GOLD sang Point). | `OK` | `GET /exchange/` (`exchange_type = 2`) |
| **`[9]` *(Thiếu trong Spec)*** | *(`交換レート G → 円` / `1G = 1円` / `GOLD を日本円に換金`)* | `-` | `label` | `-` | **⚠️ LỖI THIẾU DÒNG TRONG BẢNG SPEC:** Bảng Item Definition nhảy từ No. 8 sang No. 10, bị mất dòng No. 9 (`exchange_type = 6`). Tuy nhiên Overview, Event (Mục 3), API (Mục 4), Quy tắc Master DB (Mục 5) và thực tế DEV đều có dòng 3 này (`1G = {value}円`, giá trị hiện tại `1`; dùng ở `K601` No.4, `K9065` No.10, `AS200` tính `源泉徴収税`). *(Xem Q2)*. | **Thiếu** | `GET /exchange/` (`exchange_type = 6`) |
| `[10]` | `ファミリア売上報酬分配率`<br>`70%`<br>`ファミリア売上のうちライバー報酬とする割合（固定）` | `-` | `label` | `-` | **Dòng 4 — Tỷ lệ phân chia doanh thu Familia (`New` 27/11/2026 — Kou yêu cầu):**<br>• Chỉ hiển thị 1 dòng cố định không tách `日本 / 日本外`, không có ô nhập / nút sửa.<br>• Đọc giá trị `exchange_type = 3` từ master DB, hiển thị dạng phần trăm (VD `0.7` → `70%`).<br>• Áp dụng cho Class Join / Backnumber / エール → 70% thành GOLD của liver.<br>• **⚠️ Thực tế DEV chưa có dòng này (xem Q1).** | **`New`** | `GET /exchange/` (`exchange_type = 3`) |
| `[-]` | `-` | `-` | `constraint` | `-` | Màn **KHÔNG** có ô input, **KHÔNG** có nút `編集` (sửa) / `保存` (lưu), **KHÔNG** có bộ lọc (filter) và **KHÔNG** có phân trang (pagination). | `OK` | `-` |

---

### 2. Pass 2 — Logic Ẩn, Thành Phần Không Có `[No.]` & Bộ Ba Sheet Dùng Chung (`CommonSpec`, `Common MSG`, `MSG`)

| Mã Định Danh | Thành Phần / Khối Logic | Phân Loại | Quy Tắc Kỹ Thuật & Nghiệp Vụ Chuẩn Hóa |
| :--- | :--- | :--- | :--- |
| **`[0] Screen Access & Lifecycle`** | Init Display (`Screen Event No.1`), URL & Reload | System Flow | • Mở màn hình từ Sidebar `売上管理 › 交換レート` (URL `/exchange-rate`) hoặc F5 reload trang → tự động gọi **API 1 (`GET /exchange/`)**.<br>• Render 3 tỉ giá (`exchange_type = 1, 2, 6`) + dòng `ファミリア売上報酬分配率` (`exchange_type = 3`).<br>• Không gọi `PUT /exchange/` trong bất kỳ tương tác nào của FE. |
| **`[Common-RBAC]`** | Phân quyền `AC400` & Khoá API `PUT /exchange/` | Security / RBAC | • Kiểm tra quyền truy cập màn hình `AS300` theo cấu hình vai trò `AC400` (tài khoản không có quyền bị ẩn menu / trả `403 CMMSG5`).<br>• **UPDATE 27/11/2026 (`SURREALDOLLS-14408`):** BE phải khoá hoàn toàn `PUT /exchange/` (**trả HTTP `403`** cho mọi role kể cả `マスター`) vì không còn màn hình nào dùng. *(Hiện đang mở bug [`SURREALDOLLS-15472`](https://issoh.backlog.com/view/SURREALDOLLS-15472))*. |
| **`[Common-MasterDB]`** | Nguồn chân lý duy nhất (Master DB) & Cấm Hardcode | Architecture / DB | • Toàn bộ tỉ giá lưu tại bảng `exchange` trong Master DB: seed sẵn `exchange_type = 1, 2, 6` với giá trị `1 / 1 / 1` và `exchange_type = 3` với giá trị `70%` (`0.7`).<br>• **Cấm hardcode:** Mọi tính năng quy đổi (Admin FE, BE, Mobile App) bắt buộc đọc động từ Master DB/API (VD đúng: `withdrawable_yen = gold_balance × value(exchange_type = 6)`, cấm ngầm hiểu `= gold_balance`). Khi dev cập nhật giá trị trong DB, `AS300` và mọi màn liên quan tự nhận giá trị mới không cần sửa code/build lại.<br>• **Ẩn các tỉ giá không còn dùng:** Tuyệt đối **KHÔNG hiển thị** trên UI các `exchange_type = 4` (Familia ngoài JP), `5` (Familia 円→P), `7` (G→USD), `8` (USD→JPY). |
| **`[Common-CMR]`** | Quy chuẩn CommonSpec áp dụng | Common Rules | `CMR03` (Label tĩnh, không tương tác, không tabable) · `CMR06` (Xử lý mã lỗi HTTP chung) · `CMR20` (Sidebar navigation) · `CMR35` (Breadcrumb) · `CMR48` (Text overflow). |
| **`[Empty / Error Handling]`** | Xử lý lỗi API & Trạng thái thiếu dữ liệu | Feedback | • Lỗi máy chủ 500 → **`CMMSG1`**: `予期しないサーバーエラーが発生しました。`<br>• Dịch vụ không sẵn sàng 503 → **`CMMSG2`**<br>• Chưa đăng nhập 401 → **`CMMSG4`** / Hết phiên → **`CMMSG10`**: `セッションの有効期限が切れました。再度ログインしてください。`<br>• Không có quyền 403 → **`CMMSG5`**: `この操作を行う権限がありません。`<br>• Mất mạng → **`CMMSG8`**: `ネットワークエラー。接続を確認してください。`<br>• Nếu response thiếu bản ghi `exchange_type` hoặc rỗng `[]`: không crash giao diện (xem **Q8**). |

---

## II. ĐỐI CHIẾU THIẾT KẾ & THỰC TẾ MÔI TRƯỜNG DEV 1:1 (DESIGN & LIVE CROSS-CHECK)

> **Lưu ý nguồn thiết kế:** Spec ghi rõ `Figma: chưa có`, bản mẫu HTML `Live2D/redesign/exchange_rate_standalone.html` không nằm trong repo QA local. Bảng dưới đối chiếu trực tiếp 1:1 giữa **Spec Tab `AS300`** với **môi trường DEV Admin thực tế** (`https://admin-dev.surrealdolls.com/exchange-rate`, ảnh chụp xác thực ngày `01/12/2026`).

| Mục No. | Nội dung trong Spec (`AS300`) | Thực tế trên DEV Admin (`01/12/2026`) | Đánh giá | Ghi chú Chi tiết |
| :---: | :--- | :--- | :---: | :--- |
| `[0]` | Sidebar `売上管理`: `売上管理` / `換金リクエスト` / `交換レート` (active) | `売上管理` / **`振込管理` (`disabled`)** / `交換レート` (`data-active="true"`) | `[Discrepancy]` | Tên AS200 trên DEV/STG là `振込管理` (`disabled`) theo chốt của Uyên ở `SURREALDOLLS-15165` (#16); Spec `AS300` No.0 chưa cập nhật tên này (**Q6**). |
| `[1]` | `ホーム › 売上管理 › 交換レート` | `ホーム > 売上管理 > 交換レート` (link `/` và `/sales/analysis-dashboard`, trang hiện tại disabled) | `[Matched]` | Khớp chính xác đường dẫn và hành vi điều hướng. |
| `[2]` | `交換レート` (`h1`) | `交換レート` (`<h1>`) | `[Matched]` | Khớp 100%. |
| `[3]` | `閲覧のみ` (badge xám bên phải tiêu đề) | `閲覧のみ` (kèm icon ổ khoá `tabler-icon-lock`) | `[Matched]` | Khớp 100%. |
| `[4]` | `交換レートはシステムで固定された値です。この画面では確認のみ可能で、変更はできません。` | Trùng khớp nguyên văn (kèm icon `info-circle`) | `[Matched]` | Khớp 100%. |
| `[5]` & `[6]` | `GOLD 交換レート` + `ライバー報酬（GOLD）の換算・交換に使用するレート` | Trùng khớp nguyên văn (kèm icon đồng xu `coin`) | `[Matched]` | Khớp 100%. |
| `[7]` | Dòng 1: `交換レート P/GP → G` / `1P = 1G` / `ライバーが受け取った P / GP を GOLD に換算` | Nội dung khớp 100% — **nhưng dòng mô tả bị rớt xuống dưới hộp `1P = 1G`** | `[UI Layout Bug]` | Dòng 2 và Dòng 3 hiển thị mô tả nằm **ngang bên phải** hộp giá trị, riêng Dòng 1 bị xuống dòng gây lệch thẳng hàng (**Q5**). |
| `[8]` | Dòng 2: `交換レート G → P` / `1G = 1P` / `GOLD をポイントに交換` | Khớp 100%, hiển thị nằm ngang gọn gàng | `[Matched]` | Khớp 100%. |
| `[9]` *(thiếu Spec)* | *(Thiếu trong bảng Item Definition; có ở Overview & Mục 5)* | Dòng 3 hiển thị: `交換レート G → 円` / `1G = 1円` / `GOLD を日本円に換金` | `[Spec Gap]` | DEV hiển thị đúng 3 tỉ giá (`1, 2, 6`), nhưng bảng Spec bị xóa sót mục No. 9 (**Q2**). |
| **`[10]`** | **Dòng 4 (`New` 27/11): `ファミリア売上報酬分配率` / `70%` / `ファミリア売上のうちライバー報酬とする割合（固定）`** | **KHÔNG HIỂN THỊ** (API `GET /api/v1/exchange/` chỉ trả 3 phần tử `type = 1, 2, 6`; UI chỉ có 3 dòng `<li>`) | **`[MISSING ON DEV]`** | BE `15164` & FE `15165` hoàn thành ngày 26/11 (trước yêu cầu 27/11 của Kou). Cần xác nhận phạm vi release `0212` (**Q1**). |
| `[-]` | Không có ô input, nút `編集`/`保存`, filter, pagination | `0` ô input, `0` nút sửa/lưu, `0` filter/pagination, `0` console error | `[Matched]` | Khớp 100% quy tắc chỉ đọc. |

---

## III. BÓC TÁCH MA TRẬN LOGIC NGHIỆP VỤ CỐT LÕI (BUSINESS LOGIC MATRIX — TIER 2)

### 1. Điều Kiện Tiên Quyết & Phân Quyền (`Precondition & RBAC`)
- **Truy cập màn hình `AS300`:** Chỉ tài khoản Admin được cấp quyền truy cập phân hệ `売上管理` / `交換レート` trong ma trận `AC400` mới thấy menu và gọi được `GET /api/v1/exchange/`.
- **Khoá thao tác ghi (`PUT /exchange/`):** Mọi vai trò Admin (bao gồm cả `マスター`) đều **không được phép** chỉnh sửa tỉ giá qua UI lẫn API (`PUT /api/v1/exchange/` phải trả `403 Forbidden`). Agency Portal và Mobile App User không có quyền truy cập endpoint Admin này.

### 2. Ràng Buộc Dữ Liệu & Quy Chuẩn Hiển Thị (`Validation & Boundaries`)
- **Lọc hiển thị theo `exchange_type`:**
  - **Hiển thị (4 dòng theo Spec mới nhất):** `exchange_type = 1` (`P/GP → G`), `2` (`G → P`), `6` (`G → 円`), `3` (`ファミリア売上報酬分配率`).
  - **Loại trừ tuyệt đối (không hiển thị):** `exchange_type = 4, 5, 7, 8`.
- **Quy tắc định dạng giá trị:**
  - `exchange_type = 1`: `1P = {value}G` (API trả `1.0` → hiển thị `1P = 1G`).
  - `exchange_type = 2`: `1G = {value}P` (API trả `1.0` → hiển thị `1G = 1P`).
  - `exchange_type = 6`: `1G = {value}円` (API trả `1.0` → hiển thị `1G = 1円`).
  - `exchange_type = 3`: chuyển đổi sang phần trăm `{value × 100}%` (VD `0.7` → `70%`).
- **Biên dữ liệu động:** Khi dev đổi giá trị trong Master DB (VD `1.5`, `0.8`, `0.75`), UI phải hiển thị đúng giá trị mới sau khi tải lại trang mà không cắt sai số thập phân hay vỡ bố cục hộp giá trị.

### 3. Biến Đổi Trạng Thái, Master DB & Tác Động Liên Màn Hình (`Master DB & Cross-Screen Flow`)

```mermaid
flowchart LR
    DB[("Master DB: Bảng exchange<br>type=1: 1 (P/GP→G)<br>type=2: 1 (G→P)<br>type=6: 1 (G→円)<br>type=3: 0.7 (Familia 70%)")]
    
    DB -->|"GET /api/v1/exchange/"| AS300["AS300: 交換レート<br>(Admin Chỉ xem — Read-only)"]
    DB -->|"type=1, 3, 6"| AS100["AS100 / AE800<br>Doanh thu & Thưởng GOLD"]
    DB -->|"type=6"| AS200["AS200: 振込管理<br>Payout & 源泉徴収税"]
    DB -->|"type=1, 2, 6"| K601["App K601 / K6012<br>Số dư GOLD & Đổi G→P"]
    DB -->|"type=6"| K9065["App K9065<br>Yêu cầu rút tiền sớm"]
    
    AdminPut["PUT /api/v1/exchange/"] -.->|"BỊ KHOÁ: 403 Forbidden<br>(SURREALDOLLS-14408 / 15472)"| DB
```

### 4. Phản Hồi Hệ Thống & Mã Lỗi (`System Feedback & Error Codes`)
- `GET /api/v1/exchange/` thành công: HTTP `200 OK`, trả về mảng JSON các object `{"id", "exchange_type", "value"}`.
- `PUT /api/v1/exchange/`: Bắt buộc trả HTTP `403` (`CMMSG5: この操作を行う権限がありません。`) cho mọi role.
- Lỗi phiên/quyền/mạng/server: `401` (`CMMSG4`/`CMMSG10`), `403` (`CMMSG5`), `500` (`CMMSG1`), mất mạng (`CMMSG8`).

---

## IV. BÓC TÁCH DANH MỤC API & PHẠM VI (API SCOPE IDENTIFICATION)

### 1. In-Scope (Bắt buộc kiểm thử cho `AS300`)

| No. | Method & Endpoint | Vai trò | Kỳ vọng theo Spec (`AS300` Mục 4) | Thực tế DEV (`01/12/2026`) |
| :---: | :--- | :--- | :--- | :--- |
| `1` | `GET /api/v1/exchange/` | Tải danh sách tỉ giá hiển thị trên `AS300` | Trả `200 OK` gồm các tỉ giá `exchange_type = 1, 2, 6` và `3` (`ファミリア売上報酬分配率`); không trả (hoặc FE lọc bỏ) `4, 5, 7, 8`. | Trả `200 OK` với 3 bản ghi: `[{"id":1,"exchange_type":1,"value":1.0},{"id":2,"exchange_type":2,"value":1.0},{"id":6,"exchange_type":6,"value":1.0}]` (**chưa có `exchange_type = 3`**). |
| `2` | `PUT /api/v1/exchange/` | Kiểm thử bảo mật / Negative API (đã khoá) | **UPDATE 27/11 (`SURREALDOLLS-14408`):** Bắt buộc trả `403 Forbidden` cho tất cả role (kể cả `マスター`). | Hiện mới chặn `403` cho `{3,4,5,7,8}`; role `マスター` vẫn gọi PUT được cho `{1,2,6}` → đang mở bug [`SURREALDOLLS-15472`](https://issoh.backlog.com/view/SURREALDOLLS-15472). |

### 2. Out-of-Scope
- Các màn hình/API tiêu thụ tỉ giá trên Mobile App (`K601`, `K6012`, `K9065`) và Payout Admin (`AS200` đang WIP) không thuộc phạm vi UI của `AS300` (chỉ kiểm tra tích hợp ở các ticket tương ứng của cụm Sales/GOLD).

---

## V. BẢNG Q&A CLARIFICATION TRỰC QUAN (OPTION A / OPTION B)

| No. | Control / Logic [No. Spec] | Vấn đề chưa rõ / mâu thuẫn trong Spec & DEV | Câu hỏi làm rõ gửi BA / PM / Dev | Phương án đề xuất (Options) | Giả định tạm thời khi viết TC | Trạng thái |
| :---: | :--- | :--- | :--- | :--- | :--- | :---: |
| `Q1` | `[10] ファミリア売上報酬分配率` (`exchange_type = 3`) | **Lệch Spec 27/11 vs Code DEV 26/11:** Spec thêm dòng 4 `ファミリア売上報酬分配率 70%` (`Status: New`), nhưng BE (`15164`) và FE (`15165`) mới làm 3 dòng (`1, 2, 6`), thậm chí BE PR #2549 còn bỏ seed type `3`. | Dòng 4 (`exchange_type = 3`, `70%`) có nằm trong phạm vi nghiệm thu của ticket test `SURREALDOLLS-15166` (Release `0212`) không? | **Option A:** Có — cần reopen/tạo task bổ sung BE (seed + trả `exchange_type = 3`) và FE (render dòng 4 `70%`) trước khi đóng `15166`.<br>**Option B:** Tách yêu cầu ngày 27/11 sang ticket/release sau; `15166` hiện tại chỉ nghiệm thu 3 dòng (`1, 2, 6`). | Tạm viết đầy đủ testcase cho **Option A** (cả 4 dòng theo Spec mới nhất) và gắn tag `[Pending Q&A #Q1]` cho dòng 4. | `Pending` |
| `Q2` | `[9] 交換レート G → 円` (`exchange_type = 6`) | **Thiếu dòng trong bảng Spec:** Bảng `2. Screen Item Definition` nhảy từ No. `8` thẳng sang No. `10`, bị xóa sót dòng No. `9` (`G → 円`), dù Overview, Mục 3, 4, 5 và DEV đều có. | BA có khôi phục lại dòng No. `9` (`交換レート G → 円` / `1G = 1円` / `GOLD を日本円に換金`) vào bảng Spec `AS300` để đồng bộ mapping không? | **Option A:** Khôi phục đầy đủ dòng No. `9` vào bảng Spec.<br>**Option B:** Giữ nguyên Spec, QA tự chuẩn hóa mã `[9]` khi thiết kế testcase. | Tạm giả định **Option A** (bổ sung `[9] 交換レート G → 円` vào bộ testcase). | `Pending` |
| `Q3` | `[10]` Định dạng `exchange_type = 3` trong Master DB | Spec Mục 5 ghi *"VD `0.7` → `70%`"* nhưng ở câu sau lại ghi *"seed giá trị = `70%`"*. Chưa chốt DB lưu số thập phân `0.7` hay số nguyên `70`. | Giá trị `value` của `exchange_type = 3` trong bảng `exchange` và API `GET /exchange/` lưu theo hệ thập phân (`0.7`) hay phần trăm (`70`), và làm tròn thế nào nếu đổi sang số lẻ (VD `0.725`)? | **Option A:** DB & API lưu số thập phân (`0.7`), FE nhân `100` và hiển thị `70%` (bỏ `.0` thừa, giữ tối đa 2 chữ số lẻ nếu có).<br>**Option B:** DB & API lưu trực tiếp `70`, FE chỉ ghép hậu tố `%`. | Tạm giả định **Option A** (`0.7` → `70%` khớp ví dụ trong Spec Mục 5). | `Pending` |
| `Q4` | `[7], [8], [9]` Định dạng số thập phân từ API | API DEV trả kiểu float (`"value": 1.0`) và UI hiển thị gọn `1P = 1G`. Spec chưa nêu rõ quy tắc hiển thị nếu DB đổi sang số thập phân (VD `1.5`, `0.75`, `1.2500`). | Khi `value` trong DB là số thập phân (VD `1.5`, `0.75`), UI hiển thị bao nhiêu chữ số thập phân và có bỏ số `0` vô nghĩa cuối không? | **Option A:** Loại bỏ các số `0` vô nghĩa sau dấu thập phân (`1.0` → `1`, `1.50` → `1.5`, `0.75` → `0.75`).<br>**Option B:** Luôn cố định 2 chữ số thập phân (`1.00`). | Tạm giả định **Option A** (khớp hành vi `1.0` → `1` hiện tại trên DEV). | `Pending` |
| `Q5` | `[7]` Layout Dòng 1 bị rớt mô tả trên DEV | Trên DEV thực tế, mô tả Dòng 2 và Dòng 3 nằm ngang bên phải hộp giá trị (`1G = 1P` / `1G = 1円`), riêng mô tả Dòng 1 (`ライバーが受け取った P / GP を GOLD に換算`) dài hơn nên bị rớt xuống dưới hộp `1P = 1G`. | Bố cục chuẩn của `exchange_rate_standalone.html` cho Dòng 1 là nằm ngang thẳng hàng với Dòng 2 & 3 hay cho phép xuống dòng? | **Option A:** Dòng 1 phải căn ngang hàng đồng nhất với Dòng 2 & 3 (log bug UI Minor để chỉnh CSS grid/flex width).<br>**Option B:** Chấp nhận flex-wrap tự xuống dòng theo thiết kế hiện tại. | Tạm giả định **Option A** (kiểm tra thẳng hàng 3/4 dòng theo chuẩn UI đồng nhất). | `Pending` |
| `Q6` | `[0]` Tên mục AS200 trên Sidebar | Spec `[0]` ghi thứ tự nhóm `売上管理`: `売上管理` / `換金リクエスト` / `交換レート`, nhưng DEV & STG hiển thị `振込管理` (`disabled`, tooltip `準備中`) theo chốt ngày 27/11 ở `15165`. | Xác nhận tên menu AS200 chuẩn trên Sidebar là `振込管理` (`disabled`) và cập nhật lại text Spec `[0]`? | **Option A:** Theo chốt mới nhất `15165`: `振込管理` (`disabled`, tooltip `準備中`), cập nhật Spec `[0]`.<br>**Option B:** Đổi lại thành `換金リクエスト`. | Tạm giả định **Option A** (`振込管理` disabled). | `Pending` |
| `Q7` | API `PUT /exchange/` khoá `403` (`SURREALDOLLS-15472`) | Spec Mục 4 yêu cầu BE khoá `PUT /exchange/` trả `403`, nhưng trên DEV hiện đang mở bug riêng `SURREALDOLLS-15472` (`Open`) vì role `マスター` vẫn gọi PUT được cho type `1, 2, 6`. | Khi thực thi `SURREALDOLLS-15166`, ca kiểm thử API `PUT /exchange/` (trả `403`) sẽ đánh `Fail` gắn link `SURREALDOLLS-15472` hay chờ `15472` fix xong mới test? | **Option A:** Đưa vào bộ testcase API/Security của `AS300`; khi run test trước khi `15472` fix thì ghi nhận `Fail` (link `SURREALDOLLS-15472`) để tracking xuyên suốt.<br>**Option B:** Tách hoàn toàn kiểm thử `PUT /exchange/` sang ticket `15472`. | Tạm giả định **Option A** (phủ đầy đủ trong bộ testcase `AS300`). | `Pending` |
| `Q8` | `[Empty / Error State]` Khi API lỗi hoặc thiếu `exchange_type` | Spec ghi *"Lỗi API → xử lý theo CommonSpec"*, chưa mô tả giao diện card khi `GET /exchange/` trả mảng rỗng `[]` hoặc thiếu 1 trong các `exchange_type`. | Khi `GET /exchange/` trả `500`/mất mạng hoặc thiếu 1 `exchange_type`, vùng card tỉ giá hiển thị như thế nào? | **Option A:** Lỗi 500 hiện `CMMSG1`, mất mạng hiện `CMMSG8`; nếu thiếu 1 `exchange_type` thì ô giá trị dòng đó hiển thị `"ー"` (không crash trang).<br>**Option B:** Ẩn toàn bộ card và chỉ hiển thị banner lỗi kèm nút tải lại. | Tạm giả định **Option A**. | `Pending` |
| `Q9` | `[Common-RBAC]` Phân quyền `AC400` cho `AS300` | Spec chưa liệt kê chi tiết danh sách role trong `AC400` được xem `AS300`. | Role nào trong `AC400` được phép xem `AS300` (chỉ role có tick quyền `売上管理` / `交換レート` hay mọi Admin)? | **Option A:** Tuân theo ma trận quyền `AC400`: chỉ role được cấp quyền `売上管理`/`交換レート` mới thấy menu và gọi được `GET /exchange/`, role không có quyền bị ẩn menu và nhận `403 CMMSG5` nếu truy cập trực tiếp.<br>**Option B:** Mọi tài khoản Admin đều xem được `AS300`. | Tạm giả định **Option A** (khớp ghi chú `auth-route.ts` đã lọc quyền ở `15165`). | `Pending` |
| `Q10` | Môi trường STG (`SURREALDOLLS-15164`) | FE `15165` đã lên STG (`Closed`), nhưng BE `15164` vẫn ở trạng thái `WaitBuid(STG)-PM` (chưa lên STG). | Khi test UAT STG cho `AS300`, có cần chờ BE `15164` deploy lên STG trước không? | **Option A:** Bắt buộc chờ BE `15164` deploy STG kèm chạy seed `1/2/6` (và `3` nếu chốt Q1) mới thực hiện UAT STG.<br>**Option B:** Test DEV trước theo `15166`, UAT STG chờ build STG. | Tạm giả định **Option B** (hoàn thiện TC & test DEV trước, theo dõi STG khi BE deploy). | `Pending` |

---

## VI. BỘ TIÊU CHÍ NGHIỆM THU ĐẦU RA (ACCEPTANCE GATES — RULE 01)

- [x] **Tiêu chí 1:** Đã quét và phân tích 100% các mục có số `[No.]` trong Spec `AS300` (`[0]` ~ `[10]`, đồng thời phát hiện và đánh dấu rõ lỗi thiếu mục `[9]` trên bảng Spec).
- [x] **Tiêu chí 2:** Đã phủ đầy đủ các mục không có `[No.]` (`[0] Screen Access & Init Display`, `[Common-RBAC]`, `[Common-MasterDB]`, `[Empty / Error Handling]`, `CommonSpec` & `Common MSG`).
- [x] **Tiêu chí 3:** Đã đối chiếu 1:1 toàn bộ nhãn/text/layout giữa Spec `AS300` với môi trường **DEV Admin thực tế** (`https://admin-dev.surrealdolls.com/exchange-rate`) và các ticket Backlog (`14408`, `15164`, `15165`, `15166`, `15472`).
- [x] **Tiêu chí 4:** Bảng Q&A Clarification gồm 10 câu hỏi trọng yếu (`Q1`–`Q10`), có đủ **Option A / Option B** và **Giả định tạm thời** sẵn sàng cho bước `gen testcase UI AS300` / `gen testcase API AS300`.
