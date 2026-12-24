# BÁO CÁO LỖI KIỂM THỬ THỦ CÔNG (BUG REPORT) — MÀN HÌNH `AD303`
- **Môi trường:** DEV (`https://admin-dev.surrealdolls.com`)
- **Ngày báo cáo:** 18/12/2026
- **Tài khoản test:** `admin@admin.com` (`マスター`)
- **Trạng thái Test Suite `AD303`:** `228 / 228` (`100.0% Executed`) — `226 Pass` | `2 Fail` (`[AD303-216]`, `[AD303-225]`) + `1 Bug UI phát sinh (BUG-03)`

---

## BUG-01 — `[AD3033]` Trường `事務所ID` hiển thị sai DB ID thay vì mã Agency (`agency_code`)

- **Test Case ID:** `[AD303-216]`
- **Màn hình:** `AD303` → Modal `AD3033` (`支払明細書`)
- **Mức độ (Severity / Priority):** Medium / Normal
- **Môi trường:** DEV (`https://admin-dev.surrealdolls.com/agencies/detail/224?tab=revenue`)

### Điều kiện tiên quyết (Preconditions)
- Đăng nhập Web Admin DEV với tài khoản Master Admin (`admin@admin.com`).
- Agency `a001` có `ID = 224`, `事務所ID (agency_code) = a001` và có ít nhất 1 bản ghi trong bảng `報酬履歴`.

### Các bước tái hiện (Steps to Reproduce)
1. Vào menu `事務所管理` → `事務所一覧` (`AD100`), đối chiếu cột `事務所ID` của Agency `a001` là `a001` (cột `ID` là `224`).
2. Vào chi tiết Agency `a001` → chuyển sang tab `売上` (`AD303`).
3. Tại bảng `報酬履歴`, click icon `支払明細書` (tải phiếu thanh toán) ở cột `操作`.
4. Quan sát mục `支払先` → dòng **`事務所ID`** (`No. 68`).

### Kết quả thực tế (Actual Result)
- Dòng `事務所ID` đang hiển thị numeric DB ID là **`224`** *(trên Agency `kimnh` hiển thị `153`)*.

### Kết quả mong đợi (Expected Result)
- Dòng `事務所ID` (`No. 68`) phải hiển thị đúng mã `事務所ID` (`agency_code`) là **`a001`** *(trên Agency `kimnh` là **`kimnh`**)*, đồng nhất với cột `事務所ID` ở màn `AD100` và `AD301`.

### Bằng chứng (Evidence)
- [evidence_AD303_AD303-216_DEV_R2_FAIL_20261218.png](file:///home/nga/Documents/SurrealDoll/evidence/AD303/evidence_AD303_AD303-216_DEV_R2_FAIL_20261218.png)

---

## BUG-02 — `[AD3033]` Tên file PDF `支払明細書` tải về sai quy tắc đặt tên theo Spec

- **Test Case ID:** `[AD303-225]`
- **Màn hình:** `AD303` → Modal `AD3033` (`支払明細書`)
- **Mức độ (Severity / Priority):** Medium / Normal
- **Môi trường:** DEV (`https://admin-dev.surrealdolls.com/agencies/detail/224?tab=revenue`)

### Điều kiện tiên quyết (Preconditions)
- Đăng nhập Web Admin DEV với tài khoản Master Admin (`admin@admin.com`).
- Đang mở Modal `AD3033` (`支払明細書`) của Agency `a001` (`ID = 224`, `事務所ID = a001`), bản ghi thưởng tháng `2026/11`.

### Các bước tái hiện (Steps to Reproduce)
1. Mở màn hình `AD303` của Agency `a001` (`/agencies/detail/224?tab=revenue`).
2. Tại bảng `報酬履歴`, click icon `支払明細書` của bản ghi có `報酬月 = 2026/11`.
3. Trên Modal `AD3033`, click nút **`ダウンロード`** (`No. 76`).
4. Kiểm tra tên file `.pdf` được tải về máy.

### Kết quả thực tế (Actual Result)
- File PDF tải về có tên: **`ID-224_2026-11_支払明細書.pdf`**
  - Dùng sai numeric DB ID `224` thay vì `事務所ID` (`a001`).
  - Dùng định dạng tháng có dấu gạch ngang `2026-11` thay vì `202611`.

### Kết quả mong đợi (Expected Result)
- Theo Spec `AD303` (`No. 76`): tên file PDF tải về phải theo chuẩn `ID-{agencyID}_{YYYYMM}_支払明細書.pdf` → **`ID-a001_202611_支払明細書.pdf`**.

### Bằng chứng (Evidence)
- [evidence_AD303_AD303-225_DEV_R2_FAIL_20261218.png](file:///home/nga/Documents/SurrealDoll/evidence/AD303/evidence_AD303_AD303-225_DEV_R2_FAIL_20261218.png)

---

## BUG-03 — `[AD303]` Modal `報酬記録編集` (`AD3032`) bị tự động nháy mở phía sau popup xác nhận khi bấm xóa bản ghi thưởng

- **Màn hình:** `AD303` — Bảng `報酬履歴`
- **Mức độ (Severity / Priority):** Low – Medium (UI/UX Glitch)
- **Môi trường:** DEV (`https://admin-dev.surrealdolls.com/agencies/detail/224?tab=revenue`)

### Điều kiện tiên quyết (Preconditions)
- Đăng nhập Web Admin DEV với tài khoản Master Admin (`admin@admin.com`).
- Bảng `報酬履歴` của Agency có ít nhất 1 bản ghi chuyển thưởng.

### Các bước tái hiện (Steps to Reproduce)
1. Mở màn hình `AD303` của Agency `a001` (`/agencies/detail/224?tab=revenue`).
2. Tại bảng `報酬履歴`, click icon **Xóa (`削除`)** ở cột `操作` của một dòng bản ghi.
3. Khi popup xác nhận `本当に進みますか？` hiển thị, click nút **`はい`** để xác nhận xóa.
4. Quan sát giao diện ngay sau khi click `はい` (trong lúc xử lý xóa).

### Kết quả thực tế (Actual Result)
- Ngay khi bấm `はい`, **Modal chỉnh sửa `報酬記録編集` (`AD3032`) bị tự động nháy mở lên phía sau popup xác nhận** rồi mới đóng lại khi API xóa hoàn tất (`正常に削除されました。`).

### Kết quả mong đợi (Expected Result)
- Khi bấm `はい`, chỉ đóng popup xác nhận và thực hiện xóa bản ghi, cập nhật lại bảng `報酬履歴` và số dư Point; **tuyệt đối không tự mở / nháy Modal `報酬記録編集` (`AD3032`)**.

### Bằng chứng (Evidence)
- Video quay màn hình: `Screencast_from_2026-12-18_09-53-55.mp4` *(lỗi xuất hiện rõ tại giây `00:04` – `00:05`)*.
