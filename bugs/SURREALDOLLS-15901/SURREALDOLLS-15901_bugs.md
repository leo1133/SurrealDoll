# Báo cáo Verify Bug: SURREALDOLLS-15901

- **Ticket:** [SURREALDOLLS-15901](https://issoh.backlog.com/view/SURREALDOLLS-15901) — `[BUG] - [AE800] - Mất điều kiện lọc tại màn AE100 khi quay lại qua Breadcrumb 利用者一覧`
- **Trạng thái Backlog hiện tại:** `Need Verify (Dev)` *(không tự ý thay đổi trạng thái)*
- **Môi trường kiểm thử:** **DEV** (`https://admin-dev.surrealdolls.com`)
- **Ngày verify:** 2026-12-16
- **Kết luận tổng thể:** **Hành vi vẫn reset bộ lọc (DEV chưa thay đổi code — Dev xác nhận As Spec / Không có trong Spec)**
- **Đề xuất trạng thái Backlog:** **Chờ Tester / PM xác nhận đóng theo Spec (`Closed` - As Spec / Invalid) hoặc tách thành CR mới**

---

## 1. Bối cảnh & Phản hồi từ Dev (`Mume_ハイ（フロントエンド）`)
- **CommonSpec (CMR35 - Breadcrumb Navigation):** Chỉ quy định Breadcrumb hiển thị vị trí trang hiện tại và điều hướng về màn hình cấp trên (`/users`), không có quy định bảo lưu điều kiện lọc của màn hình danh sách.
- **Spec AE100 & Spec AE800:** Không có yêu cầu giữ lại điều kiện tìm kiếm tại AE100 khi quay về qua Breadcrumb `利用者一覧`.
- **Đề xuất của Dev:** Đóng ticket theo Spec hoặc chuyển thành yêu cầu bổ sung (CR) mới.

---

## 2. Kết quả Verify trực tiếp trên DEV Live (`admin@admin.com` - マスター)

| Bước | Thao tác thực tế | URL / DOM quan sát được |
| :---: | :--- | :--- |
| 1 | Mở AE100 (`/users`), nhập `"413"` vào ô `ユーザー名・ID` và bấm `検索` | URL: `https://admin-dev.surrealdolls.com/users` (không gắn query param), `input.value = "413"`, bảng trả về 1 bản ghi (`413 Yến Nguyễn id 413 😁`) |
| 2 | Mở chi tiết user 413 → chọn tab `売上` (AE800) | URL: `https://admin-dev.surrealdolls.com/users/413?tab=revenue-analysis` |
| 3 | Click link Breadcrumb `利用者一覧` (`href="/users"`) | Quay về `https://admin-dev.surrealdolls.com/users`, ô tìm kiếm `ユーザー名・ID` bị reset về `""` (rỗng), bảng hiển thị lại toàn bộ `全 491 件中` (10 dòng đầu từ ID `515`) |

- **Evidence:** [evidence_AE800_15901_DEV_20261216.png](../../evidence/AE800/evidence_AE800_15901_DEV_20261216.png)

---

## 3. Mẫu Comment chuẩn để copy lên Backlog
*(Chọn 1 trong 2 phương án sau khi xác nhận với PM/BA)*

**Phương án A — Đồng ý đóng theo Spec (As Spec):**
```text
@Mume_ハイ（フロントエンド） @Mume_ウエン
Em đã kiểm tra lại trên môi trường DEV (https://admin-dev.surrealdolls.com/users):
- Hiện tại Breadcrumb [利用者一覧] điều hướng trực tiếp về /users và reset ô tìm kiếm về rỗng (hiển thị lại danh sách 491 bản ghi).
- Đối chiếu lại CommonSpec (CMR35) và Spec AE100/AE800 đúng là không có yêu cầu bảo lưu điều kiện lọc khi quay lại qua Breadcrumb.

=> Em xác nhận đồng ý đóng ticket này theo Spec (As Spec) ạ.
```

**Phương án B — Nếu muốn giữ điều kiện lọc như một yêu cầu cải tiến (CR):**
```text
@Mume_ハイ（フロントエンド） @Mume_ウエン
Đã xác nhận trên DEV hiện tại hành vi vẫn reset bộ lọc về rỗng khi quay lại qua Breadcrumb [利用者一覧] (không có trong Spec CMR35 / AE100 / AE800).
Đề xuất đóng ticket Bug này theo Spec và tạo ticket CR riêng nếu khách hàng/PM muốn bổ sung tính năng lưu điều kiện lọc.
```
