# 📋 CHECKLIST KIỂM THỬ HOTFIX — EKYC MOBILE (`K205`) & ADMIN OCR (`AE700`) TRÊN STG + PROD

> **Mã Ticket:** [SURREALDOLLS-15648](https://issoh.backlog.com/view/SURREALDOLLS-15648) (`Type: HOTFIX` | `Est: 3.0h` | `Due: 09/12/2026` | `Creator: Mume_ウエン` | `Assignee: Mume_ガー（テスター）`)  
> **Phạm vi:** Mobile App `K205` (iOS & Android), `K601` (Rút tiền), GMO Webview/Callback Result, Admin CMS `AE700` (eKYC & OCR)  
> **Nguồn tham chiếu:** Spec `K205` & `AE700`, Testcase `AE700-TC-001`~`AE700-TC-089` ([Sheet AE700](https://docs.google.com/spreadsheets/d/1MLKdioOofKfkSEbKndXpi6FbzmAJXz3ZHw9ekKg3BYs/edit?gid=1387563324#gid=1387563324)), Admin TC Master tab `AE700` (283 TC), `SURREALDOLLS-14895`, `SURREALDOLLS-12330`, `SURREALDOLLS-12468`, `CR#150 (SURREALDOLLS-13254)`, `bugs/AE700/AE700_bugs.md`  
> **Môi trường thực thi:**
> - **STG:** Admin `https://admin-stg.surrealdolls.com`, Web eKYC `https://stg.surrealdolls.com/ekyc/gmo/result`, App STG (iOS + Android), DB Read-Only `surreal-db-stg` (`localhost:15433`)
> - **PROD:** Admin `https://admin.surrealdolls.com`, Web eKYC PROD, App PROD (iOS + Android)  
> **Thư mục Evidence:** `evidence/SURREALDOLLS-15648/`  
> **Tổng kết:** **STG:** `0 PASS · 0 FAIL · 0 PARTIAL · 34 NOT RUN` | **PROD:** `0 PASS · 0 FAIL · 0 PARTIAL · 34 NOT RUN`

> [!CAUTION]
> **QUY TẮC AN TOÀN KHI TEST PRODUCTION & LƯU Ý NGHIỆP VỤ:**
> 1. **An toàn PROD:** Không tạo dữ liệu rác trên Production. Chỉ thực hiện eKYC PROD bằng **tài khoản test nội bộ được PM/BA cấp phép** và hạn chế chạy lặp thừa (mỗi lần eKYC PROD phát sinh giao dịch GMO thật).
> 2. **Xóa dữ liệu một chiều (API No.6):** Ngay sau khi bấm `利用書類データ取得` trên `AE700` và lấy dữ liệu thành công, hệ thống tự động gọi API No.6 xóa trail data trên server GMO (nút chuyển sang `利用書類データ再取得` disabled).
> 3. **Cảnh báo IP Việt Nam:** Khi thực hiện eKYC từ IP Việt Nam, card `アクセス情報` hiển thị badge `⚠ 海外IP` cạnh tên quốc gia (`Viet Nam`) — đây là hành vi **đúng Spec `AE700`**, không phải lỗi.
> 4. **Bảo mật dữ liệu:** Tuân thủ nguyên tắc Read-Only trên `surreal-db-stg` (`pgadmin_readonly_user`). Không chỉnh sửa trực tiếp dữ liệu DB.

---

## 0. Bảng Chuẩn Bị Tiền Điều Kiện & Dữ Liệu Test (Pre-conditions & Test Data Log)

| Hạng mục chuẩn bị | Môi trường STG | Môi trường PROD | Ghi chú |
| :--- | :--- | :--- | :--- |
| **Thiết bị iOS & Số Build** | `Device: ... / iOS: ... / Build: ...` | `Device: ... / iOS: ... / Build: ...` | App Build mới nhất |
| **Thiết bị Android & Số Build** | `Device: ... / Android: ... / Build: ...` | `Device: ... / Android: ... / Build: ...` | App Build mới nhất |
| **TK Case 1 (Happy Path - OS 1)** | `User ID: ... / Email: ...` | `User ID: ... / Email: ...` | Trạng thái ban đầu `未実施` |
| **TK Case 2 (Hủy bấm X)** | `User ID: ... / Email: ...` | `User ID: ... / Email: ...` | Trạng thái ban đầu `未実施` |
| **TK Case 3 (NG - nếu tạo được)** | `User ID: ... / Email: ...` | `User ID: ... / Email: ...` | Dùng ảnh mờ/che góc (nếu hỗ trợ) |
| **TK Case 4 (Chéo OS thứ 2)** | `User ID: ... / Email: ...` | `User ID: ... / Email: ...` | Trạng thái ban đầu `未実施` |
| **Tài khoản Admin các Role** | `マスター: admin@admin.com` / `管理者` / `監視員` | `マスター: admin@admin.com` / `管理者` / `監視員` | Kiểm tra RBAC (`CHK-29`, `CHK-30`) |
| **Loại giấy tờ sử dụng** | `免許証 / マイナンバーカード` | `免許証 / マイナンバーカード` | Đối chiếu 1:1 trường OCR |

---

## 1. Mobile App `K205`, Luồng eKYC GMO & Đồng Bộ Rút Tiền `K601` (`CHK-01` → `CHK-07`)

| ID | Hạng mục kiểm tra | Nguồn TC / Spec | Mức ưu tiên | STG | PROD | Ghi chú / Evidence |
| :--- | :--- | :--- | :---: | :---: | :---: | :--- |
| `CHK-01` | **UI trạng thái chưa eKYC (`未実施`):** Đúng thứ tự Step 1 (`顔写真を撮影`) → Step 2 (`身分証を撮影`) → Step 3 (`システムによる審査`) *(CR 5/10/2026)*, nút `eKYCを開始する`, nhấn mở được màn xác thực GMO. | `K205` No.2–7 | High | `[ ] NOT RUN` | `[ ] NOT RUN` | |
| `CHK-02` | **2 dòng cảnh báo chữ đỏ `CR#150` (`SURREALDOLLS-13254`):**<br>• No.12: `※本人確認書類の登録は日本国籍の方のみです。外国籍の方はご登録いただけません。`<br>• No.13: `※虚偽・不正が判明した場合はアカウントを停止し、生じた損害は申請者の負担とします。`<br>Hiển thị đúng vị trí ở **cả 3 trạng thái** (Chưa eKYC / Thất bại / Thành công). | `K205` No.12–13<br>(`CR#150`) | High | `[ ] NOT RUN` | `[ ] NOT RUN` | |
| `CHK-03` | **Happy Path eKYC thành công (`auth_result=0, OCR_result=0`):** Chụp mặt + giấy tờ hợp lệ → Màn kết quả GMO hiện `本人認証が完了しました` → Quay về `K205` đổi sang `本人確認が完了しました。` và **ẩn nút bắt đầu eKYC**. | `K205` No.11<br>`14895` Case 1 | High | `[ ] NOT RUN` | `[ ] NOT RUN` | |
| `CHK-04` | **Đồng bộ mở khóa rút tiền `K601`:** Trước khi eKYC (hoặc khi thất bại/hủy) bị chặn ở Layout 3 (`未完了`/`失敗`); ngay sau eKYC thành công (`CHK-03`) chuyển sang Layout 4 (`本人確認済`) và cho phép thao tác rút tiền. | `K601-031..034`<br>`14895` Case 1–2 | High | `[ ] NOT RUN` | `[ ] NOT RUN` | |
| `CHK-05` | **Hủy giữa chừng (bấm `X` / Back khi GMO đang mở):** KHÔNG hiện trang `本人確認ができませんでした`; `K205` vẫn giữ nút bắt đầu để làm lại; `K601` vẫn chặn rút tiền; bấm lại nút eKYC mở lại GMO bình thường. | `14895` Case 2 | High | `[ ] NOT RUN` | `[ ] NOT RUN` | |
| `CHK-06` | **Trường hợp GMO trả NG (`偽造判定` / `認識失敗` — nếu tạo được):** Chụp giấy tờ mờ/che góc → Màn kết quả KHÔNG hiện hoàn tất; `K205` hiện `確認に失敗しました。再度お試しください。` + nút `再度eKYCを開始する`; `K601` vẫn chặn rút tiền. | `K205` No.9–10<br>`14895` Case 3 | Medium | `[ ] NOT RUN` | `[ ] NOT RUN` | |
| `CHK-07` | **Kiểm tra chéo hệ điều hành còn lại (`iOS ↔ Android`):** Chạy lại `CHK-03` (Happy Path) và `CHK-05` (Hủy bấm `X`) trên OS còn lại cho kết quả đồng nhất 100%. | `14895` Case 8 | High | `[ ] NOT RUN` | `[ ] NOT RUN` | |

---

## 2. Bảo Mật Callback & Màn Hình Kết Quả GMO (`FSEC-01` / `FSEC-53`) (`CHK-08` → `CHK-10`)

| ID | Hạng mục kiểm tra | Nguồn TC / Spec | Mức ưu tiên | STG | PROD | Ghi chú / Evidence |
| :--- | :--- | :--- | :---: | :---: | :---: | :--- |
| `CHK-08` | **Giả mạo query URL:** Truy cập trực tiếp `https://<domain>/ekyc/gmo/result?state=success&verified=true` (trên TK chưa eKYC/thất bại) → Hiển thị `本人確認ができませんでした`, **tuyệt đối không hiện hoàn tất**, trạng thái thật trên `K205` và `AE700` không đổi. | `12330`, `12468`<br>`14895` Case 6 | High | `[ ] NOT RUN` | `[ ] NOT RUN` | |
| `CHK-09` | **Mở lại URL kết quả ở trình duyệt khác / Tab ẩn danh:** Copy URL kết quả thành công từ `CHK-03` mở ở tab ẩn danh/trình duyệt khác → Hiển thị `本人確認ができませんでした`, không hiện `完了`. | `14895` Case 5 | High | `[ ] NOT RUN` | `[ ] NOT RUN` | |
| `CHK-10` | **Hết hạn phiên sau 2 phút:** Giữ trang kết quả thành công quá **2 phút** rồi F5/Reload → Trang web hiển thị `本人確認ができませんでした`, trạng thái thật trên `K205` và `AE700` vẫn bảo toàn `認証済み`. | `14895` Case 7 | High | `[ ] NOT RUN` | `[ ] NOT RUN` | |

---

## 3. Admin `AE700`: Điều Hướng, Card `判定結果データ` & `アクセス情報` (`CHK-11` → `CHK-18`)

| ID | Hạng mục kiểm tra | Nguồn TC / Spec | Mức ưu tiên | STG | PROD | Ghi chú / Evidence |
| :--- | :--- | :--- | :---: | :---: | :---: | :--- |
| `CHK-11` | **Điều hướng & Reload:** Từ `AE100` (`利用者一覧`) → `AE200` (`利用者詳細`) → tab `認証`; tab bar đủ 6 tab (`詳細 / 所持アイテム / 利用履歴 / 課金情報 / 決済情報 / 認証`); breadcrumb `ホーム ＞ 利用者一覧 ＞ 利用者詳細`; F5 reload giữ nguyên tab `認証`. | `AE700-TC-066..072` | Medium | `[ ] NOT RUN` | `[ ] NOT RUN` | |
| `CHK-12` | **Màn chỉ XEM (Read-Only):** Không có nút `編集 / 保存 / 削除 / 承認 / 却下`, không có input sửa; chỉ tương tác được 3 tab giấy tờ, nút `コピー`, và nút `取得/再取得` (khi active). | `AE700-TC-005` | High | `[ ] NOT RUN` | `[ ] NOT RUN` | |
| `CHK-13` | **Trạng thái `未実施` (xám):** Tài khoản chưa từng eKYC → `本人確認状況` = `未実施` (xám), `認証日時` = `—`, không có `NG理由`, ẩn hoàn toàn khối `アクセス情報` và card `OCRテキストデータ`. | `AE700-TC-010`, `020`, `028` | High | `[ ] NOT RUN` | `[ ] NOT RUN` | |
| `CHK-14` | **Regression `BUG-AE700-01` & `BUG-AE700-02` khi hủy bấm `X`:** User bấm `X` hủy giữa chừng (`CHK-05`) → **KHÔNG** hiện nhãn sai `判定不明`; **KHÔNG** tự điền ngày giờ vào `認証日時` khi `auth_result=null` (đối soát `未実施` + `—` theo chốt `14895`, hoặc `認証失敗` đỏ theo confirm BA). | `AE700_bugs.md`<br>`14895` Case 2 | High | `[ ] NOT RUN` | `[ ] NOT RUN` | |
| `CHK-15` | **Trạng thái `認証済み` (xanh lá) & Đồng bộ App ↔ Admin:** Tài khoản ở `CHK-03` → `AE700` hiển thị `認証済み` (xanh lá), `認証日時` đúng giờ callback No.2 (`YYYY/MM/DD HH:MM` JST), **không có dòng `NG理由`**. Khớp 100% với `K205`. | `AE700-TC-001..004`, `012`<br>`14895` Case 4 | High | `[ ] NOT RUN` | `[ ] NOT RUN` | |
| `CHK-16` | **Các trạng thái NG (`偽造判定` cam / `認識失敗` vàng / `認証失敗` đỏ — check với data NG nếu có):** Đúng màu badge, có `認証日時`, `NG理由` đúng template:<br>• `偽造判定`: `コード {16-26} 身分証が偽造と判定されました` + `詳細：{NG_reason}`<br>• `認識失敗`: `顔または身分証の認識に失敗しました`<br>• `認証失敗`: `認証処理に失敗しました`<br>Ẩn hoàn toàn card `OCRテキストデータ`. | `AE700-TC-007..009`, `013..018`, `028` | High | `[ ] NOT RUN` | `[ ] NOT RUN` | |
| `CHK-17` | **Điều kiện hiển thị khối `アクセス情報`:** Ẩn khi `未実施` và khi chưa fetch OCR (`PENDING`/`RETRYING`/`FAILED`); hiển thị đủ 3 dòng `IPアドレス`, `アクセス元`, `24時間アクセス数` sau khi fetch thành công. | `AE700-TC-019..022`<br>Reg `12674` | High | `[ ] NOT RUN` | `[ ] NOT RUN` | |
| `CHK-18` | **Cảnh báo gian lận trong `アクセス情報`:** `country = "Japan"` không có badge; `country ≠ "Japan"` hiển thị badge vàng `⚠ 海外IP`; `24時間アクセス数 ≥ 5` hiển thị badge đỏ `⚠ アクセス数異常`. | `AE700-TC-023..026` | High | `[ ] NOT RUN` | `[ ] NOT RUN` | |

---

## 4. Admin `AE700`: Card `OCRテキストデータ`, Fetch Thủ Công & Batch (`CHK-19` → `CHK-28`)

| ID | Hạng mục kiểm tra | Nguồn TC / Spec | Mức ưu tiên | STG | PROD | Ghi chú / Evidence |
| :--- | :--- | :--- | :---: | :---: | :---: | :--- |
| `CHK-19` | **Trạng thái chờ batch (`バッチ処理待ち` xám):** Ngay sau eKYC thành công → Card `OCRテキストデータ` hiện badge xám `バッチ処理待ち`, 2 dòng `バッチ処理の完了後に表示されます` / `毎日 5:00 JST にバッチ処理が実行されます。`, ẩn bảng field OCR, nút `利用書類データ取得` active. | `AE700-TC-030`, `050`, `051` | High | `[ ] NOT RUN` | `[ ] NOT RUN` | |
| `CHK-20` | **Lấy OCR thủ công (`利用書類データ取得`):** Nhấn nút `利用書類データ取得` (`POST /user/{user_id}/ekyc-evidence`) → Badge chuyển ngay sang `取得完了（YYYY/MM/DD HH:MM）` (xanh lá), render đủ dữ liệu OCR + `アクセス情報`; kiểm tra `登録日時` = `ocr_fetched_at` (khác `認証日時`). | `AE700-TC-003`, `029`, `046`, `053` | High | `[ ] NOT RUN` | `[ ] NOT RUN` | |
| `CHK-21` | **Trạng thái nút sau khi `取得完了`:** Nút đổi nhãn thành `利用書類データ再取得` ở trạng thái **disabled** (greyout, bấm không gọi API), hover hiện đúng tooltip nguyên văn: `取得済みのため再取得できません（GMOサーバー上のデータは取得後に削除されます）`. | `AE700-TC-050..052` | High | `[ ] NOT RUN` | `[ ] NOT RUN` | |
| `CHK-22` | **3 tab giấy tờ (`免許証` / `マイナンバーカード` / `在留カード`):** Tab của giấy tờ đã nộp có đủ dữ liệu; **2 tab còn lại** giữ nguyên đủ nhãn field và **để trống giá trị** (không hiển thị `データなし`, không ẩn/disable tab). | `AE700-TC-037`, `038` | High | `[ ] NOT RUN` | `[ ] NOT RUN` | |
| `CHK-23` | **Trường dữ liệu tab `免許証` (7 trường):** Đúng thứ tự `氏名 → 生年月日 → 住所 → 有効期限 → カード種別 → 免許証番号 → 登録日時`; `card_type` map đúng `1→運転免許証` / `2→運転経歴証明書` (`有効期限 = —`); format ngày `YYYY/MM/DD` *(reg `12835`, `12836`)*; `免許証番号` đủ 12 ký tự. | `AE700-TC-039`, `042`, `043`, `045`, `048`<br>Reg `12835`, `12836` | High | `[ ] NOT RUN` | `[ ] NOT RUN` | |
| `CHK-24` | **Trường dữ liệu tab `マイナンバーカード` (7 trường):** Đúng thứ tự `氏名 → 生年月日 → 性別 → 住所 → 有効期限 → 備考（手書き） → 登録日時`; `性別` hiện `男`/`女`; `fld_other` trống hiện `追記事項なし`. | `AE700-TC-040`, `044`, `045`, `047` | High | `[ ] NOT RUN` | `[ ] NOT RUN` | |
| `CHK-25` | **Trường dữ liệu tab `在留カード` (8 trường — nếu có data):** Đúng thứ tự `氏名 → 生年月日 → 国籍 → 性別 → 住所 → 有効期限 → 在留カード番号 → 登録日時`; không có `在留資格`/`在留期間`. | `AE700-TC-041`, `047`, `048` | Medium | `[ ] NOT RUN` | `[ ] NOT RUN` | |
| `CHK-26` | **Nút `コピー` & Cảnh báo PII (`免責注記` No.18):** Bấm `コピー` copy đúng giá trị dòng vào clipboard + toast `コピーしました` (không gọi API); câu cảnh báo `本ページに表示されている情報は、利用者が提出した本人確認書類をOCR処理した結果です...` hiển thị đầy đủ ở cả 4 trạng thái OCR. | `AE700-TC-036`, `049` | High | `[ ] NOT RUN` | `[ ] NOT RUN` | |
| `CHK-27` | **Trạng thái lỗi OCR (`リトライ中（N/5回）` vàng / `取得失敗 — 要対応` đỏ) & Mapping lỗi GMO:** Kiểm tra hiển thị đúng mã/message (`E401–E404`, `E999`, hoặc `システムエラーが発生しました。開発チームにお問い合わせください。`), nút `利用書類データ再取得` active *(ưu tiên test trên STG nếu có data lỗi; trên PROD check khi phát sinh)*. | `AE700-TC-031..035`, `054`, `055` | High | `[ ] NOT RUN` | `[ ] NOT RUN` | |
| `CHK-28` | **Batch tự động `5:00 JST` *(tùy chọn)*:** Để 1 user STG ở trạng thái `PENDING` (`バッチ処理待ち`) qua mốc `5:00 JST` → Sau `5:00 JST` tự động chuyển `取得完了` với đầy đủ dữ liệu OCR & `アクセス情報`. | `AE700-TC-059..065` | Medium | `[ ] NOT RUN` | `[ ] NOT RUN` | |

---

## 5. Phân Quyền RBAC, Bảo Mật API, CSDL & Hạ Tầng STG/PROD (`CHK-29` → `CHK-34`)

| ID | Hạng mục kiểm tra | Nguồn TC / Spec | Mức ưu tiên | STG | PROD | Ghi chú / Evidence |
| :--- | :--- | :--- | :---: | :---: | :---: | :--- |
| `CHK-29` | **Phân quyền theo Role Admin:** Role `マスター` thấy và thao tác được tab `認証`; Role `管理者` & `監視員` **KHÔNG thấy** tab `認証` trên tab bar. | `AE700-TC-073..075` | High | `[ ] NOT RUN` | `[ ] NOT RUN` | |
| `CHK-30` | **Chặn truy cập trực tiếp trái quyền:** Dùng session/token của `管理者` hoặc `監視員` mở trực tiếp URL `?tab=ekyc` hoặc gọi API `GET /user/{id}/ekyc-detail` / `POST /user/{id}/ekyc-evidence` → Trả `403`, không lộ PII/OCR. | `AE700-TC-076`, `077` | High | `[ ] NOT RUN` | `[ ] NOT RUN` | |
| `CHK-31` | **Chặn re-fetch khi đã `DONE` (`HTTP 409`):** Gọi trực tiếp API `POST /user/{user_id}/ekyc-evidence` bằng token `マスター` khi `ocr_status=DONE` → Trả `409`, không gọi GMO, dữ liệu không đổi. | `AE700-TC-056` | High | `[ ] NOT RUN` | `[ ] NOT RUN` | |
| `CHK-32` | **An toàn Response API & Xóa ảnh GMO:** Response `GET /ekyc-detail` không chứa ảnh giấy tờ, raw ZIP, JWT GMO hay `Authorization`; sau khi fetch thành công hệ thống gọi API No.6 xóa data trên GMO, không lưu ảnh sau giải nén. | `AE700-TC-057`, `089` | High | `[ ] NOT RUN` | `[ ] NOT RUN` | |
| `CHK-33` | **Đối soát CSDL Read-Only trên STG (`surreal-db-stg` port `15433`):** Truy vấn `user_ekyc` đối soát 1:1 với UI `AE700` (`auth_result`, `ocr_result`, `verified_at`, `ocr_status`, `ocr_fetched_at`, `card_info`, `access_info`). | `AE700-TC-006` | High | `[ ] NOT RUN` | `N/A (No Prod DB)` | |
| `CHK-34` | **Edge Cases & Kiểm chứng hạ tầng PROD:** Text OCR dài không vỡ layout/che `コピー`; mất mạng/500 báo lỗi chuẩn admin (không hiện giả là `未実施`); kiểm chứng trên **PROD** không lỗi chứng thư `ekyc_gmo.pem` hay `502 Bad Gateway` khi nhận callback & fetch OCR. | `AE700-TC-084`, `086`<br>`PR #6891` | High | `[ ] NOT RUN` | `[ ] NOT RUN` | |

---

## 6. Checklist Ảnh Evidence Bắt Buộc (`evidence/SURREALDOLLS-15648/`)

> Lưu ý: Theo **Red Line Rule 04 & Rule 10**, mỗi ca kiểm thử quan trọng (đặc biệt ca Fail / Bug / Retest) phải có ảnh chụp độc lập **kèm khung viền highlight 3px** (`#16a34a` cho Pass, `#ef4444` cho Fail), đặt tên theo chuẩn `evidence_15648_{ENV}_{CHK}_...png` (với `ENV` = `STG` hoặc `PROD`):

- [ ] `evidence_15648_{ENV}_CHK03_gmo_success.png`: Màn kết quả GMO hiển thị `本人認証が完了しました`.
- [ ] `evidence_15648_{ENV}_CHK03_k205_verified.png`: Màn `K205` sau khi xác thực thành công (hiện `本人確認が完了しました。`, ẩn nút eKYC, đủ 2 dòng chữ đỏ CR#150).
- [ ] `evidence_15648_{ENV}_CHK04_k601_withdraw_allowed.png`: Màn `K601` ở Layout 4 cho phép rút tiền sau khi eKYC thành công.
- [ ] `evidence_15648_{ENV}_CHK05_k205_cancel_X_still_open.png`: Màn `K205` sau khi bấm `X` hủy giữa chừng vẫn giữ nút eKYC.
- [ ] `evidence_15648_{ENV}_CHK08_query_spoof_blocked.png`: Mở URL giả mạo `?state=success&verified=true` hiển thị `本人確認ができませんでした`.
- [ ] `evidence_15648_{ENV}_CHK09_incognito_blocked.png`: Mở lại URL kết quả ở tab ẩn danh hiển thị `本人確認ができませんでした`.
- [ ] `evidence_15648_{ENV}_CHK10_expired_2min.png`: F5 trang kết quả sau 2 phút hiển thị `本人確認ができませんでした`.
- [ ] `evidence_15648_{ENV}_CHK14_ae700_cancel_X_no_verified_at.png`: Màn `AE700` của user hủy bấm `X` (xác nhận không bị lỗi `判定不明` và không điền sai `認証日時`).
- [ ] `evidence_15648_{ENV}_CHK19_ae700_ocr_pending.png`: Màn `AE700` sau khi eKYC thành công (trạng thái `認証済み` + `バッチ処理待ち` + nút `利用書類データ取得`).
- [ ] `evidence_15648_{ENV}_CHK20_CHK23_ae700_ocr_done.png`: Màn `AE700` sau khi bấm `利用書類データ取得` thành công (`取得完了`, khối `アクセス情報`, dữ liệu OCR khớp giấy tờ, nút `利用書類データ再取得` disabled).
- [ ] `evidence_15648_STG_CHK33_db_verification.png` *(hoặc log SQL)*: Đối soát bản ghi `user_ekyc` trên `surreal-db-stg`.
