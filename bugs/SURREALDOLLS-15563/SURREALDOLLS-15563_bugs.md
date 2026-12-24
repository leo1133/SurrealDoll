# BÁO CÁO XÁC THỰC LỖI & RETEST (BUG VERIFICATION REPORT)
## Ticket: [SURREALDOLLS-15563](https://issoh.backlog.com/view/SURREALDOLLS-15563) - Màn hình: `AA000 / BA100`
### Môi trường xác thực: `STG` (`api-admin-stg a3841e5`) | Ngày kiểm tra: 14/12/2026

---

## 1. TỔNG QUAN & KẾT LUẬN
- **Mã Ticket:** `[SURREALDOLLS-15563]` — `[AA000][BA100][BE][CR] - Khoá tài khoản đăng nhập: đổi ngưỡng 5 lần / 15 phút → 10 lần sai liên tiếp / tự mở sau 30 phút (マスター + 事務所)`
- **Trạng thái Backlog:** `Need Verify (STG)`
- **Kết luận:** <span style="color:green; font-weight:bold;">VERIFIED PASS 100% (BA100 Steps 1–4)</span>
  - **Cấu hình thực tế trên STG:** Đúng **10 lần sai liên tiếp / tự mở khoá sau `1800` giây (30 phút)**.
  - **Thời điểm khoá TK `qa15536`:** `09:48:31 (+07:00)` (`11:48:31 JST`)
  - **Thời điểm đăng nhập lại thành công sau 30 phút:** `10:19:24 (+07:00)` (`12:19:24 JST`) → **`HTTP 200 OK`**, vào thẳng màn hình `事務所詳細` không cần màn mở khoá.
- **Đề xuất hành động:** Chuyển **`完了`** giao **Hiếu** (Tester cập nhật thủ công trên Backlog).
- **Actual Time:** `0.50h`

---

## 2. ĐỐI SOÁT CHI TIẾT (STG LIVE UI + API — TK riêng `qa15536`)

| STT | Tiêu chí kiểm thử | Kết quả kỳ vọng | Kết quả thực tế trên STG | Đánh giá |
| :-: | :--- | :--- | :--- | :-: |
| **1** | **Step 1:** Nhập sai MK 9 lần liên tiếp → lần 10 nhập đúng MK | 9 lần đầu báo sai MK (`401`), không khoá ở lần 5; lần 10 đăng nhập thành công (`200`) và reset bộ đếm | Lần 1–9: `HTTP 401`; Lần 10 (đúng MK): **`HTTP 200 OK`** | **PASS** |
| **2** | **Step 2:** Nhập sai MK 10 lần liên tiếp (lúc `09:48:31`) | Lần 10 khoá tài khoản, trả `HTTP 429` + `Retry-After: 1800` (30 phút) + `MSG271` tiếng Nhật | Lần 10: **`HTTP 429`**, `ERR_LOGIN_ATTEMPTS_EXCEEDED`, **`Retry-After: 1800`**, UI BA100 hiện đúng `ログイン試行回数が上限に達しました。しばらくしてから再度お試しください。` (`MSG271`) | **PASS** |
| **3** | **Step 3:** Trong 30 phút bị khoá, nhập **ĐÚNG** MK bằng cả **ID** (`qa15536`) và **Email** (`ngaphgg+verify15536@gmail.com`) | Cả 2 định danh đều vẫn bị chặn `MSG271` | Cả ID và Email đều trả **`HTTP 429`**, `ERR_LOGIN_ATTEMPTS_EXCEEDED`, `Retry-After: 1707` (và lúc `10:12` còn `333s`), hiện `MSG271` | **PASS** |
| **4** | **Step 4:** Sau 30 phút (lúc `10:19:24`) đăng nhập lại bằng `qa15536` | Tự mở khoá, đăng nhập thành công không cần màn mở khoá | API trả **`HTTP 200 OK`** (`03:19:24 UTC` / `10:19:24` giờ VN); đăng nhập trên UI BA100 vào thẳng màn hình `事務所詳細` (`QA Owner`) thành công | **PASS** |

### Bằng chứng (UI + API):
- **Ảnh 1 — UI BA100 lúc bị khoá (Step 2, `09:48:31`, hiện `MSG271`):** ![evidence_BA100_SURREALDOLLS-15563_STG_UI_PASS_20261214.png](../../evidence/BA100/evidence_BA100_SURREALDOLLS-15563_STG_UI_PASS_20261214.png)
- **Ảnh 2 — UI BA100 lúc tự mở khoá sau 30 phút (Step 4, `10:19:24`, đăng nhập thành công):** ![evidence_BA100_SURREALDOLLS-15563_STG_UNLOCK_PASS_20261214.png](../../evidence/BA100/evidence_BA100_SURREALDOLLS-15563_STG_UNLOCK_PASS_20261214.png)
- **Ảnh 3 — Log API (Steps 1–3, `Retry-After: 1800s` & `1707s`):** ![evidence_BA100_SURREALDOLLS-15563_STG_PASS_20261214.png](../../evidence/BA100/evidence_BA100_SURREALDOLLS-15563_STG_PASS_20261214.png)

---

## 3. MẪU COMMENT CHO BACKLOG
```markdown
【Kết quả Retest】: PASS 100% (STG — build api-admin-stg a3841e5, BA100 Steps 1–4)
• Trạng thái đề xuất: 完了 (giao Hiếu)
• Tài khoản test riêng: 事務所 qa15536 (ID=42, email ngaphgg+verify15536@gmail.com — không dùng TK chung của team)

• Nội dung đã kiểm tra trên STG (BA100 事務所ログイン):
  1. Nhập sai mật khẩu 9 lần liên tiếp → lần 10 nhập đúng mật khẩu → Đăng nhập thành công (không còn bị khoá ở lần 5; bộ đếm đã reset về 0).
  2. Nhập sai mật khẩu 10 lần liên tiếp (thời điểm bị khoá: 09:48:31 giờ VN / 11:48:31 JST) → Lần 10 bị khoá tài khoản, màn hình BA100 hiển thị đúng thông báo tiếng Nhật MSG271 「ログイン試行回数が上限に達しました。しばらくしてから再度お試しください。」 (API trả Retry-After: 1800 giây = 30 phút).
  3. Trong thời gian bị khoá: nhập ĐÚNG mật khẩu bằng cả 事務所ID (qa15536) lẫn Email (ngaphgg+verify15536@gmail.com) → Cả 2 vẫn bị chặn và báo MSG271 (kiểm tra lúc 09:50 còn 1707s; lúc 10:12 còn 333s).
  4. Sau 30 phút (thời điểm đăng nhập lại: 10:19:24 giờ VN / 12:19:24 JST): nhập đúng mật khẩu → Tài khoản tự mở khoá, đăng nhập thành công vào màn hình 事務所詳細 (HTTP 200 OK).

• Bằng chứng đính kèm (3 ảnh):
  - Ảnh UI lúc bị khoá (09:48:31 — MSG271): evidence_BA100_SURREALDOLLS-15563_STG_UI_PASS_20261214.png
  - Ảnh UI tự mở khoá sau 30 phút (10:19:24 — Login OK): evidence_BA100_SURREALDOLLS-15563_STG_UNLOCK_PASS_20261214.png
  - Ảnh log API (Steps 1–3): evidence_BA100_SURREALDOLLS-15563_STG_PASS_20261214.png
```
