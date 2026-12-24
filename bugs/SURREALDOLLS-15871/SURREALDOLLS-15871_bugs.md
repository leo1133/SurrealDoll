# BÁO CÁO XÁC THỰC LỖI — [SURREALDOLLS-15871](https://issoh.backlog.com/view/SURREALDOLLS-15871) (`[AK303][BE]`)
### Màn hình: `AK303` (Mini Garden Background Edit / 箱庭背景) | Môi trường: `STG` (`admin-stg.surrealdolls.com` + App STG) | Ngày: 17/12/2026

- **Tiêu đề Ticket:** `[AK303][BE] - Xoá 箱庭背景 chưa bỏ item khỏi setting stream (bg_mini_gardens) của user đang dùng`
- **Kết luận:** **PASS**
- **Đề xuất trạng thái Backlog:** `Resolved` / `Closed` *(Tester tự thao tác chuyển trạng thái trên Backlog)*

---

## 1. Bảng đối soát kịch bản Verify

| Bước | Môi trường / Vị trí | Thao tác thực tế | Kết quả thực tế | Đánh giá |
| :-: | :--- | :--- | :--- | :-: |
| **1** | **Admin STG (`AK302`)** | Tạo mới `箱庭背景` test tên `Test_BG_15871` (`ステータス = 公開`, `種類 = 壁＋床`, `無料背景 = あり`, `並び順 = 1`) | Tạo thành công (`ID = 22`), thông báo `正常に作成されました。`, hiển thị trên danh sách `AK301` (8 bản ghi) | **PASS** |
| **2** | **App STG (Before)** | Chọn và lưu `Test_BG_15871` (ID `22`) vào setting stream (`bg_mini_gardens`) của user test | Setting stream hiển thị đúng nền xanh `Test_BG_15871` phía sau avatar (`16:03`) | **PASS** |
| **3** | **Admin STG (`AK303`)** | Mở `/backgrounds/mini-garden/detail/22` → bấm `削除` → xác nhận `削除する` | `DELETE /api/v1/background/background-mini-garden/22/` trả `HTTP 200` (`{"detail":"正常に削除されました。"}`); `AK301` giảm còn 7 bản ghi, không còn ID `22` | **PASS** |
| **4** | **App STG (After)** | Thoát ra vào lại màn hình Setting Stream trên App STG | Nền `Test_BG_15871` đã **tự động bị gỡ khỏi setting stream (`bg_mini_gardens`)**, màn hình quay về nền mặc định bình thường, không lỗi/crash (`16:07`) | **PASS** |

---

## 2. Bằng chứng xác thực (Evidence)

### 2.1. Bước 1 — Tạo `Test_BG_15871` (ID `22`) trên Admin STG (`AK301/AK302`)
![Admin STG Created ID 22](../../evidence/AK303/evidence_AK303_SURREALDOLLS-15871_STG_01_admin_created_20261217.png)

### 2.2. Bước 2 — App STG trước khi xoá (đang gắn `Test_BG_15871`)
![App STG Before Delete](../../evidence/AK303/evidence_AK303_SURREALDOLLS-15871_STG_02_app_before_delete_20261217.jpg)

### 2.3. Bước 3 — Xoá `Test_BG_15871` (ID `22`) trên Admin STG (`AK303` → `AK301`)
![Admin STG Deleted ID 22](../../evidence/AK303/evidence_AK303_SURREALDOLLS-15871_STG_03_admin_deleted_20261217.png)

### 2.4. Bước 4 — App STG sau khi xoá (tự động gỡ khỏi setting stream)
![App STG After Delete](../../evidence/AK303/evidence_AK303_SURREALDOLLS-15871_STG_04_app_after_delete_20261217.jpg)
