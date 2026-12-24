# BÁO CÁO XÁC MINH LỖI TICKET SURREALDOLLS-15473
## [BUG] - [BA100][事務所 Login] - Khoá tài khoản sau nhiều lần đăng nhập sai: màn hiện nguyên message tiếng Anh "Too many failed login attempts. Please try again later."
### Áp dụng: Master Agent Policy (`GEMINI.md`) & Trụ cột 6 (`Universal_Rules/06_bug_reporting_rule.md`)

---

## 1. THÔNG TIN TỔNG QUAN

- **Ticket ID:** [SURREALDOLLS-15473](https://issoh.backlog.com/view/SURREALDOLLS-15473)
- **Màn hình / Phân hệ:** `BA100` — 事務所ログイン (Agency Login)
- **Môi trường định tuyến:** **DEV** (`https://admin-dev.surrealdolls.com/sign-in/agency` | API: `POST https://api-admin-dev.surrealdolls.com/api/v1/agency/auth/login/`)
- **Trạng thái Backlog tiếp nhận:** `Need Verify (Dev)` *(TUYỆT ĐỐI KHÔNG TỰ ĐỔI STATUS TRÊN BACKLOG)*
- **Bản sửa BE tham chiếu:** PR #2638 (`66410bdc`) — trả về `MSG271` tiếng Nhật kèm fallback `DEFAULT_MSG271_JA` + header `X-Error-Code: ERR_LOGIN_ATTEMPTS_EXCEEDED` và `Retry-After`
- **Thời lượng ước tính (Est):** `0.15h` (9 phút — Validate 7p + Update báo cáo 2p)
- **Thời lượng thực tế (Actual):** `0.12h` (7 phút)
- **Tester:** `NgaDTP` / `Antigravity QA`
- **Ngày kiểm tra:** `03/12/2026`
- **Kết luận:** **VERIFIED PASS 100% (ĐỀ XUẤT RESOLVED / CHUYỂN STG)**

---

## 2. KẾT QUẢ ĐỐI SOÁT TRỰC TIẾP TRÊN DEV

| # | Tiêu chí kiểm tra | Kỳ vọng (Expected) | Thực tế trên DEV live (Actual) | Đánh giá |
| :-: | :--- | :--- | :--- | :-: |
| 1 | Nhập sai mật khẩu 4 lần đầu (`verify_lockout_15473_dev`) | HTTP `401`, hiển thị message sai ID/mật khẩu tiếng Nhật | HTTP `401`: `{"detail":"メールアドレス・IDまたはパスワードが一致しません。もう一度入力してください。"}` | **PASS** |
| 2 | Nhập sai lần thứ 5 & 6 (kích hoạt lockout 15 phút) | HTTP `429`, trả về `MSG271` tiếng Nhật (không còn tiếng Anh, không lộ raw key `Message.MSG271`) | HTTP `429`: `{"detail":"ログイン試行回数が上限に達しました。しばらくしてから再度お試しください。"}` | **PASS** |
| 3 | Banner hiển thị trên UI `BA100` | Banner đầu card `BA100` hiển thị đúng `ログイン試行回数が上限に達しました。しばらくしてから再度お試しください。` | Hiển thị chính xác tiếng Nhật, không leak tiếng Anh | **PASS** |
| 4 | Header phân biệt Account Lockout vs IP Rate-Limit | Có `X-Error-Code: ERR_LOGIN_ATTEMPTS_EXCEEDED` và `Retry-After` (~900s) | `x-error-code: ERR_LOGIN_ATTEMPTS_EXCEEDED`, `retry-after: 843` | **PASS** |
| 5 | Kiểm tra tự động mở khóa sau 15 phút (lúc `13:29`, sau khi khóa lúc `11:40`) | Hết thời gian khóa 15 phút, đăng nhập lại không còn bị `429` | HTTP `401`: `{"detail":"メールアドレス・IDまたはパスワードが一致しません。もう一度入力してください。"}` (không còn `429` / `x-error-code` / `retry-after`) | **PASS** |

---

## 3. BẰNG CHỨNG XÁC THỰC (ATOMIC EVIDENCE)

- **Ảnh chụp UI BA100 có Highlight 3px (#16a34a):**
  - `evidence/BA100/evidence_BA100_SURREALDOLLS-15473_DEV_PASS_20261203.png`

---

## 4. MẪU COMMENT CHUẨN ĐỂ COPY LÊN BACKLOG

```text
[QA Verify - DEV] PASS

- Môi trường: DEV (https://admin-dev.surrealdolls.com/sign-in/agency)
- Tài khoản test: verify_lockout_15473_dev (nhập sai mật khẩu liên tiếp)
- Kết quả thực tế:
  1. Lần 1–4: API trả HTTP 401 đúng message tiếng Nhật.
  2. Lần 5–6 (lockout): API POST /api/v1/agency/auth/login/ trả HTTP 429:
     - Body: {"detail":"ログイン試行回数が上限に達しました。しばらくしてから再度お試しください。"} (đúng MSG271, không còn tiếng Anh / raw key).
     - Headers: x-error-code: ERR_LOGIN_ATTEMPTS_EXCEEDED, retry-after: 843.
  3. UI BA100 hiển thị đúng banner MSG271 tiếng Nhật.
- Đính kèm ảnh bằng chứng: evidence_BA100_SURREALDOLLS-15473_DEV_PASS_20261203.png
- Actual: 0.12h
```
