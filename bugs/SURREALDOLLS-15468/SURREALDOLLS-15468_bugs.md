# Báo Cáo Xác Thực (STG Verify Report) — SURREALDOLLS-15468

## 1. Thông tin chung
- **Ticket:** [SURREALDOLLS-15468](https://issoh.backlog.com/view/SURREALDOLLS-15468)
- **Tiêu đề:** `[BUG] - [FE Web][A100/A202] - (1) TK chưa đăng ký vào màn onboarding cũ thay vì MSG191; (2) お問い合わせ lỗi 422 gom 1 câu, mất message BE; (3) Đăng xuất khi mạng lỗi không chuyển trang, không thông báo`
- **Môi trường Verify:** **STG Web User** (`https://stg.surrealdolls.com`)
- **Thời gian Verify:** `2026-12-10 13:08 – 13:23 (GMT+7)`
- **Kết quả tổng thể:** **PASS** ✅
- **Đề xuất trạng thái Backlog:** **完了 / Closed**, giao lại **`Mume_キム（フロント）`** *(theo hướng dẫn comment #20; Agent không tự đổi trạng thái trên Backlog)*

---

## 2. Bảng đối soát kết quả kiểm thử (STG)

| Hạng mục | Kịch bản kiểm thử | Kết quả thực tế (STG) | Trạng thái |
| :--- | :--- | :--- | :-: |
| **Lỗi 1 — A100 (TK SNS chưa đăng ký → `MSG191`)** | Đăng nhập `https://stg.surrealdolls.com/ja/sign-in` bằng tài khoản Google chưa đăng ký App STG | Hiện chính xác toast **`MSG191`**: `このアカウントはまだシステムに登録されていません。登録するにはアプリをインストールしてください。`; ở nguyên trang `/ja/sign-in`, **KHÔNG** chuyển sang màn onboarding cũ (`/me/profile/onboarding`). | **PASS** ✅ |
| **Lỗi 2 — A202 (`お問い合わせ` 422)** | Truy cập `https://stg.surrealdolls.com/ja/inquiry`, nhập sai định dạng email (`test@invalid`) + tên 300 ký tự → gửi (`POST /api/bff/inquiry/`) | API trả **HTTP 422** với 2 lỗi field từ BE. UI hiển thị trực tiếp message tiếng Nhật của BE ngay dưới từng ô:<br>• `ユーザー名`: `ユーザー名は文字数が多すぎます。100文字以内で入力してください。`<br>• `メールアドレス`: `無効なメールアドレスです。`<br>• Không có toast chung `"invalid input"`, không có chữ tiếng Anh thô. | **PASS** ✅ |
| **Lỗi 3 — Đăng xuất khi mạng lỗi (`Offline`)** | Đang đăng nhập Web → bật DevTools `Offline` → bấm `ログアウト` | Đã bắt lỗi `logout` khi Offline (`net::ERR_INTERNET_DISCONNECTED`), xoá phiên local và chuyển hướng về `stg.surrealdolls.com/ja/sign-in` (không còn đứng im không phản hồi như lỗi cũ). | **PASS** ✅ |

---

## 3. Bằng chứng trực quan (Evidence có highlight 3px)
- **A100 — Toast `MSG191` khi đăng nhập TK Google chưa đăng ký:**
  [evidence_A100_SURREALDOLLS-15468_MSG191_STG_PASS_20261210.png](../../evidence/A100_A202/evidence_A100_SURREALDOLLS-15468_MSG191_STG_PASS_20261210.png)
- **A202 `お問い合わせ` — Lỗi 422 hiển thị message BE theo từng field:**
  [evidence_A202_SURREALDOLLS-15468_422_STG_PASS_20261210.png](../../evidence/A100_A202/evidence_A202_SURREALDOLLS-15468_422_STG_PASS_20261210.png)

---

## 4. Mẫu Comment cho Backlog (Sẵn sàng copy)
```text
@Mume_キム（フロント） cc @Mume_ウエン
Em đã verify E2E cả 3 hạng mục trên môi trường STG (https://stg.surrealdolls.com) → PASS ạ:

1. A100 (TK Google chưa đăng ký app): hiện chính xác toast MSG191 (このアカウントはまだシステムに登録されていません。登録するにはアプリをインストールしてください。) và giữ nguyên ở màn /ja/sign-in, KHÔNG chuyển sang màn onboarding cũ.
2. A202 (お問い合わせ — POST /api/bff/inquiry/ trả HTTP 422): hiển thị trực tiếp message tiếng Nhật từ BE ngay dưới từng ô sai (ユーザー名は文字数が多すぎます。100文字以内で入力してください。 / 無効なメールアドレスです。), không gom thành toast chung, không có chữ tiếng Anh thô.
3. Đăng xuất khi tắt mạng (DevTools Offline): đã xử lý lỗi mạng khi logout, xoá phiên local và chuyển hướng về /ja/sign-in (không còn đứng im không chuyển trang như trước).
```
