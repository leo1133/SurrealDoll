# Báo cáo Verify Bug: SURREALDOLLS-15906

- **Ticket:** [SURREALDOLLS-15906](https://issoh.backlog.com/view/SURREALDOLLS-15906) — `[BUG] - [AE800] - Role 管理者 và 監視員 bị ẩn tab 売上 trong màn hình AE200`
- **Trạng thái Backlog hiện tại:** `Need Verify (Dev)` *(không tự ý thay đổi trạng thái)*
- **Môi trường kiểm thử:** **DEV** (`https://admin-dev.surrealdolls.com`)
- **Ngày verify:** 2026-12-16
- **Kết luận tổng thể:** **PASS (Theo Spec mới nhất & xác nhận BA tại SURREALDOLLS-15789)**
- **Đề xuất trạng thái Backlog:** **Closed**

---

## 1. Bối cảnh & Phản hồi từ Dev (`Mume_ハイ（フロントエンド）`)
- **Spec AE800 dòng 3:** 「閲覧権限：売上タブはマスター・管理者のみ閲覧可。監視員は閲覧不可（AC400参照）。」
- **Spec AC400 dòng 345:** `A Master: 〇 | B Admin (管理者): 〇 | C Staff (監視員): ×`
- **Chốt BA (10/12 tại `SURREALDOLLS-15789`):** Chỉ `マスター` và `管理者` được xem tab `売上`; `監視員` **không được xem**.
- Phần lỗi của role `管理者` bị ẩn tab đã được fix ở `SURREALDOLLS-15807` (PR #2025, đã merge vào `develop`). Phần `監視員` ẩn tab là đúng Spec mới nhất (BE cũng chặn theo `SURREALDOLLS-15808`).

---

## 2. Kết quả Verify trực tiếp trên DEV Live

| STT | Role / Tài khoản | Bước kiểm thử | Kết quả kỳ vọng (Theo Spec chốt 10/12) | Kết quả thực tế trên DEV | Đánh giá | Evidence |
| :---: | :--- | :--- | :--- | :--- | :---: | :--- |
| 1 | **管理者** (`adm001`) | Đăng nhập DEV → mở `/users/413` và `/users/413?tab=revenue-analysis` | Hiển thị tab `売上` (6 tabs), truy cập và tải đầy đủ dữ liệu doanh thu AE800 | Hiển thị đủ 6 tab (`詳細`, `所持アイテム`, `利用履歴`, `課金情報`, `決済情報`, `売上`); mở `/users/413?tab=revenue-analysis` active đúng tab `売上`, hiển thị đủ dữ liệu (`総売上（円）: 18,660`, `総ポイント売上（P＋GP）: 16,250`...) | **PASS** | [evidence_AE800_15906_kanrisha_DEV_PASS_20261216.png](../../evidence/AE800/evidence_AE800_15906_kanrisha_DEV_PASS_20261216.png) |
| 2 | **監視員** (`staff1`) | Đăng nhập DEV → mở `/users/413?tab=revenue-analysis` | Ẩn tab `売上` (chỉ có 4 tabs), truy cập trực tiếp URL sẽ fallback về tab `詳細` | Chỉ hiển thị 4 tab (`詳細`, `所持アイテム`, `利用履歴`, `課金情報`), không có tab `売上`; truy cập trực tiếp `/users/413?tab=revenue-analysis` tự động fallback active tab `詳細` | **PASS (As Spec)** | [evidence_AE800_15906_kanshiin_DEV_PASS_20261216.png](../../evidence/AE800/evidence_AE800_15906_kanshiin_DEV_PASS_20261216.png) |

---

## 3. Mẫu Comment chuẩn để copy lên Backlog
```text
@Mume_ハイ（フロントエンド） @Mume_ウエン
Em đã verify lại trên môi trường DEV (https://admin-dev.surrealdolls.com) theo Spec đã chốt tại SURREALDOLLS-15789 (AC400 dòng 345 & AE800 dòng 3):
- Role 管理者 (adm001): Đã hiển thị tab 売上 (6 tab) và truy cập /users/413?tab=revenue-analysis tải dữ liệu bình thường → PASS.
- Role 監視員 (staff1): Ẩn tab 売上 (chỉ hiển thị 4 tab), truy cập trực tiếp /users/413?tab=revenue-analysis tự fallback về tab 詳細 → Đúng theo Spec mới nhất (監視員: ×).

=> Kết luận: PASS (As Spec). Đề xuất Closed ticket này ạ.
```
