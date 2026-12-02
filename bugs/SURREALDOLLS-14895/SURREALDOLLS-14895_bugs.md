# BÁO CÁO PHÂN TÍCH & KỊCH BẢN XÁC THỰC LỖI (BUG VERIFICATION & E2E RETEST SPEC)
## Ticket: [SURREALDOLLS-14895](https://issoh.backlog.com/view/SURREALDOLLS-14895) - Màn hình: `K205` (本人確認), `K601` (GOLD/Rút tiền), `AE700` (Admin eKYC)
### Môi trường xác thực: `DEV` (App Native Mobile Dev + Web GMO eKYC + Admin Dev) | Ngày lập: 30/11/2026
### Áp dụng: Quy chuẩn Trụ cột 6 (`Universal_Rules/06_bug_reporting_rule.md`) & Master Policy (`GEMINI.md`)

---

## 1. TỔNG QUAN TÌNH TRẠNG & BỐI CẢNH TICKET

- **Mã Ticket:** `[SURREALDOLLS-14895]`
- **Tiêu đề:** `[K205/K601][MB] - Cập nhật mapping trạng thái eKYC theo bộ mã auth_result / OCR_result mới của GMO (từ SURREALDOLLS-12330)`
- **Link Ticket & Comment chỉ đạo:** [SURREALDOLLS-14895#comment-856379910](https://issoh.backlog.com/view/SURREALDOLLS-14895#comment-856379910) (BA Uyên chốt kịch bản E2E gồm 8 case cho tester Nga).
- **Màn hình liên quan:**
  - `K205`: Màn hình 本人確認 trên Mobile App (Cài đặt → 本人確認).
  - `K601`: Màn hình GOLD trên Mobile App (Rút tiền / Yêu cầu chuyển khoản).
  - `AE700`: Màn hình Quản lý Người dùng chi tiết trên Admin Dev (`https://admin-dev.surrealdolls.com`), mục eKYC & OCR.
  - `GMO Webview / Result`: Trang kết quả thẩm định eKYC (`https://<domain-dev>/ekyc/gmo/result`).
- **Nền tảng & Thiết bị kiểm thử:**
  - 01 máy iOS thật (App Dev) + 01 máy Android thật (App Dev).
  - Web Admin DEV: `https://admin-dev.surrealdolls.com` (Tài khoản: `admin@admin.com` | `!Ch4ng3Th1sP4ssW0rd!1`).
- **Trạng thái hiện tại:** `Need Verify (Dev)` *(BA Huyền chuyển sang cho tester Nga vào sáng 30/11/2026 lúc 08:13)*.
- **Milestone:** `0212 (T4) - Release` | **Hạn chót (Due Date):** 30/11/2026 (Hôm nay).
- **Thời gian ước lượng (Est):** `0.50h` (30 phút).

---

## 2. NGUYÊN NHÂN GỐC (ROOT CAUSE) & QUÁ TRÌNH KHẮC PHỤC KỸ THUẬT

Trước đây khi tester Nga kiểm tra thực tế (ngày 19/11 & 23/11), ticket bị `REOPEN` liên tục do các lỗi ngầm sau:

1. **Lỗi 1 (19/11 - PR #6776):** Quá trình xác thực traildata eKYC của GMO (`_authenticate_traildata` tại `app/core/utils/gmo_util/ekyc.py`) dùng chung cấu hình service thay vì bộ cấu hình riêng cho Traildata API $\rightarrow$ Backend không lấy được kết quả thực tế, hệ thống luôn gán `status = 5` (chưa eKYC / 未実施).
2. **Lỗi 2 (20/11 - PR #6786):** Endpoint hằng số URL traildata (`GMO_EKYC_TRAILDATA_AUTH_URL`, `GMO_EKYC_TRAILDATA_GET_URL`) bị thiếu tiền tố `/v1` $\rightarrow$ Phát sinh lỗi `502 Bad Gateway` khi gọi API `POST /api/v1/users/ekyc/verify`.
3. **Lỗi 3 (27/11 - PR #6891 - ĐÃ FIX TRIỆT ĐỂ):** Sau khi ticket bảo mật SEC-91 ([SURREALDOLLS-12256](https://issoh.backlog.com/view/SURREALDOLLS-12256)) cập nhật `.dockerignore` loại trừ các file `*.pem`, Docker container khi build bị thiếu file chứng thư số `ekyc_gmo.pem`. Khi GMO gửi callback về, hàm `decode_callback_token()` tại `app/core/utils/gmo_util/ekyc.py:258` bị crash với ngoại lệ ngầm `GmoEkycConfigurationError` $\rightarrow$ Luồng xử lý kết quả bị đứt gãy hoàn toàn.
   - **Khắc phục:** Dev Hieupv và Namnh đã mount trực tiếp `./ekyc_gmo.pem:/app/ekyc_gmo.pem:ro` vào `docker-compose.yml` (DEV) và `docker-compose-stg.yml` (STG), bổ sung pre-flight check trong CI workflow và cập nhật 23 unit tests pass 100%.

---

## 3. CHUẨN BỊ TIỀN ĐIỀU KIỆN & DỮ LIỆU KIỂM THỬ (PRE-CONDITIONS)

1. **Thiết bị & Bản Build:**
   - 01 máy iOS thật và 01 máy Android thật cài đặt bản build Dev mới nhất.
   - Ghi lại số Build Dev trên màn hình trước khi bắt đầu test.
2. **Tài khoản kiểm thử:**
   - Chuẩn bị 4–5 tài khoản test độc lập chưa từng thực hiện eKYC (mỗi case dùng 1 tài khoản riêng để tránh nhiễm chéo dữ liệu).
   - Kiểm tra trên Admin Dev (`AE700`): Cột trạng thái eKYC của các tài khoản này phải là **`未実施` (Chưa thực hiện)**.
3. **Giấy tờ tùy thân:**
   - 01 giấy tờ tùy thân thật (bằng lái xe / thẻ My Number) để chụp ảnh rõ nét cho Case thành công.
   - 01 ảnh/vật thể che mờ để test Case trả NG.
4. **Màn hình đối soát song song:**
   - Mở sẵn trình duyệt máy tính đăng nhập Admin DEV (`https://admin-dev.surrealdolls.com`) vào trang chi tiết từng User để F5 kiểm tra ngay sau mỗi thao tác trên App.

---

## 4. MA TRẬN 8 KỊCH BẢN KIỂM THỬ E2E (THEO CHỈ ĐẠO CỦA BA UYÊN - COMMENT 856379910)

| Case | Tên Kịch Bản | Thao Tác Thực Hiện (Action Steps) | Kết Quả Kỳ Vọng (Expected Result) | Màn Hình Đối Soát |
| :---: | :--- | :--- | :--- | :--- |
| **Case 1** | **eKYC Thành công (Happy Path)** | 1. Đăng nhập App bằng **Tài khoản A** (chưa eKYC).<br>2. Mở `K205` → Nhấn 「eKYCを開始する」.<br>3. Thực hiện toàn bộ luồng GMO: chụp giấy tờ thật rõ nét, quét mặt, gửi dữ liệu.<br>4. Chờ màn hình kết quả.<br>5. Quay lại app, mở `K205`, sau đó mở `K601`.<br>6. Mở Admin Dev kiểm tra tài khoản A. | 1. Màn hình kết quả GMO hiện: **「本人認証が完了しました」**.<br>2. `K205`: Đổi sang trạng thái đã xác thực, **KHÔNG CÒN nút bắt đầu eKYC**.<br>3. `K601`: Trạng thái đã xác thực, **cho phép thực hiện rút tiền (GOLD)**.<br>4. Admin Dev (`AE700`): Trạng thái đổi thành **`認証済み`**. | GMO Webview,<br>App K205,<br>App K601,<br>Admin DEV |
| **Case 2** | **Hủy giữa chừng (Bấm X đóng màn GMO)** *(PM chốt 18/11)* | 1. Đăng nhập App bằng **Tài khoản B** (chưa eKYC).<br>2. Mở `K205` → Nhấn 「eKYCを開始する」.<br>3. Khi màn hình GMO đang mở (chưa chụp xong giấy tờ), bấm nút **X** (hoặc nút Back) để đóng màn GMO.<br>4. Quay về app, mở lại `K205`, sau đó mở `K601`.<br>5. Mở Admin Dev kiểm tra tài khoản B.<br>6. Bấm nút bắt đầu eKYC lần nữa trên `K205`. | 1. **KHÔNG HIỂN THỊ** màn hình 「本人確認ができませんでした」 *(Hành vi đúng: bấm X thì không đi qua màn kết quả)*.<br>2. `K205`: Không hiện hoàn thành, **VẪN CÒN nút 「eKYCを開始する」** (hoặc 「再度eKYCを開始する」) để làm lại.<br>3. `K601`: **CHƯA rút được tiền**.<br>4. Admin Dev: Giữ nguyên trạng thái **`未実施`**.<br>5. Nhấn lại nút eKYC → Mở lại màn hình GMO bình thường. | GMO Webview,<br>App K205,<br>App K601,<br>Admin DEV |
| **Case 3** | **GMO trả NG (偽造判定 / 認識失敗)** *(Thực hiện nếu tạo được)* | 1. Đăng nhập App bằng **Tài khoản C** (chưa eKYC).<br>2. Vào `K205` → Nhấn 「eKYCを開始する」.<br>3. Chụp giấy tờ mờ / bị che góc / không hợp lệ, gửi dữ liệu.<br>4. Quan sát màn hình kết quả, quay về app xem `K205`, `K601`, và đối chiếu Admin Dev. | 1. Màn hình kết quả: **KHÔNG HIỂN THỊ** 「本人認証が完了しました」.<br>2. `K205`: Không hiện đã xác thực, có nút **「再度eKYCを開始する」**.<br>3. `K601`: **CHƯA rút được tiền**.<br>4. Admin Dev: Hiển thị đúng mã lỗi GMO: **`偽造判定`** hoặc **`認識失敗`**.<br>*(Nếu môi trường sandbox/mock không tạo được NG thì ghi chú "Không tạo được NG")*. | GMO Webview,<br>App K205,<br>App K601,<br>Admin DEV |
| **Case 4** | **Đối chiếu tính nhất quán App ↔ Admin** | So sánh chéo trạng thái giữa Mobile App và Admin Dev từ dữ liệu của Case 1, 2, 3. | **Tính nhất quán 100%:** Tuyệt đối không có trường hợp trên App hiển thị đã xác thực mà Admin không phải `認証済み`, hoặc ngược lại Admin báo `認証済み` mà App vẫn báo chưa hoàn tất. | App K205,<br>Admin DEV |
| **Case 5** | **Mở lại Link kết quả ở trình duyệt khác / Tab ẩn danh** | 1. Sau khi Case 1 thành công, copy URL màn hình kết quả (dạng `https://<domain dev>/ekyc/gmo/result...`).<br>2. Dán và mở URL đó trên trình duyệt khác hoặc cửa sổ ẩn danh (Incognito). | Màn hình hiển thị: **「本人確認ができませんでした」**, **TUYỆT ĐỐI KHÔNG HIỂN THỊ 「完了」**. | Trình duyệt Web |
| **Case 6** | **Tự sửa tham số URL query để giả mạo thành công** | Mở trình duyệt web bất kỳ, truy cập trực tiếp URL giả mạo:<br>`https://<domain dev>/ekyc/gmo/result?state=success&verified=true` | Màn hình hiển thị: **「本人確認ができませんでした」**, **TUYỆT ĐỐI KHÔNG HIỂN THỊ 「完了」**. | Trình duyệt Web |
| **Case 7** | **Tải lại màn hình kết quả sau 2 phút (Hết hạn phiên)** | Ở màn hình kết quả của Case 1, giữ nguyên màn hình và đợi quá **2 phút**, sau đó bấm Tải lại trang (F5 / Reload). | Màn hình hiển thị: **「本人確認ができませんでした」** *(Kết quả chỉ lưu trữ tạm trong 2 phút)*.<br>Trạng thái thật trên App (`K205`) và Admin Dev vẫn bảo toàn là **`認証済み`**. | GMO Webview,<br>App K205,<br>Admin DEV |
| **Case 8** | **Lặp lại xác thực chéo trên hệ điều hành còn lại (iOS ↔ Android)** | Sử dụng tài khoản mới, lặp lại toàn bộ luồng của **Case 1** và **Case 2** trên thiết bị thứ hai (iOS nếu ban đầu test Android, hoặc Android nếu ban đầu test iOS). | Kết quả hiển thị và tính đồng bộ trên thiết bị thứ hai khớp 100% với đặc tả kỳ vọng của Case 1 và Case 2. | Thiết bị thứ hai |

---

## 5. CHECKLIST ẢNH BẰNG CHỨNG BẮT BUỘC (EVIDENCE CHECKLIST)

Khi thực thi kiểm tra, bắt buộc lưu ảnh chụp có viền Highlight 3px vào thư mục `evidence/SURREALDOLLS-14895/`:

- 📸 `evidence_14895_case1_gmo_success.png`: Ảnh màn kết quả GMO hiện 「本人認証が完了しました」.
- 📸 `evidence_14895_case1_k205_verified.png`: Ảnh màn K205 app đã xác thực (mất nút bắt đầu).
- 📸 `evidence_14895_case1_k601_withdraw_allowed.png`: Ảnh màn K601 app cho phép rút tiền.
- 📸 `evidence_14895_case1_admin_verified.png`: Ảnh Admin Dev tài khoản A trạng thái 認証済み.
- 📸 `evidence_14895_case2_k205_cancel_still_open.png`: Ảnh màn K205 sau khi bấm X vẫn còn nút làm lại.
- 📸 `evidence_14895_case2_admin_unexecuted.png`: Ảnh Admin Dev tài khoản B vẫn là 未実施.
- 📸 `evidence_14895_case5_reopen_url_blocked.png`: Mở lại URL ở tab ẩn danh báo 本人確認ができませんでした.
- 📸 `evidence_14895_case6_query_spoof_blocked.png`: Link sửa query param báo 本人確認ができませんでした.
- 📸 `evidence_14895_case7_reload_after_2min_expired.png`: F5 sau 2 phút báo 本人確認ができませんでした.

---

## 6. MẪU COMMENT BACKLOG CHUẨN SẴN SÀNG CHO TESTER (READY-TO-USE)

> [!CAUTION]
> **Tuân thủ Red Line Rule 10:** Agent TUYỆT ĐỐI không tự ý đổi trạng thái ticket trên Backlog. Tester Nga vui lòng copy mẫu comment dưới đây dán vào Backlog sau khi hoàn tất kiểm tra trên máy thật.

### 🟢 MẪU 1: KẾT QUẢ PASS 100% (RESOLVED)

```markdown
【Retest Result】: PASS (DEV) - SURREALDOLLS-14895
■ Môi trường & Thiết bị:
- Thiết bị iOS: iPhone [Tên_máy], iOS [Version], App Dev Build [Số_build]
- Thiết bị Android: [Tên_máy], Android [Version], App Dev Build [Số_build]
- Admin DEV: https://admin-dev.surrealdolls.com
- Backend: develop (Đã bao gồm PR #6891 mount ekyc_gmo.pem)

■ Kết quả kiểm thử E2E (8 Case theo comment @Mume_ウエン):
1. Case 1 (eKYC thành công): GMO hiện 本人認証が完了しました; K205 mất nút eKYC; K601 cho phép rút tiền; Admin DEV cập nhật 認証済み. -> PASS
2. Case 2 (Bấm X hủy giữa chừng): Không hiện màn lỗi xác thực; K205 giữ nút eKYCを開始する; K601 chưa rút được tiền; Admin DEV giữ 未実施; bấm lại mở GMO bình thường. -> PASS
3. Case 3 (GMO trả NG): K205 hiện nút 再度eKYCを開始する; Admin DEV hiện đúng mã NG. -> PASS
4. Case 4 (Đối chiếu App ↔ Admin): Đồng bộ trạng thái 100%, không lệch pha. -> PASS
5. Case 5 (Mở URL kết quả tab ẩn danh): Hiện 「本人確認ができませんでした」. -> PASS
6. Case 6 (Giả mạo query URL state=success): Chặn hiển thị thành công, hiện 「本人確認ができませんでした」. -> PASS
7. Case 7 (F5 sau 2 phút): Màn hình web hết hạn hiện 「本人確認ができませんでした」; trạng thái App & Admin vẫn bảo toàn 認証済み. -> PASS
8. Case 8 (Kiểm tra chéo iOS & Android): Cả 2 nền tảng hoạt động đồng nhất. -> PASS

■ Trạng thái đề xuất: Resolved
■ Actual Time: 0.5h

@Mume_ウエン @Mume_フエン Em gửi kết quả retest E2E trên DEV đã PASS toàn bộ 8 case nhé ạ!
```

---

### 🔴 MẪU 2: KẾT QUẢ FAIL (REOPEN NẾU PHÁT SINH LỖI)

```markdown
【Retest Result】: FAIL (DEV) - REOPEN
■ Thiết bị & Build: [Tên máy / Build Dev]
■ Vấn đề phát sinh:
- Tại [Case X]: [Mô tả chi tiết sai lệch giữa Actual và Expected]
  + Expected: [Kỳ vọng theo spec]
  + Actual: [Thực tế hiển thị / API trả về]
- Lỗi hiển thị App / Màn kết quả / Admin: [Chi tiết]

■ Phân công xử lý:
- Nếu lỗi hiển thị App (K205 / K601) -> Gán lại @Mume_ズィ（モバイル）
- Nếu lỗi màn kết quả Web hoặc Admin sai trạng thái -> Gán lại @Mume_ヒエウ（バックエンド） @Mume_ナム（バックエンド）
```
