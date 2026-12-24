# BÁO CÁO XÁC THỰC LỖI & RETEST (BUG VERIFICATION REPORT)
## Ticket: [SURREALDOLLS-15507](https://issoh.backlog.com/view/SURREALDOLLS-15507) - Màn hình: `AD301 / BB101`
### Môi trường xác thực: `STG` (`api-admin-stg a3841e5`) | Ngày kiểm tra: 14/12/2026

---

## 1. TỔNG QUAN & KẾT LUẬN
- **Mã Ticket:** `[SURREALDOLLS-15507]` — `[TECH DEBT] [AMBE-Agency] Chặn ghi đè target_uid khi race password, gọi revoke_password_sessions cho sub-admin & bật cờ AGENCY_OWNER_EMAIL_CHANGE_ENABLED`
- **Trạng thái Backlog:** `Need Verify (STG)`
- **Kết luận:** <span style="color:green; font-weight:bold;">VERIFIED PASS 100% (Full End-to-End trên STG)</span>
- **Đề xuất hành động:** Chuyển **`完了`** giao **Hiếu** (Tester cập nhật thủ công trên Backlog).
- **Actual Time:** `0.50h`

## 2. ĐỐI SOÁT CHI TIẾT (STG LIVE UI + API — Agency Test `id=42` `qa15536`)

| STT | Tiêu chí kiểm thử | Kết quả kỳ vọng | Kết quả thực tế trên STG | Đánh giá |
| :-: | :--- | :--- | :--- | :-: |
| **1** | **Step 1:** Master AD301 đổi MK đồng thời chuyển `停止中` (INACTIVE) | Lưu thành công (`200`); đăng nhập lại bằng MK mới bị từ chối | `PATCH /api/v1/agency/42/` (`status=2` + MK mới) → `HTTP 200`; đăng nhập bằng MK mới → `HTTP 401` | **PASS** |
| **2** | **Step 2:** Master AD301 chuyển lại `利用中` (ACTIVE) kèm MK mới | Lưu thành công (`200`); đăng nhập lại bằng MK mới thành công | `PATCH /api/v1/agency/42/` (`status=1` + MK mới) → `HTTP 200`; đăng nhập bằng MK mới → `HTTP 200 OK` | **PASS** |
| **3** | **Step 4:** Master AD301 đổi email オーナー (`AGENCY_OWNER_EMAIL_CHANGE_ENABLED`) | Luồng đổi email chạy bình thường (không báo 503), hiển thị `認証待ち` | Đổi sang `ngaphgg+verify15536_test@gmail.com` → `HTTP 200`, AD301 hiển thị `認証待ち：ngaphgg+verify15536_test@gmail.com`, hệ thống gửi mail xác nhận thành công | **PASS** |
| **4** | **Xác nhận link đổi email & thu hồi phiên cũ (End-to-End)** | Bấm `変更を確定する` thành công; phiên đăng nhập cũ bị hết hiệu lực (`401`); email cũ không đăng nhập được; email mới đăng nhập OK (`200`) | • UI hiện `メールアドレスの変更が完了しました。`<br>• Token phiên cũ bị thu hồi ngay: `HTTP 401` (`認証されていないアクセスです。再度ログインしてください。`)<br>• Email cũ (`ngaphgg+verify15536@gmail.com`): `HTTP 401`<br>• Email mới (`ngaphgg+verify15536_test@gmail.com`): **`HTTP 200 OK`** | **PASS** |

### Bằng chứng (UI + API):
- **Ảnh 1 — UI AD301 (`認証待ち：ngaphgg+verify15536_test@gmail.com`):** ![evidence_BB101_SURREALDOLLS-15507_STG_UI_PASS_20261214.png](../../evidence/BB101/evidence_BB101_SURREALDOLLS-15507_STG_UI_PASS_20261214.png)
- **Ảnh 2 — UI Xác nhận đổi email thành công (`メールアドレスの変更が完了しました。`):** ![evidence_BB101_SURREALDOLLS-15507_STG_EMAIL_CONFIRM_PASS_20261214.png](../../evidence/BB101/evidence_BB101_SURREALDOLLS-15507_STG_EMAIL_CONFIRM_PASS_20261214.png)
- **Ảnh 3 — Log API đối soát:** ![evidence_BB101_SURREALDOLLS-15507_STG_PASS_20261214.png](../../evidence/BB101/evidence_BB101_SURREALDOLLS-15507_STG_PASS_20261214.png)

## 3. MẪU COMMENT CHO BACKLOG
```markdown
【Kết quả Retest】: PASS 100% (STG — build api-admin-stg a3841e5)
• Trạng thái đề xuất: 完了 (giao Hiếu)
• Tài khoản test: Master (admin@admin.com) + 事務所 test qa15536 (ID=42)

• Nội dung đã kiểm tra trên STG (Full End-to-End):
  1. AD301 đổi mật khẩu đồng thời chuyển 停止中 (INACTIVE): Lưu thành công; thử đăng nhập lại bằng mật khẩu mới bị từ chối đúng kỳ vọng.
  2. AD301 chuyển lại 利用中 (ACTIVE) kèm mật khẩu mới: Lưu thành công; đăng nhập lại bình thường bằng mật khẩu mới.
  3. AD301 đổi email オーナー sang "ngaphgg+verify15536_test@gmail.com": Lưu thành công (cờ AGENCY_OWNER_EMAIL_CHANGE_ENABLED đã bật trên STG, không bị 503), màn AD301 hiển thị 「認証待ち：ngaphgg+verify15536_test@gmail.com」 và gửi mail xác nhận.
  4. Mở link xác nhận trong mail → bấm 「変更を確定する」 → màn hình báo 「メールアドレスの変更が完了しました。」:
     - Phiên đăng nhập cũ đang mở trước đó bị thu hồi ngay lập tức (HTTP 401 「認証されていないアクセスです。再度ログインしてください。」).
     - Đăng nhập bằng email cũ bị từ chối (HTTP 401); đăng nhập bằng email mới "ngaphgg+verify15536_test@gmail.com" thành công (HTTP 200 OK).

• Bằng chứng đính kèm (3 ảnh):
  - Ảnh AD301 (認証待ち): evidence_BB101_SURREALDOLLS-15507_STG_UI_PASS_20261214.png
  - Ảnh màn hình xác nhận đổi email thành công: evidence_BB101_SURREALDOLLS-15507_STG_EMAIL_CONFIRM_PASS_20261214.png
  - Ảnh log kiểm tra API: evidence_BB101_SURREALDOLLS-15507_STG_PASS_20261214.png
```
