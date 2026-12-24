# QUY CHUẨN THIẾT KẾ TEST CASE GIAO DIỆN THỦ CÔNG (UNIVERSAL MANUAL UI TEST CASE STANDARD)
## Trụ Cột 2: Động Cơ Thiết Kế Kiểm Thử Giao Diện 2 Tầng (Pillar 2)

> [!IMPORTANT]
> **Mục tiêu:** Tiếp nhận danh mục UI Controls, Ma trận Logic Tầng 2 và Bảng Q&A từ Trụ cột 1 ([01_core_spec_analysis_rule.md](01_core_spec_analysis_rule.md)); tự động tra cứu, nạp tri thức kiểm thử từ Thư viện Chuẩn hóa `UI_controls/`; áp dụng các bộ lọc tiết chế để chống lạm phát test case; và thiết kế bộ kịch bản kiểm thử giao diện thủ công chuẩn mực.
> - **Độc lập dự án (Project-Agnostic):** Áp dụng nhất quán cho mọi hệ thống phần mềm (Web B2B/B2C, Admin Portal, ERP, CRM, E-Commerce, Mobile Web) và đa ngôn ngữ.
> - **Chiến lược kiểm thử 2 tầng (Two-Tier UI Testing):**
>   + **Tầng 1 (Micro-Interaction & Input):** Nạp Viewpoints kỹ thuật từ thư viện `UI_controls/`.
>   + **Tầng 2 (Business Logic & System Integrity):** Hòa trộn trực tiếp logic nghiệp vụ, công thức tính toán và phân quyền từ Ma trận Tầng 2 vào dưới từng control tương ứng.

---

## 0. LUỒNG THỰC THI FLOW 4: GEN TESTCASE UI

> [!IMPORTANT]
> **PHÂN ĐỊNH RẠCH RÒI GIỮA RULE TIÊU CHUẨN & CÔNG CỤ THỰC THI:**
> - **Rule Tiêu chuẩn (Rule 02):** Định nghĩa cấu trúc 3 Section tuần tự, chuẩn bảng 13 cột, phân loại bắt buộc `Automation Feasibility`, tỷ lệ vàng ~80% Auto / ~20% Manual, quy chuẩn merge Title theo nhóm trên Google Sheet và bảo tồn công thức Dòng 1-7.
> - **Công cụ Thực thi (Guardrail Script):** `scripts/testcase_generator.py [MÃ] --type ui` là script chốt chặn tự động nạp `UI_controls/`, tính toán tỷ lệ, sinh đồng thời cả 2 đầu ra (2-in-1):
>   1. File Markdown `testcase_ui/[MÃ]_testcase.md` phục vụ chuẩn hóa script Automation Test (POM, DDT).
>   2. Tab `[MÃ]` trên Google Sheet phục vụ Manual Test (Đầy đủ Header Dashboard 7 dòng, ID công thức động, Auto-Merge cột Title theo nhóm control và merge hàng `UI & Functional`).
> - **Bắt buộc kèm Checklist Test Data & Preconditions:** Mọi lần gen testcase UI bắt buộc phải xuất mục **`Test Data & Preconditions cần chuẩn bị`** (tài khoản/role, bản ghi mẫu theo trạng thái, file upload mẫu, điều kiện môi trường/cấu hình) ngay trong file `testcase_ui/[MÃ]_testcase.md` và tóm tắt trực tiếp tại conversation sau khi hoàn thành để người dùng chuẩn bị trước khi run test.

*Cú pháp gợi ý:* `gen testcase UI [MÃ]`, `gen testcase [MÃ]`, `tạo kịch bản UI [MÃ]`.
*Công cụ tự động:* `scripts/testcase_generator.py [MÃ] --type ui`

```mermaid
flowchart TD
    Start4(["Lệnh: 'gen testcase UI [MÃ]'"]) --> Tool4["Kích hoạt: scripts/testcase_generator.py [MÃ] --type ui"]
    Tool4 --> In4["1. Auto-Discovery Nguồn Đầu Vào<br>• test_specs/[MÃ]_online.json hoặc [MÃ].json<br>• Q&A/[MÃ]_Q&A.md (Logic nghiệp vụ đã chốt)<br>• UI_controls/ (Quét control mapping: input, button, table...)<br>• TEST_CONFIG.md"]
    In4 --> Pipe4["2. Phân Bổ Section 3 Tầng Tuần Tự (Rule 02)<br>• Section 1: Điều hướng, Deep-link & Lifecycle<br>• Section 2: Main Controls, Filters, Table & Pagination<br>• Section 3: Modals, Popups, Validation & Non-functional"]
    Pipe4 --> Tag4["3. Phân Loại Automation Feasibility Bắt Buộc<br>• Khóa cứng tỷ lệ vàng: ~80% Auto và ~20% Manual<br>• Ghi rõ lý do với Manual-Only: (Visual, DB, UX)"]
    Tag4 --> Out4["4. Xuất Đồng Thời 2 Đầu Ra Chuẩn Hóa (2-in-1)<br>👉 1. File Markdown: testcase_ui/[Mã_màn]_testcase.md<br>👉 2. Google Sheet: Tab [MÃ] (Header 7 dòng, Formula ID, Auto-Merge Title)"]
```

---

## 1. KIẾN TRÚC PHÂN BỔ SECTION TUẦN TỰ (STRICT MULTI-SECTION PIPELINE)

Mọi bộ test suite giao diện bắt buộc phải được tổ chức thành 3 Section tuần tự:

```mermaid
flowchart TD
    S1["Section 1: [Common / Navigation]<br>• Menu điều hướng hệ thống (Sidebar/Topbar)<br>• Inbound Deep-link 8 bước (URL params)<br>• Khởi tạo layout & Screen Lifecycle (F5, Back)"]
    
    S2["Section 2: [Main Screen Controls]<br>• Tiêu đề trang / Breadcrumbs<br>• Khối bộ lọc tìm kiếm (Inputs, Dropdowns, Datepickers)<br>• Khối Thẻ Thống kê / KPI Summary Cards (8 Viewpoints)<br>• Nhóm Nút Bấm Thao tác (Search, Reset, Export)<br>• Bảng Dữ liệu (1 TC/cột Header) & Phân trang"]
    
    S3["Section 3: [Sub-Layouts / Modals Con / Popups]<br>• Popup xác nhận thao tác (Delete, Submit)<br>• Drawer bộ lọc nâng cao<br>• Dialog cảnh báo / Thông báo lỗi hệ thống"]
    
    S1 --> S2 --> S3
```

### 1.1. Section 1 - `[Common / Navigation]` (Bắt buộc ở đầu bảng):
- **Kênh 1: Menu Điều hướng Hệ thống:** Hiển thị mặc định, Active highlight theo URL, Hover, Điều hướng sang trang khác, Cuộn dọc độc lập, Phân quyền RBAC.
- **Kênh 2: Luồng Inbound Deep-Link kèm Tham số (8 Kịch bản Chuẩn):** Khi màn hình nhận params từ màn khác truyền sang qua URL (VD: `user_id`, `order_code`), bắt buộc phủ đủ:
  1. *Điều hướng thành công:* Mở đúng trang chi tiết với URL chứa query params hợp lệ.
  2. *Tự động điền dữ liệu (Auto-fill):* Các ô bộ lọc tiếp nhận chính xác giá trị từ tham số URL.
  3. *Tự động kích hoạt tìm kiếm (Auto-search):* Gọi API tìm kiếm và tải dữ liệu ngay khi mở trang.
  4. *Khớp dữ liệu kết quả:* Dữ liệu bảng hiển thị đúng các bản ghi khớp với tham số truyền vào.
  5. *Cập nhật khối thẻ KPI:* Các thẻ số liệu phản ánh đúng dữ liệu đã tìm kiếm.
  6. *Tham số không tồn tại / Không có dữ liệu:* Hiển thị thông điệp Empty State chuẩn mực hoặc báo 404 thân thiện.
  7. *Tham số rỗng / Thiếu tham số:* Báo lỗi hợp lệ hoặc redirect về trang danh sách cha.
  8. *Nút Back / Breadcrumb:* Quay về đúng trang cha và bảo lưu bộ lọc trước đó.
- **Screen Lifecycle:** Kiểm tra F5 Reload trang (bảo lưu dữ liệu tìm kiếm đang xem, không bị văng lỗi).

### 1.2. Section 2 - `[Main Screen Controls]`:
Bố trí tuần tự từ trên xuống dưới theo bố cục thực tế trên màn hình:
- Tiêu đề & Breadcrumbs $\rightarrow$ Bộ lọc $\rightarrow$ Thẻ KPI $\rightarrow$ Nút hành động $\rightarrow$ Bảng dữ liệu $\rightarrow$ Phân trang.

### 1.3. Section 3 - `[Sub-Layouts / Modals / Popups]`:
Bao phủ các modal thêm/sửa chi tiết, popup xác nhận thao tác hoặc dialog cảnh báo phát sinh từ Section 2.

---

## 2. CƠ CHẾ ÁNH XẠ VÀO THƯ VIỆN `UI_controls/` (ROUTING & PRUNING)

### 2.1. Giao Thức Quét Động Thư Viện `UI_controls/` (Dynamic Discovery — Single Source of Truth):

Thư mục `UI_controls/` là nguồn chuẩn duy nhất (Single Source of Truth) cho toàn bộ viewpoints kỹ thuật của các UI Control. Trước khi thiết kế testcase UI cho màn hình `[MÃ]`, bắt buộc thực hiện 3 bước:

1. **Bước 1 — Trích xuất Control từ Spec:** Quét toàn bộ trường `type`, `value_jp`, `details` trong `test_specs/[MÃ]_online.json` (hoặc `[MÃ].json`) để nhận diện đủ các loại control và hành vi xuất hiện trên màn hình.
2. **Bước 2 — Quét động thư mục `UI_controls/`:** Chạy `find UI_controls -name "*.md" | sort` để ánh xạ từng control xuất hiện trên màn hình sang các file `.md` tương ứng trong `UI_controls/`.
3. **Bước 3 — Đọc trực tiếp & Khai báo truy vết:** Đọc trực tiếp nội dung các file `.md` khớp để nạp viewpoint trước khi viết testcase, đồng thời khai báo danh sách file đã nạp tại dòng `### UI Controls Loaded: ...` trên Header của `testcase_ui/[MÃ]_testcase.md`.

### 2.2. Ranh Giới Cắt Tỉa & Tiết Chế (Strict Anti-Over-Pruning Boundary):

Để đảm bảo bảng test case vừa tinh gọn, vừa **tuyệt đối không bị cắt tỉa thiếu sót các kịch bản dùng chung quan trọng**, AI và QA bắt buộc tuân thủ ranh giới phân định sau:

1. **NHỮNG HẠNG MỤC ĐƯỢC PHÉP CẮT TỈA / TIẾT CHẾ (PERMITTED PRUNING):**
   - **Hover chuột vào chữ tĩnh / Label Text:** Tuyệt đối không viết test case rê chuột vào các đoạn text tĩnh, nhãn tiêu đề chỉ đọc (không phải hyperlink, tab hay button).
   - **Click chuột vào chữ tĩnh / Label Text:** Không viết ca click vào text tĩnh nếu text đó không mang tính tương tác (không mở modal, không trigger sự kiện, không điều hướng).
   - **Tiết chế Header Bảng dữ liệu (Table Header Optimization):** Chỉ tạo **01 Testcase/cột** để kiểm tra đồng thời: Tên cột hiển thị + Căn lề chuẩn (Chữ căn trái, Số/Tiền căn phải, Ngày/Status căn giữa). **CẤM** viết riêng ca font, color, hover, click cho từng Header nếu cột đó không có tính năng Sort hoặc Filter.
   - **Cắt tỉa các tính năng nâng cao không có trên Spec:** Nếu Dropdown trên Spec là dropdown tĩnh thông thường, bỏ qua search autocomplete, clear button `(x)` trong `06_Dropdown_Select_Box.md`; nếu Datepicker chỉ chọn ngày, bỏ qua time selection giờ/phút.

2. **NHỮNG HẠNG MỤC TUYỆT ĐỐI CẤM CẮT TỈA (STRICTLY FORBIDDEN TO OVER-PRUNE):**
   - **CẤM gom tóm tắt các control phức hợp:** Mọi control có nhiều viewpoint độc lập trong `UI_controls/` (như Pagination, Dropdown từng option, Export/Download, Datepicker, Table...) đều phải phủ đủ các viewpoint thực tế áp dụng trên Spec theo đúng file đã nạp động từ `UI_controls/`.
   - **CẤM bỏ qua các Common Rules (CMR) hệ thống:** Toàn bộ các quy tắc chung như Debounce chống double-click (`CMR15`), Rút gọn số trang `…` (`CMR23`), Ràng buộc dải ngày (`CMR38`), Empty State (`CMMSG47`), Giá trị trống vs số `0` (`CMR69`), Lỗi API 500 không hiện nhầm Empty State (`CMR70`), Loading spinner bắt buộc phải được thiết kế thành test case độc lập.
   - **CẤM nén nội dung ở màn hình lớn (`>= 25` items Spec) & CẤM Title dạng dải:** Với màn hình có từ `25` items Spec trở lên, **BẮT BUỘC** sinh file theo từng block/section tuần tự (dùng `Append` cho các block tiếp theo) để tránh hiện tượng viết nén/gộp ở các bảng cuối. **TUYỆT ĐỐI CẤM** đặt Title dạng dải (`[8〜12]`, `[35〜45]`) hoặc ghép (`[51] & [24]`), cấm gộp nhiều cột bảng / nhiều HTTP method (`POST/PUT/DELETE`) / nhiều màn nguồn deep-link (`BF200/BF300/BF400`) vào chung 1 dòng testcase.

---

### 2.3. QUY ƯỚC ĐẶC THÙ DỰ ÁN (PROJECT OVERRIDES — CommonSpec / CMR & CMMSG):

> [!NOTE]
> Toàn bộ viewpoint kỹ thuật của từng UI Control được nạp trực tiếp từ `UI_controls/` (Mục 2.1). Bảng dưới đây quy định các chuẩn đặc thù dự án (CommonSpec & Common MSG) cần hòa trộn cùng viewpoints từ `UI_controls/`:

| Mã Quy Chuẩn | Phạm vi áp dụng | Hành vi đặc thù bắt buộc kiểm thử |
| :---: | :--- | :--- |
| **`CMR14`** | Datepicker / Ngày giờ | Định dạng chuẩn `yyyy/mm/dd` (hoặc `yyyy/mm/dd hh:mm`), múi giờ **`JST (UTC+9)`**. |
| **`CMR15`** | Nút Submit / Search / Export | Chống double-click (Debounce): tạm thời vô hiệu hóa nút khi đang gọi API, kèm hiệu ứng Loading. |
| **`CMR23`** | Thanh phân trang (Pagination) | Mặc định `10 dòng/trang`, hiển thị `全 N 件中 a〜b 件を表示`, rút gọn dãy số trang bằng `…` tĩnh khi `> 7` trang (không click mở ô nhập số trang), tự reset về trang 1 khi tìm kiếm mới. |
| **`CMR38`** | Khoảng thời gian (Date Range) | Chặn chọn ngày ngược (`開始日 > 終了日`) ngay trên giao diện lịch và khi nhập tay. |
| **`CMR48`** | Text dài / Overflow | Chuỗi dài hoặc full-width JP tự động xuống dòng hoặc cắt `...` gọn gàng, không vỡ layout bảng. |
| **`CMR69`** | Giá trị trống vs số `0` | Ô không áp dụng hiển thị đồng nhất ký tự gạch ngang toàn giác `ー`; giá trị thực bằng `0` phải hiển thị rõ `0` (không thay bằng `ー` hoặc để trống). |
| **`CMR70`** | Lỗi API 500 & Timeout | Khi API trả 500 chỉ hiển thị `CMMSG1`, tuyệt đối không hiển thị nhầm Empty State `CMMSG47`; khi Timeout dừng spinner an toàn và cho phép Retry. |
| **`CMMSG47`** | Empty State | Khi tìm kiếm trả về 0 bản ghi: hiển thị `一致する検索結果はありません。`, ẩn thanh phân trang, disable nút Export tương ứng. |
| **`CMMSG8` / `CMMSG1`** | Mất mạng / Lỗi Server 500 | Hiển thị đúng thông báo lỗi chuẩn (`CMMSG8` khi Offline, `CMMSG1` khi HTTP 500), không lộ stacktrace. |
| **RBAC & Data Isolation** | Toàn hệ thống | Kiểm tra phân quyền giữa các vai trò (Admin / Agency / User), chặn truy cập chưa đăng nhập (`401`), chặn IDOR / API ngoài phạm vi quyền (`403`). |

---

### 2.4. QUY TRÌNH BẮT BUỘC ĐỌC & ĐỐI CHIẾU BỘ BA SHEET DÙNG CHUNG TRONG SPEC (CommonSpec, Common MSG, MSG):

Để triệt tiêu hoàn toàn nguy cơ bỏ sót (miss) các kịch bản kiểm thử dùng chung và đảm bảo tính chuẩn xác của thông điệp hệ thống, AI và QA bắt buộc phải tuân thủ quy trình tra cứu bộ ba sheet nền tảng trong tài liệu Spec:

```mermaid
flowchart LR
    SpecSheets["File Spec Dự Án<br>(Google Sheets / Excel)"] --> S1["1. Sheet 'CommonSpec'<br>(CMR01 - CMR68+)<br>Quy tắc kỹ thuật & hành vi"]
    SpecSheets --> S2["2. Sheet 'Common MSG'<br>(CMMSG1 - CMMSG60)<br>Mã lỗi & thông báo toàn cục"]
    SpecSheets --> S3["3. Sheet 'MSG'<br>(MSG1 - MSG242+)<br>Thông báo đặc thù nghiệp vụ"]
    
    S1 --> Mapping["Bảng Ánh Xạ Control ↔ CMR ↔ Message Code"]
    S2 --> Mapping
    S3 --> Mapping
    
    Mapping --> TestCases["Bảng Test Case Hoàn Chỉnh<br>(Steps rõ ràng + Expected nạp nguyên văn Message)"]
```

#### 1. Định nghĩa & Phạm vi của Bộ Ba Sheet Dùng Chung:
- **Sheet `CommonSpec` (Hệ thống Quy tắc Chung Toàn Hệ thống - CMR01 đến CMR68+):**
  + Quản lý toàn bộ định nghĩa tương tác chuẩn cho từng loại UI control và luồng xử lý hệ thống: `CMR01` (Infinite Scroll), `CMR02` (Search Box), `CMR03` (Label), `CMR04` (Proactive Input Blocking), `CMR05` (Multi-language), `CMR06` (Error Response), `CMR07` (Back Button & Unsaved Check), `CMR08`/`CMR13` (Dropdown), `CMR09`/`CMR11` (Input Form Initial/Edit), `CMR10`/`CMR66` (Upload Image/File & S3 flow), `CMR12` (CKEditor), `CMR14`/`CMR14A` (Datepicker & Format), `CMR15` (Submit Debounce), `CMR20` (Navigation Bar), `CMR23` (Web Pagination), `CMR24` (Checkbox), `CMR25` (Delete Button & Confirmation Modal), `CMR26` (Cancel Button), `CMR27` (Toggle Switch), `CMR29` (Timepicker), `CMR30`-`CMR34`/`CMR42`/`CMR43` (Email/ID/Password Validations), `CMR35` (Breadcrumb), `CMR36` (Sort), `CMR38` (Date Range Filter), `CMR39`/`CMR44` (Bottom Modal), `CMR40` (Tab Navigation), `CMR41` (Required Fields Validation), `CMR48` (Text Overflow Truncation), `CMR49` (Draft Button), `CMR61` (Number Count 1万), `CMR68` (Password Expiration Rule).
- **Sheet `Common MSG` (Hệ thống Mã Thông Báo Toàn Cục - CMMSG1 đến CMMSG60):**
  + Quản lý tập trung mọi chuỗi thông điệp dùng chung cho toàn bộ ứng dụng (Web Frontend, App, Web Admin):
    * **Lỗi Hạ tầng & HTTP Code:** `CMMSG1` (500 Internal Server Error: `予期しないサーバーエラーが発生しました。`), `CMMSG2` (503 Service Unavailable), `CMMSG3` (404 Not Found), `CMMSG4` (401 Unauthorized), `CMMSG5` (403 Permission Denied: `この操作を行う権限がありません。`), `CMMSG6` (400 Bad Request), `CMMSG7` (408 Timeout), `CMMSG8` (Network Error: `ネットワークエラー。接続を確認してください。`), `CMMSG10` (Session Expired).
    * **Thành công & Thất bại (CRUD Feedback):** Tạo (`CMMSG12`/`20`), Cập nhật (`CMMSG13`/`21`), Xóa (`CMMSG14`: `正常に削除されました。` / `CMMSG22`), Upload (`CMMSG15`/`23`), Lưu (`CMMSG17`: `正常に保存されました。` / `CMMSG25`), Gửi/Submit (`CMMSG18`/`26`).
    * **Giao diện & Xác nhận:** Loading (`CMMSG27`: `読み込み中、しばらくお待ちください...`), Xác nhận tiếp tục (`CMMSG28`: `本当に進みますか？`), Thoát khi chưa lưu (`CMMSG46`: `戻ってもよろしいですか？保存されていない変更は失われます。`), Trạng thái rỗng không có kết quả (`CMMSG47`: `一致する検索結果はありません。`), Lưu nháp (`CMMSG50`/`51`).
    * **Ràng buộc Dữ liệu & Input Form:** Ô bắt buộc trống (`CMMSG29`: `{Field}は空欄にできません。`), Sai format chung (`CMMSG30`), Sai giờ (`CMMSG31`-`35`), Sai ngày/Ngày ngược (`CMMSG36`-`40` trong đó `CMMSG39`: `{Field}の開始日は終了日より前でなければなりません。`), Giới hạn Min/Max (`CMMSG41`/`42`), Sai định dạng ảnh/file & dung lượng (`CMMSG43`-`45`), Giới hạn ký tự Max/Min (`CMMSG49`: `{Field}は文字数が多すぎます。{number}文字以内で入力してください。` / `CMMSG52`), Chỉ nhập số nửa độ rộng (`CMMSG54`: `半角数字のみ入力してください。`), Chỉ nhập chữ số nửa độ rộng (`CMMSG55`: `半角英字（a-z）と数字（0-9）のみ入力してください。`), Dữ liệu đã tồn tại (`CMMSG57`).
- **Sheet `MSG` (Hệ thống Thông Báo Nghiệp Vụ Riêng - MSG1 đến MSG242+):**
  + Quản lý các thông điệp đặc thù của từng chức năng/màn hình cụ thể: `MSG1` (Số điện thoại không hợp lệ), `MSG2` (Back khi chưa lưu), `MSG3`-`MSG5` (Giới hạn/format OTP), `MSG10` (Sai thông tin đăng nhập), `MSG12` (Email không hợp lệ), `MSG13` (Độ phức tạp mật khẩu), `MSG14`/`MSG15` (Email/ID đã tồn tại), `MSG16`/`MSG17` (Xác nhận xóa post/comment), `MSG20`/`MSG21` (Follow/Unfollow prompt), `MSG25` (Mật khẩu xác nhận không khớp), `MSG28` (Độ dài ID 6-15 ký tự)...

#### 2. Ma Trận Ánh Xạ Control ↔ CMR ↔ Message Code (Anti-Miss Traceability Matrix):

Khi bắt gặp bất kỳ control hoặc tương tác nào trên màn hình, AI/QA bắt buộc tra cứu và nạp đủ các kịch bản theo bảng ánh xạ chuẩn sau:

| UI Control / Nghiệp vụ trên Màn hình | Sheet `CommonSpec` (CMR) | Sheet `Common MSG` / `MSG` | Viewpoints & Kịch bản bắt buộc phủ đủ (Mandatory Coverage) |
| :--- | :--- | :--- | :--- |
| **Thanh Phân trang (Pagination)** | `CMR01`, `CMR23` | `CMMSG47`, `CMMSG2`, `CMMSG8` | Phủ đủ 10 viewpoints Mục 2.3.A: UI mặc định, Page Size, Điều hướng số trang & Next/Prev/First/Last, Khóa nút disabled tại trang 1/trang cuối, Biên 0 bản ghi (hiện `CMMSG47`), Biên 10 bản ghi, Biên 11 bản ghi phân trang, Reset về trang 1 khi lọc mới, Rút gọn dấu `…` khi > 7 trang, Xử lý URL tampering an toàn. |
| **Ô Tìm kiếm (Search Box)** | `CMR02`, `CMR04` | `CMMSG47`, `CMMSG54`, `CMMSG55` | Nhấn Enter tìm kiếm; Chặn Enter khi rỗng; Icon "X" xóa nhanh ký tự; Tìm kiếm một phần (partial match) không phân biệt hoa thường; Hỗ trợ mọi ký tự và Emoji; Không có kết quả hiển thị `CMMSG47: 一致する検索結果はありません。`. |
| **Ô Nhập Liệu Văn Bản & Số (Input Field / Textbox)** | `CMR04`, `CMR09`, `CMR11` | `CMMSG29`, `CMMSG49`, `CMMSG52`, `CMMSG54`, `CMMSG55` | Autofocus ô đầu tiên; Blocking UX chặn ký tự cấm trực tiếp trên UI; Bỏ trống ô bắt buộc báo `CMMSG29`; Quá độ dài báo `CMMSG49`; Nhập chữ vào ô số báo `CMMSG54`; Chứa ký tự cấm báo `CMMSG55`; Cắt tỉa (trim) khoảng trắng đầu và cuối chuỗi. |
| **Hộp Chọn Xổ Xuống (Dropdown / Pulldown)** | `CMR08`, `CMR13` | `CMMSG29` (nếu bắt buộc) | Hiển thị giá trị mặc định kèm mũi tên xổ xuống; **Click chọn từng option cụ thể**; Click ra ngoài tự đóng; Phụ thuộc động giữa các dropdown (Cascade dropdown) và auto-switch về giá trị hợp lệ. |
| **Bộ Chọn Khoảng Ngày & Giờ (Datepicker & Timepicker)** | `CMR14`, `CMR14A`, `CMR29`, `CMR38` | `CMMSG31`-`35` (Giờ), `CMMSG36`, `CMMSG37`, `CMMSG38`, `CMMSG39`, `CMMSG40` | Mở popup lịch trực quan; Định dạng chuẩn `YYYY/MM/DD` (hoặc `YYYY/MM/DD HH:MM`); Chặn chọn và nhập ngày Đến nhỏ hơn ngày Từ (`CMR38`) báo `CMMSG39: 開始日は終了日より前でなければなりません。`; Chặn ngày quá khứ/tương lai nếu nghiệp vụ cấm (`CMMSG37`/`40`); Trim space khi paste; Xóa trắng ô ngày tìm kiếm toàn thời gian. |
| **Nút Thao Tác Lưu / Gửi (Save / Update / Submit)** | `CMR15`, `CMR09` | `CMMSG27` (Loading), `CMMSG12`/`13`/`17`/`18` (Success), `CMMSG20`/`21`/`25`/`26` (Fail) | Validate toàn bộ form trước khi gọi API; Debounce chống double-click (`CMR15`); Hiển thị spinner/loading (`CMMSG27: 読み込み中、しばらくお待ちください...`); Thành công báo `CMMSG17: 正常に保存されました。` hoặc tương ứng; Thất bại báo lỗi rõ ràng. |
| **Nút Xóa Dữ Liệu (Delete Button)** | `CMR25` | `MSG16`/`17` hoặc `CMMSG28`, `CMMSG14`, `CMMSG22` | Click nút Xóa mở Modal popup xác nhận (`MSG16: この投稿を削除します。よろしいですか？` / `CMMSG28`); Bấm [Hủy] hoặc icon "X" đóng popup giữ nguyên dữ liệu; Bấm [Xác nhận] gọi API xóa, báo `CMMSG14: 正常に削除されました。` và tự động cập nhật lại danh sách; Báo `CMMSG22` nếu xóa thất bại. |
| **Nút Hủy / Quay Lại (Cancel / Back Button)** | `CMR07`, `CMR26` | `MSG2` / `CMMSG46` | Chưa sửa dữ liệu: Điều hướng quay lại ngay lập tức; Đã nhập/sửa dữ liệu: Hiển thị popup cảnh báo `MSG2` (`CMMSG46: 戻ってもよろしいですか？保存されていない変更は失われます。`); Chọn [Hủy] ở lại màn hình giữ nguyên input; Chọn [OK] thoát ra không lưu. |
| **Tải Lên Tệp & Ảnh (Upload Image / File)** | `CMR10`, `CMR66` | `CMMSG43` (Ảnh), `CMMSG44` (File), `CMMSG45` (Size), `CMMSG15`, `CMMSG23` | Resize client-side giữ tỷ lệ; Kiểm tra giới hạn dung lượng ({size}MB) báo `CMMSG45`; Sai đuôi file/ảnh báo `CMMSG43`/`CMMSG44`; Luồng signed URL S3; Thành công báo `CMMSG15`; Thất bại báo `CMMSG23`. |
| **Ngoại Lệ Toàn Cục & Mất Mạng (Global Exceptions & RBAC)** | `CMR06` | `CMMSG1` (500), `CMMSG2` (503), `CMMSG4` (401), `CMMSG5` (403), `CMMSG8` (Mạng), `CMMSG10` (Hết phiên) | Ngắt kết nối mạng báo `CMMSG8: ネットワークエラー。接続を確認してください。`; Lỗi máy chủ 500 báo `CMMSG1: 予期しないサーバーエラーが発生しました。` kèm nút thử lại; Hết phiên đăng nhập báo `CMMSG10` và redirect về trang Login; Không có quyền thao tác báo `CMMSG5: この操作を行う権限がありません。`. |
| **Rút Gọn Text Quá Dài (Text Overflow)** | `CMR17`, `CMR48` | - | Chuỗi văn bản/Tên người dùng vượt quá độ rộng vùng hiển thị tự động cắt tỉa bằng dấu ba chấm `…`; Di chuột (Hover) hiển thị tooltip toàn bộ nội dung. |

#### 3. Quy Tắc Bắt Buộc Khi Nạp Thông Điệp Vào Cột Expected (Strict Message Text Injection):
- **CẤM TUYỆT ĐỐI:** Viết kết quả mong đợi chung chung không có căn cứ (VD: *"Hiển thị thông báo lỗi"*, *"Báo thành công"*, *"Hiện popup cảnh báo"*).
- **BẮT BUỘC:** Mọi ca kiểm thử liên quan đến thông báo lỗi, popup xác nhận, hoặc phản hồi hệ thống đều phải trích xuất và nạp **MÃ ĐỊNH DANH + CHUỖI VĂN BẢN TIẾNG NHẬT/SPEC NGUYÊN VĂN** từ sheet `Common MSG` hoặc `MSG`:
  * *Ví dụ Bắt buộc nhập:* `1. Hiển thị thông báo lỗi CMMSG29: {Field}は空欄にできません。`
  * *Ví dụ Ngày ngược:* `1. Hiển thị thông báo lỗi CMMSG39: 開始日は終了日より前でなければなりません。`
  * *Ví dụ Empty State:* `1. Bảng dữ liệu hiển thị thông báo căn giữa CMMSG47: 一致する検索結果はありません。`
  * *Ví dụ Xác nhận xóa:* `1. Hiển thị popup xác nhận MSG16/CMMSG28: この投稿を削除します。よろしいですか？ kèm 2 nút [キャンセル] và [削除].`
  * *Ví dụ Xóa thành công:* `1. Hiển thị thông báo CMMSG14: 正常に削除されました。 và đóng popup, làm mới danh sách.`
  * *Ví dụ Thoát chưa lưu:* `1. Hiển thị dialog xác nhận CMMSG46 (MSG2): 戻ってもよろしいですか？保存されていない変更は失われます。`
  * *Ví dụ Lỗi mạng:* `1. Hiển thị thông báo lỗi CMMSG8: ネットワークエラー。接続を確認してください。`
  * *Ví dụ Lỗi 500:* `1. Hiển thị thông báo lỗi CMMSG1: 予期しないサーバーエラーが発生しました。 kèm nút 再試行.`

---

## 3. CHUẨN HÓA 8 VIEWPOINTS CHO THẺ SỐ LIỆU ĐỘNG (KPI / OVERVIEW CARDS)

Mọi thẻ tổng hợp số liệu động (Tổng tiền, Coin, Lượt xem...) bắt buộc phủ đủ 8 góc nhìn kỹ thuật:
1. `[UI]` Label tiêu đề thẻ hiển thị đúng theo thiết kế.
2. `[UI]` Định dạng text, font chữ, icon minh họa.
3. `[UI]` Tooltip giải thích ý nghĩa số liệu (nếu có).
4. `[Action]` Click vào thẻ (nếu thẻ có liên kết điều hướng sang chi tiết).
5. `[Calculation]` Công thức tính toán chính xác 100% theo định nghĩa trong Spec.
6. `[Format]` Định dạng phân cách hàng nghìn bằng dấu phẩy `,` (Thousand separator).
7. `[Boundary]` Hiển thị số `0` khi không có dữ liệu (tuyệt đối không để trống ô số liệu).
8. `[Reactivity]` Tự động tính toán lại tức thì khi thay đổi dải tìm kiếm (Search Filter).

---

## 4. QUY TẮC HÀNH VĂN & NẠP DỮ LIỆU THỰC TẾ (DATA INJECTION & COMPACT PHRASING)

1. **Tuyệt đối không dùng văn mẫu chung chung & Bắt buộc neo nguyên văn `Details` Spec (Verbatim Spec-Anchoring):**
   - Cấm viết: *"Nhập dữ liệu hợp lệ"*, *"Hiển thị thông báo lỗi"*, hoặc tự dịch tắt nhãn UI (VD: *"gộp ngày 15"*, *"hiển thị đúng..."*).
   - Trước khi viết testcase cho bất kỳ khu vực/bảng nào, **bắt buộc đọc nguyên văn 3 cột `No.`, `Value JP`, `Details` từ Spec** và đưa chính xác chuỗi hiển thị thực tế trên UI vào cột `Expected`.
   - **Gom `Title` theo cấp Bảng dữ liệu:** Với bảng nhiều cột, dùng **1 `Title` chung cho cả bảng** (VD: `[9] Bảng 振込依頼ごと`) để merge gọn 1 khối trên Google Sheet, đưa tên từng cột (`[9.7] Cột 振込依頼ID`, `[9.8] ...`) vào cột `Big item`. Trong `Steps` phải nêu rõ **các trạng thái dữ liệu mẫu cần quan sát**, và `Expected` trả lời 1-đối-1 cho từng trạng thái.
   - Bắt buộc thay bằng giá trị thực tế của Spec:
     + **Cột Steps:** Ghi rõ thao tác và dữ liệu cụ thể (`1. Nhập chuỗi 50 ký tự`, `1. Chọn Từ ngày = 2026/08/01`).
     + **Cột Expected:** Ghi rõ kết quả và mã lỗi nguyên văn (`1. Hiển thị thông báo lỗi CMMSG39: 開始日は終了日より前でなければなりません。`).
2. **Quy tắc hành văn tối giản, ngắn gọn (Compact Phrasing):**
   - Tuyệt đối không viết câu văn giải thích rườm rà, không dùng từ nối hay câu mô tả dài dòng.
   - **Cột `Title` (Nhóm kiểm tra tổng quát / Tên control theo cột `No.` trong Spec):**
     + Tiền tố số trong ngoặc vuông `[0]`, `[1]`, `[2]`,... **bắt buộc lấy chính xác từ cột `No.` trong tài liệu Spec**.
     + Case truy cập chung toàn màn hình: `[0] Kiểm tra truy cập màn hình` (hoặc theo No. của màn hình chung trong Spec).
     + Case theo từng phần tử UI: `[<No_trong_Spec>] <Tên control / Hành động tổng quát>` (VD: `[1] Kiểm tra Bread crumbs`, `[2] Search box`, `Label 投稿一覧`).
   - **Cột `Big item` (Mục kiểm tra con / Check item cụ thể):**
     + Đi thẳng vào mục kiểm tra ngắn gọn, không lặp lại tên control đã có ở Title (VD: `Check hiển thị`, `Check điều hướng breadcrumb`, `Kiểm tra nội dung trên label`, `Kiểm tra khi di chuyển chuột vào label`, `Kiểm tra khi click vào label`, `Kiểm tra thực hiện input data`, `Kiểm tra khi paste data`).
   - **Cột `Steps` (Thao tác ngắn):** Viết trực diện 1 thao tác thực tế:
     + Click/Điều hướng: `1. Click [Tên nút/link]`
     + Nhập liệu: `1. Thực hiện nhập ký tự là [chữ / số / ký tự đặc biệt / data có chứa space ở đầu / data có chứa space ở cuối]`
     + Paste: `1. Thực hiện paste chuỗi ký tự gồm [chữ, số, ký tự đặc biệt]`
     + Hover: `1. Thực hiện di chuyển chuột vào [Tên phần tử]`
   - **Cột `Expected` (Kết quả trực diện):** Trả lời thẳng trạng thái hệ thống:
     + Cho phép/Không cho phép: `1. Hệ thống cho phép nhập` / `1. Không cho phép người dùng click vào label`.
     + Điều hướng/Giữ nguyên: `1. Ở nguyên màn [Tên màn]` / `1. Di chuyển về màn [Tên màn]`.
     + Hiển thị: Ghi rõ nội dung hiển thị hoặc dạng con trỏ (`Hiển thị text [Tên]`, `Con trỏ chuột hiển thị dạng Text (I-beam)`).
3. **Tính nguyên tử (Atomic Test Case):**
   - Mỗi dòng testcase chỉ kiểm tra **duy nhất 01 ý độc lập** để dễ dàng chấm Pass/Fail và gắn Bug ID.
4. **Cột Pre-condition:**
   - Chỉ ghi ở ca truy cập màn hình đầu tiên (VD: `User là Admin đăng nhập thành công`).
   - Để trống (`-`) ở toàn bộ các ca kiểm tra giao diện bên dưới nếu không có điều kiện dữ liệu đặc thù.

---

## 5. QUY CHUẨN CẤU TRÚC BẢNG, QUY TẮC MERGE & CÔNG THỨC TÍNH (SPREADSHEET & MARKDOWN)

### 5.1. Quy Tắc Không Để Trống / Merge & Điền Đầy Đủ Thông Tin (No Blank Title & Big Item):
- **Tuyệt đối không bỏ trống cột `Title` và `Big item`:** Mọi dòng test case đều phải có đầy đủ thông tin phân cấp nhóm kiểm tra.
- **Quy chuẩn trong Markdown (.md):**
  + Bắt buộc phải **lặp lại đầy đủ giá trị** của `Title` và `Big item` trên từng dòng.
  + **Tuyệt đối không để trống, không dùng dấu ngoặc kép `"` hoặc ký hiệu viết tắt `...`** để đảm bảo khi copy sang Google Sheets hoặc filter/sort không bị mất ngữ cảnh dữ liệu.
- **Quy chuẩn hiển thị trên Google Sheets / Excel:**
  + Cột `Title` (Cột B): Được **merge ô theo toàn bộ phạm vi các dòng** thuộc cùng một control (hoặc cùng một `No.` trong Spec).
  + Cột `Big item` (Cột C): Được **merge ô theo các dòng cùng thuộc một nhóm kiểm tra con** (VD: merge các dòng kiểm tra nhập ký tự thành 1 khối `Kiểm tra thực hiện input data`).
- **Quy tắc dòng tiêu đề phân nhóm (Group Header Row):**
  + Dòng phân nhóm lớn (VD: `I. COMMON & NAVIGATION`, `II. MAIN CONTROLS`, `III. SUB-LAYOUTS / MODALS`) được merge từ **Cột B đến Cột Q** (hoặc B đến L), viết in hoa, bôi đậm, tô màu xám nhạt (`#F3F3F3` hoặc `#EFEFEF`).
  + **Cột A của dòng tiêu đề nhóm BẮT BUỘC ĐỂ TRỐNG** để không làm nhảy cóc bộ đếm ID tự động.

### 5.2. Cấu Trúc Bảng 18 Cột Chuẩn Trên Google Sheets / Excel:
Mỗi sheet test case chuẩn bao gồm 18 cột (từ cột A đến cột R), phân định rõ ràng giữa Khối Thiết Kế (Cột A:H) và Khối Thực Thi (Round 1 Cột I:M, Round 2 Cột N:R):

| STT | Tên cột | Ký hiệu | Ý nghĩa & Quy chuẩn điền khi Thiết Kế Test Case |
| :---: | :--- | :---: | :--- |
| 1 | **ID** | Cột A | Mã testcase tự sinh theo công thức động (VD: `[AE800-1]`, `[AE800-2]`). |
| 2 | **Title** | Cột B | Nhóm kiểm tra tổng quát theo `[No.]` Spec. **Merge theo phạm vi control.** |
| 3 | **Big item** | Cột C | Mục kiểm tra con / hành động cụ thể. **Merge theo nhóm thao tác.** |
| 4 | **Steps** | Cột D | Các bước thực hiện thao tác đánh số `1. ...`, `2. ...`. |
| 5 | **Pre-condition** | Cột E | Điều kiện tiên quyết (chỉ ghi ở ca đầu tiên, dưới để `-`). |
| 6 | **Expected** | Cột F | Kết quả mong đợi chi tiết (mã lỗi, chuỗi text, phản hồi UI, và trạng thái CSDL ngầm đối với action CRUD/Status theo [Rule 07](07_database_testing_rule.md)). |
| 7 | **Priority** | Cột G | Mức độ ưu tiên: `High` \| `Medium` \| `Low`. |
| 8 | **Automation Feasibility** | Cột H | **Khả năng tự động hóa (BẮT BUỘC ĐIỀN KHI THIẾT KẾ):** Phân loại kịch bản để sàng lọc bàn giao cho project automation `live2d` (Rule 05). Điền 1 trong 4 giá trị chuẩn hóa tại Mục 5.3. |
| 9 | **Round 1 (Result)** | Cột I | Kết quả thực thi Round 1 (`Pass`, `Fail`, `Impact`, rỗng = `Not Run`). **BẮT BUỘC ĐỂ TRỐNG KHI THIẾT KẾ.** |
| 10 | **Bug ID (R1)** | Cột J | Link hoặc mã Bug phát sinh ở Round 1. **BẮT BUỘC ĐỂ TRỐNG KHI THIẾT KẾ.** |
| 11 | **Status (R1)** | Cột K | Trạng thái xử lý lỗi (`Open`, `Fixed`, `Closed`, `Reopen`). **BẮT BUỘC ĐỂ TRỐNG KHI THIẾT KẾ.** |
| 12 | **Comment (R1)** | Cột L | Ghi chú thực thi, lý do fail ở Round 1. **BẮT BUỘC ĐỂ TRỐNG KHI THIẾT KẾ.** |
| 13 | **Note (R1)** | Cột M | Ghi chú nghiệp vụ / Cờ câu hỏi Q&A (`[Pending Q&A #1]` $\rightarrow$ `=> Confirmed: ...`). |
| 14 | **Round 2 (Result)** | Cột N | Kết quả thực thi Round 2 (`Pass`, `Fail`, `Impact`, `Not run`). **BẮT BUỘC ĐỂ TRỐNG KHI THIẾT KẾ.** |
| 15 | **Bug ID (R2)** | Cột O | Link hoặc mã Bug phát sinh ở Round 2. **BẮT BUỘC ĐỂ TRỐNG KHI THIẾT KẾ.** |
| 16 | **Status (R2)** | Cột P | Trạng thái xử lý lỗi Round 2. **BẮT BUỘC ĐỂ TRỐNG KHI THIẾT KẾ.** |
| 17 | **Comment (R2)** | Cột Q | Ghi chú thực thi Round 2. **BẮT BUỘC ĐỂ TRỐNG KHI THIẾT KẾ.** |
| 18 | **Note (R2)** | Cột R | Ghi chú bổ sung Round 2. **BẮT BUỘC ĐỂ TRỐNG KHI THIẾT KẾ.** |

### 5.3. Quy Chuẩn Giá Trị & Tỷ Lệ Vàng Của Cột `Automation Feasibility`:
Cột `Automation Feasibility` (Cột H) được thiết lập nhằm xóa bỏ hoàn toàn việc "đoán mò" khi chuyển giao sang Automation. Bắt buộc áp dụng 4 giá trị định danh chuẩn:

1. **`Auto-UI` (~40-50%):** Kịch bản luồng thao tác người dùng, navigation điều hướng, tương tác form, submit button, dialog/modal popup, thanh phân trang $\rightarrow$ Bàn giao để viết Page Object (`live2d/src/pages/`) và UI Spec (`live2d/tests/ui/`).
2. **`Auto-API` (~20-30%):** Kịch bản kiểm tra logic nghiệp vụ backend, HTTP status codes (200, 400, 401, 403, 404, 422), format dữ liệu JSON response, negative error responses $\rightarrow$ Bàn giao để viết API Client (`live2d/src/api/`) và API Spec (`live2d/tests/api/`).
3. **`Auto-Data` (~10%):** Kịch bản kiểm tra dữ liệu vi mô (min/max length, ký tự đặc biệt, trim space đầu/cuối, boundary số liệu) $\rightarrow$ Không viết test riêng lẻ mà gom thành mảng Data-Driven Testing (`live2d/src/test-data/` hoặc CSV).
4. **`Manual-Only` (~20%):** Kịch bản giữ nguyên kiểm thử thủ công, **BẮT BUỘC ghi rõ nguyên nhân trong ngoặc đơn**:
   - `Manual-Only (Visual)`: Thẩm mỹ vi mô, màu sắc, font, cỡ chữ, đổ bóng, pixel-perfect, animation chuyển cảnh.
   - `Manual-Only (Complex DB)`: Yêu cầu tiền đề can thiệp trực tiếp Database hoặc thay đổi trạng thái ngầm khi đang thao tác.
   - `Manual-Only (3rd-party)`: Rào cản bảo mật bên thứ 3 (CAPTCHA, Cloudflare Turnstile, OTP qua SMS điện thoại thực, 3D-Secure).
   - `Manual-Only (UX)`: Độ thuận tiện thao tác, cảm nhận trải nghiệm người dùng.

> [!IMPORTANT]
> **Quy Tắc Tỷ Lệ Vàng (Golden Ratio ~80/20):**
> Tổng số ca thuộc nhóm Automation (`Auto-UI` + `Auto-API` + `Auto-Data`) bắt buộc đạt khoảng **70% - 80%**, nhóm `Manual-Only` chiếm khoảng **20% - 30%**. Nghiêm cấm gán cứng 100% testcase là Auto hoặc 100% Manual.

### 5.4. Cấu Trúc Header Dashboard 7 Dòng & Công Thức Tính Tự Động:
Bố cục 7 dòng đầu trên Google Sheets được thiết kế cố định (Freeze rows 1-7) làm bảng thông số điều khiển (Dashboard):

```
Row 1: [Module Code: B1]
Row 2: Total created (B2) | % Executed (D2) | [Round 1 Header: I2:M2] | [Round 2 Header: N2:R2]
Row 3: Plan to exec (B3)  |                  | Pass | Fail | Impact | Not Run | Total (I3:M3 & N3:R3)
Row 4: (Dòng đệm phân cách)
Row 5: [Merged Header 2 tầng: A5:G6 merge dọc, I5:M5 Round 1 merge ngang, N5:R5 Round 2 merge ngang]
Row 6: [Sub-headers Round 1 & Round 2: Result | Bug ID | Status | Comment | Note]
Row 7: [Phân loại kiểm thử: UI & Functional (Merge B7:R7 hoặc B7:M7, cột A để trống)]
Row 8+: [Dữ liệu test cases bắt đầu từ Row 8]
```

#### Bảng Công Thức Chuẩn Xác (Formula Specifications):
1. **Ô B1:** Nhập mã màn hình / Module Code (VD: `AE800`, `BC200`). Dùng làm tiền tố cố định cho công thức cột A.
2. **Khối Thống kê Tổng quan (Info Block - B2, B3, D2):**
   - **Tổng ca tạo (B2):**
     ```excel
     =COUNTA(A8:A)
     ```
   - **Kế hoạch chạy (B3):**
     ```excel
     =B2
     ```
   - **% Tiến độ đã chạy (D2):** *(Định dạng ô: Percentage `%`)*
     ```excel
     =IF(M3 > 0, M3/B2, 0)
     ```
3. **Khối Thống kê Kết quả Round 1 (I3:M3):**
   - `Pass (I3)`: `=COUNTIF(I8:I, "Pass")`
   - `Fail (J3)`: `=COUNTIF(I8:I, "Fail")`
   - `Impact (K3)`: `=COUNTIF(I8:I, "Impact")`
   - `Not Run (L3)`: `=COUNTIFS(A8:A, "<>", I8:I, "Not run")`
   - `Total (M3)`: `=SUM(I3:L3)`
4. **Khối Thống kê Kết quả Round 2 (N3:R3):**
   - `Pass (N3)`: `=COUNTIF(N8:N, "Pass")`
   - `Fail (O3)`: `=COUNTIF(N8:N, "Fail")`
   - `Impact (P3)`: `=COUNTIF(N8:N, "Impact")`
   - `Not Run (Q3)`: `=COUNTIFS(A8:A, "<>", N8:N, "Not run")`
   - `Total (R3)`: `=SUM(N3:Q3)`
5. **Công thức sinh mã ID tự động tại ô A8 (kéo xuống):**
   ```excel
   =IF(OR(D8<>"",F8<>""),"["&TEXT($B$1,"##")&"-"&TEXT(ROW()-7-COUNTBLANK($F$8:F8),"##")&"]","")
   ```
   - **Nguyên tắc hoạt động:**
     + Chỉ sinh ID khi cột `Steps` (D) hoặc `Expected` (F) có dữ liệu; các dòng phân nhóm (Title group row) không có Steps/Expected nên sẽ tự động để trống ô ID.
     + Mã tiền tố lấy động theo ô `$B$1` (Module Code).
     + Số thứ tự tự động tăng tuần tự từ 1 và tự động trừ đi các dòng rỗng/merge ở cột Expected (`COUNTBLANK($F$8:F8)`) để đảm bảo số luôn liên tục không bị nhảy cóc: `[<Module_Code>-1]`, `[<Module_Code>-2]`, `[<Module_Code>-3]`,...

### 5.5. Quy Chuẩn Bảng Xuất Markdown (.md) Kèm Cột `Automation Feasibility`:
Khi xuất ra file tài liệu Markdown (`.md`) lưu tại thư mục `testcase_ui/`:
- **Cấu trúc bảng thiết kế bắt buộc gồm 8 cột:**
  ```markdown
  | ID | Title | Big item | Steps | Pre-condition | Expected | Priority | Automation Feasibility |
  ```
- **Cấu trúc bảng thực thi đầy đủ (khi có Round 1 / Round 2) gồm 18 cột:**
  ```markdown
  | ID | Title | Big item | Steps | Pre-condition | Expected | Priority | Automation Feasibility | R1 Result | Bug ID (R1) | Tester (R1) | Test Date (R1) | Note (R1) | R2 Result | Bug ID (R2) | Tester (R2) | Comment / Note (R2) | Evidence (R2) |
  ```
- **Quy tắc lặp lại thông tin:** Toàn bộ cột `Title`, `Big item` và `Automation Feasibility` trên mọi dòng phải được điền đầy đủ text nguyên vẹn (không để trống, không merge, không viết tắt).
- **Mã ID:** Hiển thị dưới dạng text tĩnh chính xác theo kết quả đã sinh (VD: `[AE800-1]`, `[AE800-2]`).

---

## 6. QUY CHUẨN THƯ MỤC & TÊN FILE LƯU TRỮ (STORAGE & FILE NAMING)
- **Thư mục lưu trữ bắt buộc:** `testcase_ui/`
- **Định dạng tên file chuẩn:** `testcase_ui/[Tên màn hình]_testcase.md` *(hoặc `testcase_ui/{{MODULE_PREFIX}}_testcase.md`)*
  - Ví dụ thực tế: `testcase_ui/AE800_testcase.md`, `testcase_ui/AP213_testcase.md`, `testcase_ui/AS100_testcase.md`.
- **Nghiêm cấm:** Tuyệt đối không lưu file test case tự do ở thư mục gốc (Root directory).

---

## 7. QUY CHUẨN NGHIỆM THU 3 CHỐT CHẶN (3-GATE QUALITY AUDIT)

Trước khi bàn giao bảng test case, AI bắt buộc tự đối soát:
1. **Chốt 1 (Structure & Scope - Phủ đủ Spec & 3 Sheet Dùng Chung):**
   - Đủ 3 Section chuẩn (Navigation, Main Controls, Modals); không sót bất kỳ `No.` nào trong Spec.
   - **Đã tra cứu đối chiếu bộ ba sheet nền tảng trong tài liệu Spec:** `CommonSpec` (CMR01-CMR68+), `Common MSG` (CMMSG1-CMMSG60) và `MSG` (MSG1-MSG242+) theo Ma trận Ánh xạ tại Mục 2.4 chưa?
2. **Chốt 2 (Pruning & Mandatory Common Controls & Message Injection):**
   - [ ] **Table Header:** Đã được gom đúng 1 TC/cột (Header text + Căn lề) chưa? Đã loại bỏ các ca hover/click vào chữ tĩnh/label text readonly chưa?
   - [ ] **Phân trang (Pagination):** Đã phủ đủ tối thiểu 8-10 viewpoints theo Checklist Mục 2.3.A & CMR01/CMR23 (Hiển thị mặc định, Page Size cố định/động, Chuyển trang, Disabled nút tại Trang 1/Trang cuối, 3 giá trị biên 0/10/11 bản ghi, Tự động Reset về Trang 1 khi search mới, Rút gọn `...` CMR23, URL Tampering) chưa? **CẤM gom tóm tắt 1-2 ca.**
   - [ ] **Dropdown:** Đã có test case click chọn từng option cụ thể trong dropdown chưa? Đã bao quát cascade auto-switch chưa?
   - [ ] **Datepicker:** Đã có CMR38 chặn ngày ngược (End < Start), báo đúng CMMSG39, format YYYY/MM/DD, trim space chưa?
   - [ ] **Nút Thao tác (Search/Reset/Export/Save):** Đã có Debounce CMR15, Loading state CMMSG27, Reset tự reload, CSV UTF-8 with BOM chưa?
   - [ ] **Nút Xóa / Nút Hủy:** Đã có popup xác nhận xóa (MSG16/CMMSG28), xác nhận thoát chưa lưu (MSG2/CMMSG46), thông báo xóa thành công CMMSG14 chưa?
   - [ ] **KPI Thẻ số liệu:** Đã phủ đủ 8 viewpoints (UI, format dấu phẩy, công thức, boundary 0, reactivity, role) chưa?
   - [ ] **Bảng & Empty State:** Đã có Data Mapping từng dòng (`<td>`), target `_blank`, và Empty state CMMSG47 khi 0 bản ghi chưa?
   - [ ] **Message Injection:** Toàn bộ cột Expected của các ca validation, popup xác nhận, thông báo thành công/thất bại, empty state và lỗi hệ thống đã nạp chính xác mã định danh kèm chuỗi văn bản tiếng Nhật nguyên văn từ `Common MSG` / `MSG` chưa? **TUYỆT ĐỐI CẤM dùng văn mẫu chung chung.**
3. **Chốt 3 (Execution Hygiene & Data Integrity & Automation Feasibility):**
   - [ ] **Automation Feasibility:** Đã phân loại 100% dòng testcase theo 4 giá trị chuẩn (`Auto-UI`, `Auto-API`, `Auto-Data`, `Manual-Only` kèm lý do: Visual, Complex DB, 3rd-party, UX)? Đã tuân thủ tỷ lệ vàng ~70-80% Auto và ~20-30% Manual chưa?
   - [ ] Toàn bộ các cột thực thi Round 1 & Round 2 đã để trống 100% khi thiết kế chưa?
   - [ ] Cột A của các dòng header nhóm có để trống để tránh nhảy cóc ID không?
   - [ ] Cột `Title` và `Big item` đã được merge chuẩn theo phạm vi control trên Sheets, hoặc lặp lại đầy đủ giá trị (no blank, không viết tắt) trên Markdown chưa?
   - [ ] Đã cài đặt chính xác các công thức Dashboard (B2, B3, D2, H3:L3, M3:Q3) và công thức động cột ID tại A8 chưa?
