# BÁO CÁO LỖI PHÍA ADMIN EKYC (`AE700`)
**Màn hình:** `AE700` (User Details - Ekyc and OCR / 利用者詳細 › 認証)  
**URL:** `https://admin-dev.surrealdolls.com/users/{id}?tab=ekyc`  
**Ngày phát hiện:** 30/11/2026  
**Người phát hiện:** Tester Nga  

---

## 📌 TỔNG HỢP DANH SÁCH BUG PHÍA ADMIN

| Bug ID | Mức độ | Tiêu đề lỗi | Module / Phạm vi | Trạng thái |
| :---: | :---: | :--- | :--- | :---: |
| **BUG-AE700-01** | **Major** | Trường `認証日時` (Thời gian xác thực) tự động điền ngày giờ dù user chưa được duyệt eKYC | Backend API (`/api/v1/user/{id}/ekyc-detail`) & Admin FE | **Open** |
| **BUG-AE700-02** | **Minor** | Nhãn trạng thái `本人確認状況` hiển thị `判定不明` lệch so với 5 trạng thái chuẩn của Spec (`認証失敗`) | Admin FE Display Mapping | **Open** |

---

## CHI TIẾT BUG 1: BUG-AE700-01 (Major)

### 1. Tiêu đề (Summary)
`[AE700][ADMIN] Trường "認証日時" hiển thị ngày giờ dù tài khoản chưa được duyệt eKYC (User hủy giữa chừng)`

### 2. Môi trường & Tài khoản (Environment & Test Data)
* **Môi trường:** DEV Admin (`https://admin-dev.surrealdolls.com/users/413?tab=ekyc`)
* **Tài khoản kiểm thử:** User ID = `413`
* **Nền tảng:** Web Desktop (Google Chrome)

### 3. Các bước tái hiện (Steps to Reproduce)
1. Đăng nhập Mobile App bằng tài khoản mới (User ID `413`).
2. Vào `Cài đặt` -> `Xác thực eKYC` (`K205`) -> Bấm `eKYCを開始する`.
3. Khi SDK GMO đang mở ra, bấm nút **X** (hoặc Back) để hủy giữa chừng.
4. Mở Web Admin DEV, đăng nhập tài khoản Master Admin (`admin@admin.com`).
5. Truy cập chi tiết User 413: `https://admin-dev.surrealdolls.com/users/413?tab=ekyc`.
6. Quan sát thông tin trong card **判定結果データ**.

### 4. Kết quả thực tế (Actual Result)
* Tại card **判定結果データ**:
  * Trạng thái `本人確認状況`: `判定不明` (chưa duyệt thành công).
  * Mục **`認証日時`**: Hiển thị ngày giờ thực thi: **`2026/11/30 11:59`**.
* Kiểm tra API Backend: `GET /api/v1/user/413/ekyc-detail` trả về:
  ```json
  {
    "auth_result": null,
    "ocr_result": null,
    "verified_at": "2026-11-30T02:59:35.082597Z"
  }
  ```
  Backend tự động gán timestamp vào trường `verified_at` dù chưa xác minh thành công.

### 5. Kết quả kỳ vọng (Expected Result)
* Theo Spec `AE700` mục 3:
  * Trường `認証日時` (hoặc `承認日時`): **CHỈ ĐƯỢC PHÉP HIỂN THỊ NGÀY GIỜ KHI TRẠNG THÁI LÀ `認証済み` (ĐÃ DUYỆT THÀNH CÔNG)**.
  * Khi user ở trạng thái chưa hoàn tất, hủy giữa chừng hoặc thất bại (`auth_result != 0` hoặc `null`), trường `認証日時` **bắt buộc phải để trống (`-` hoặc null)**.

### 6. Nguyên nhân gốc & Đề xuất khắc phục (Root Cause & Fix Recommendation)
* **Backend (`surreal-be`):** Khi khởi tạo hoặc hủy phiên eKYC, không được ghi đè `verified_at = now()`. Trường `verified_at` chỉ được cập nhật khi nhận callback thành công từ GMO (`auth_result = 0, OCR_result = 0`).
* **Frontend Admin (`surreal-admin`):** Bổ sung điều kiện render: Chỉ hiển thị `verified_at` khi `status === VERIFIED` (`認証済み`). Nếu khác `認証済み`, hiển thị `-`.

### 7. Bằng chứng (Evidence)
* 📸 Ảnh chụp màn hình Admin có highlight: [evidence_AE700_user413_status_and_verified_at_bug.png](../../evidence/AE700/evidence_AE700_user413_status_and_verified_at_bug.png)
* 📸 Ảnh chụp đối soát Network API (`ekyc-detail` trả `verified_at` dù `auth_result=null`): [evidence_AE700_network_api_bug.png](../../evidence/AE700/evidence_AE700_network_api_bug.png)

---

## CHI TIẾT BUG 2: BUG-AE700-02 (Minor)

### 1. Tiêu đề (Summary)
`[AE700][ADMIN] Nhãn trạng thái eKYC hiển thị "判定不明" lệch so với 5 trạng thái chuẩn trong Spec AE700 và BA Uyên ("認証失敗")`

### 2. Môi trường & Tài khoản (Environment & Test Data)
* **Môi trường:** DEV Admin (`https://admin-dev.surrealdolls.com/users/413?tab=ekyc`)
* **Tài khoản kiểm thử:** User ID = `413`

### 3. Các bước tái hiện (Steps to Reproduce)
1. Thao tác tương tự Bug 1 (User ID 413 bấm bắt đầu eKYC rồi hủy giữa chừng).
2. Vào Admin xem mục `本人確認状況`.

### 4. Kết quả thực tế (Actual Result)
* Trạng thái hiển thị badge màu xám/đen với nhãn text: **`判定不明`**.

### 5. Kết quả kỳ vọng (Expected Result)
* Theo Spec chính thức `AE700` mục 2 và Bảng mapping của BA Uyên trong ticket `SURREALDOLLS-14895`:
  * Hệ thống chỉ gồm **5 trạng thái chuẩn**:
    1. `認証済み` (Xanh lá - Thành công)
    2. `偽造判定` (Cam - Nghi giả mạo)
    3. `認識失敗` (Vàng - Lỗi nhận diện)
    4. `認証失敗` (Đỏ - Thất bại / Hủy giữa chừng / Lỗi hệ thống)
    5. `未実施` (Xám - Chưa từng làm eKYC)
  * Hoàn toàn **không có nhãn `判定不明`**.
  * Với trường hợp hủy giữa chừng (BE trả `status: 4` - `VERIFICATION_FAILED` theo PR #6875): Admin nên hiển thị nhãn chuẩn là **`認証失敗`** (Badge Đỏ) để đồng bộ với spec. (Hoặc nếu BA Uyên yêu cầu giữ `未実施` thì cần làm rõ).

### 6. Bằng chứng (Evidence)
* 📸 Ảnh chụp màn hình: [evidence_AE700_user413_status_and_verified_at_bug.png](../../evidence/AE700/evidence_AE700_user413_status_and_verified_at_bug.png)
