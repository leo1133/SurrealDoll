# Báo Cáo Xác Thực Ticket: SURREALDOLLS-15463

- **Ticket:** [SURREALDOLLS-15463](https://issoh.backlog.com/view/SURREALDOLLS-15463)
- **Tiêu đề:** `[BUG] - [BE][Tài khoản ngân hàng] - (1) Giới hạn gửi lại OTP tính cả lần gửi đầu; (2) Cooldown 5 phút (MSG240) áp cả K9061; (3) Đang đổi TK, GET trả PENDING_CHANGE / is_registered=false`
- **Môi trường kiểm thử:** STG (`https://api-stg.surrealdolls.com`, build `api-stg e351cb3` + App STG `1.0.0+201`) | Tài khoản test: `ngadtp@mumesoft.vn` (`ng***p@mumesoft.vn`)
- **Trạng thái trên Backlog:** `Need Verify (STG)` *(KHÔNG tự ý thay đổi trạng thái trên Backlog)*
- **Ngày verify:** `2026-12-15`
- **Kết luận tổng thể:** **PASS (5/5 bước)** — Đề xuất chuyển trạng thái `完了 (Closed)` và giao lại **Hai (`Mume_ハイ（フロントエンド）`)**.

---

## Bảng Đối Soát 5 Bước Verify STG

| Bước | Nội dung kiểm tra | Kết quả thực tế trên STG | Kết luận |
| :---: | :--- | :--- | :---: |
| **1** | K9061 gửi OTP lần đầu (`is_resend=false`) + K9062 gửi lại **5 lần** (`is_resend=true`, mỗi lần cách >5p trong cùng 1 giờ) → cả 5 lần thành công; **lần gửi lại thứ 6** → `MSG241` | - Lần gửi đầu (`11:05:16`): `HTTP 200` (`確認コードを送信しました。`)<br>- Resend #1 (`11:11:28`), #2 (`11:17:22`), #3 (`11:23:10`), #4 (`11:28:43`), **#5 (`11:49:14`)**: đều **`HTTP 200`** (`Verification code resent successfully.`)<br>- **Resend #6 (`11:54:49`)**: **`HTTP 400`** — **`MSG241`** (`"You have reached the resend limit. Please try again later."`) | **PASS** |
| **2** | Ở K9062 bấm gửi lại trong vòng 5 phút → `MSG240` | - API (`11:05:17`, `is_resend=true`): **`HTTP 400`** — **`MSG240`** (`"You can resend the verification code 5 minutes after it was sent. Please wait a moment."`)<br>- App STG (màn K9062): Hiển thị đúng popup `MSG240` | **PASS** |
| **3** | Nhập OTP đúng hoàn tất đăng ký TK A (`1234567`) → ngay trong 5 phút quay lại K9061 nhập TK B (`7654321`) và gửi OTP → không bị `MSG240` | - `POST /verify-otp` (`11:58:40`, OTP `123684`): `HTTP 200` (`status: 1`, `認証済み`, `account_number: "1234567"`)<br>- `POST /request-otp` (`11:59:02`, `is_resend=false`, TK B `7654321` — sau 22 giây): **`HTTP 200`** (`確認コードを送信しました。`), KHÔNG bị `MSG240` | **PASS** |
| **4** | TK đang `認証済み` → K9061 xin OTP đổi sang TK B rồi **bỏ dở** → `GET /users/bank-account` giữ nguyên TK cũ A `認証済み` | - `GET /api/v1/users/bank-account` (`11:59:03`): **`HTTP 200`** — trả về nguyên **TK cũ A (`1234567` / `****567`)**, `status: 1`, `status_label: "認証済み"`, `is_registered: true` (KHÔNG trả `PENDING_CHANGE` / `変更認証待ち` / `is_registered: false`) | **PASS** |
| **5** | Nhập đúng OTP (`194585`) cho TK B (`7654321`) → cập nhật TK mới `認証済み` | - `POST /verify-otp` (`11:59:59`, OTP `194585`): **`HTTP 200`**<br>- `GET /api/v1/users/bank-account` (`12:00:00`): **`HTTP 200`** — cập nhật đúng sang **TK B (`7654321` / `****321`)**, `status: 1`, `status_label: "認証済み"`, `is_registered: true` | **PASS** |

---

## Mẫu Comment Backlog (Copy-Ready)

```text
Đã verify đầy đủ 5/5 bước trên STG (api-stg e351cb3 + App STG 1.0.0+201, tài khoản test ngadtp@mumesoft.vn) ngày 15/12/2026:
1. [Bước 1 - Giới hạn gửi lại 5 lần/giờ không tính lần gửi đầu]:
   - Lần gửi đầu (11:05:16, is_resend=false): 200 OK.
   - Resend #1 (11:11:28), #2 (11:17:22), #3 (11:23:10), #4 (11:28:43), #5 (11:49:14) (mỗi lần cách >5 phút trong cùng 1 giờ): cả 5 lần đều 200 OK, nhận email OTP bình thường.
   - Resend #6 (11:54:49): 400 Bad Request -> MSG241 ("You have reached the resend limit. Please try again later.") -> PASS.
2. [Bước 2 - Cooldown 5 phút ở K9062]: Gửi lại trong vòng 5 phút (cả API 11:05:17 và UI App K9062) đều trả MSG240 ("You can resend the verification code 5 minutes after it was sent. Please wait a moment.") -> PASS.
3. [Bước 3 - K9061 không bị MSG240 trong 5 phút]: Đăng ký xong TK A (1234567) lúc 11:58:40 -> ngay sau 22 giây (11:59:02) gọi K9061 đổi sang TK B (7654321, is_resend=false) trả 200 OK, nhận OTP bình thường, không bị MSG240 -> PASS.
4. [Bước 4 - Bỏ dở OTP khi đổi TK]: GET /api/v1/users/bank-account (11:59:03) vẫn giữ nguyên TK cũ A (1234567 / ****567), status=1, status_label="認証済み", is_registered=true (không trả PENDING_CHANGE / 変更認証待ち / is_registered=false) -> PASS.
5. [Bước 5 - Nhập đúng OTP đổi TK]: Verify OTP (11:59:59) -> GET /api/v1/users/bank-account (12:00:00) cập nhật đúng sang TK mới B (7654321 / ****321), status=1, status_label="認証済み", is_registered=true -> PASS.

=> Kết quả: PASS (5/5). Đề xuất chuyển trạng thái 完了 (Closed) và giao lại Hai (@Mume_ハイ（フロントエンド）).
```
