# Báo cáo Verify Bug — SURREALDOLLS-14476

## 1. Thông tin chung
- **Ticket:** [SURREALDOLLS-14476](https://issoh.backlog.com/view/SURREALDOLLS-14476) — `[QA][BA confirm] Flutter câu 91, 92 – K202: message cho lỗi xung đột liên kết SNS và cho liên kết / huỷ liên kết thành công`
- **Màn hình:** `K202` (`アカウント設定` / Account Setting)
- **Môi trường:** **STG** — App **Build version `202`** (Label STG v61)
- **Ngày kiểm thử:** `2026-12-17`
- **Tài khoản test:**
  - **User ID `149`**: Đã liên kết sẵn tài khoản LINE, X, Google.
  - **User ID `123`** (`RzWc92qAJNho0kSqu8ImYUTbsFG2`): Tài khoản thực hiện liên kết trùng / liên kết mới / hủy liên kết.
- **Kết luận tổng:** **NG (REOPEN)** — giao `Mume_ウエン（モバイル）` (lỗi ở case **LINE trùng tài khoản khác**).

---

## 2. Bảng đối soát kết quả kiểm thử (STG Build 202)

| # | Kịch bản kiểm thử | Tiền đề & Thao tác | Mong đợi (Spec K202 mục 9 / Common MSG) | Thực tế (STG Build 202) | Kết quả | Evidence |
| :-: | :--- | :--- | :--- | :--- | :-: | :--- |
| 1 | **Google trùng tài khoản khác** (`CMMSG67`) | Google đã liên kết với User ID `149`; User ID `123` liên kết trùng Google đó. | 「このSNSアカウントはすでに別のアカウントに連携されています。」 | Hiển thị đúng `CMMSG67`, giữ nguyên `未連携`. | **PASS** ✅ | [Google conflict](../../evidence/K202/evidence_K202_SURREALDOLLS-14476_Google_conflict_CMMSG67_STG_PASS_20261217.jpg) |
| 2 | **X trùng tài khoản khác** (`CMMSG67`) | X đã liên kết với User ID `149`; User ID `123` liên kết trùng X đó. | 「このSNSアカウントはすでに別のアカウントに連携されています。」 | Hiển thị đúng `CMMSG67`, giữ nguyên `未連携`. | **PASS** ✅ | [X conflict](../../evidence/K202/evidence_K202_SURREALDOLLS-14476_X_conflict_CMMSG67_STG_PASS_20261217.jpg) |
| 3 | **LINE trùng tài khoản khác** (`CMMSG67`) | LINE đã liên kết với User ID `149`; User ID `123` liên kết trùng LINE đó. | 「このSNSアカウントはすでに別のアカウントに連携されています。」 | Hiển thị 「**このユーザーは既に登録されています。**」 (sai message so với `CMMSG67`). | **FAIL** ❌ | [LINE conflict](../../evidence/K202/evidence_K202_SURREALDOLLS-14476_LINE_conflict_STG_FAIL_20261217.jpg) |
| 4 | **Liên kết Google thành công** (`CMMSG70`) | User ID `123` liên kết tài khoản Google chưa dùng (`ngaphg22@gmail.com`). | Cập nhật email ngay trên K202 + snackbar tự tắt 「連携しました。」 | Cập nhật `ngaphg22@gmail.com` + hiện snackbar 「連携しました。」 | **PASS** ✅ | [Google link](../../evidence/K202/evidence_K202_SURREALDOLLS-14476_Google_link_CMMSG70_STG_PASS_20261217.jpg) |
| 5 | **Hủy liên kết Google thành công** (`CMMSG71`) | User ID `123` hủy liên kết Google vừa liên kết. | Cập nhật về `未連携` + snackbar tự tắt 「連携を解除しました。」 | Cập nhật `未連携` + hiện snackbar 「連携を解除しました。」 | **PASS** ✅ | [Google unlink](../../evidence/K202/evidence_K202_SURREALDOLLS-14476_Google_unlink_CMMSG71_STG_PASS_20261217.jpg) |
| 6 | **Người dùng hủy giữa chừng** (`MSG267`) | Bấm liên kết SNS rồi hủy/đóng ở màn đăng nhập SNS. | Giữ nguyên `未連携`, hiển thị `MSG267` 「アカウント連携に失敗しました。連携する場合は、もう一度お試しください。」 (theo `SURREALDOLLS-14797`). | Hiển thị đúng `MSG267`, giữ nguyên `未連携`. | **PASS** ✅ | [Cancel MSG267](../../evidence/K202/evidence_K202_SURREALDOLLS-14476_cancel_MSG267_STG_PASS_20261217.png) |

---

## 3. Mẫu Comment Backlog (Case FAIL — Reopen)

```text
[Verify STG - Build 202] Kết quả: NG (REOPEN)

■ Môi trường: STG — Build 202 — [Tên máy Android + OS]

■ Case FAIL (Bước 2 — Liên kết LINE trùng tài khoản khác):
- Tiền đề: Tài khoản LINE đã được liên kết với User ID 149.
- Thao tác: Đăng nhập User ID 123 (Account ID: RzWc92qAJNho0kSqu8ImYUTbsFG2) → vào K202 (アカウント設定) → thực hiện liên kết trùng tài khoản LINE đó.
- Thực tế: Hiển thị 「このユーザーは既に登録されています。」
- Mong đợi (Spec K202 mục 9 / CMMSG67): Hiển thị 「このSNSアカウントはすでに別のアカウントに連携されています。」

■ Evidence:
(Đính kèm ảnh chụp màn hình evidence_K202_SURREALDOLLS-14476_LINE_conflict_STG_FAIL_20261217.jpg)

→ Nhờ @Mume_ウエン（モバイル） kiểm tra và map lại message lỗi xung đột cho luồng LINE sang CMMSG67 giúp mình nhé.
```
