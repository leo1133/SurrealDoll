# BÁO CÁO XÁC THỰC LỖI & RETEST (BUG VERIFICATION REPORT)
## Ticket: [SURREALDOLLS-16138](https://issoh.backlog.com/view/SURREALDOLLS-16138) - Màn hình: `BD400`
### Môi trường xác thực: `STG` (`https://admin-stg.surrealdolls.com`) | Ngày kiểm tra: 24/12/2026
### Áp dụng: Quy chuẩn Trụ cột 6 (`Universal_Rules/06_bug_reporting_rule.md`) & Master Policy (`GEMINI.md`)

---

## 1. TỔNG QUAN TÌNH TRẠNG & KẾT LUẬN RETEST

- **Mã Ticket:** `[SURREALDOLLS-16138]` — `BD400[BUG] Lỗi: Nhập trực tiếp URL tab 決済情報 của liver 申請中 không hiện MSG254, bị chuyển về tab 詳細 | [BUG]`
- **Màn hình liên quan:** `BD400` (Liver Details — `決済情報`, Portal Agency)
- **Testcase liên quan:** `BD400-28`
- **Trạng thái Backlog tại thời điểm verify:** `Need Verify (STG)`
- **Môi trường kiểm tra:** `STG-Agency` (`https://admin-stg.surrealdolls.com/sign-in/agency`)
- **Tài khoản & Dữ liệu test:** Agency `agency123` (`ngaphgg+agency123@gmail.com`) | Liver ID `102` (`Yến Nguyễn 🐸`, `事務所ステータス = 申請中`)
- **Kết luận thẩm định:** <span style="color:green; font-weight:bold;">VERIFIED PASS 100% (FIXED)</span>
- **Đề xuất hành động:** Chuyển trạng thái ticket sang **`Resolved / Closed` (`処理済み`)** *(Tester cập nhật thủ công trên Backlog)*
- **Actual Time:** `0.25h` (15 phút retest live trên STG & đối soát DOM/Network)

---

## 2. KẾT QUẢ ĐỐI SOÁT CHI TIẾT TRÊN MÔI TRƯỜNG RETEST (STG)

| STT | Tiêu chí kiểm thử / Bước tái hiện | Kết quả kỳ vọng (Expected) | Kết quả thực tế trên live (Actual) | Đánh giá | Bằng chứng (Evidence) |
| :-: | :--- | :--- | :--- | :-: | :--- |
| **1** | **Truy cập trực tiếp URL tab `決済情報` của liver `申請中`**<br>`https://admin-stg.surrealdolls.com/agencies/liver/detail/102?tab=payment-information` | Hiển thị **MSG254** (`このライバーを閲覧する権限がありません。`), không bị redirect về tab `詳細`, không hiển thị `振込先口座`, không gọi API `/payment-info` và `/histories`. | URL giữ nguyên `?tab=payment-information` (không redirect); hiển thị đúng MSG254 (`このライバーを閲覧する権限がありません。`); 0 tab được render; không lộ `振込先口座`; Network không gọi `/payment-info` hay `/histories`. | **PASS** | [evidence_BD400_SURREALDOLLS-16138_STG_PASS_20261224.png](../../evidence/BD400/evidence_BD400_SURREALDOLLS-16138_STG_PASS_20261224.png) |
| **2** | **Regression — Mở URL chi tiết mặc định của liver `申請中`**<br>`https://admin-stg.surrealdolls.com/agencies/liver/detail/102` | Vào tab `詳細` bình thường, hiển thị trạng thái `申請中`, 5 tab thành viên (gồm `決済情報`) bị vô hiệu hóa (`disabled`), không lộ dữ liệu thanh toán. | Tab `詳細` mở bình thường (`aria-selected="true"`), hiển thị `申請中` (`この事務所への加入を申請しています`), toàn bộ 5 tab (`所持アイテム`, `利用履歴`, `課金情報`, `決済情報`, `売上`) đều `disabled: true`, không hiển thị `振込先口座`. | **PASS** | Live verified trên STG |

---

## 3. PHÂN TÍCH NGUYÊN NHÂN & DỮ LIỆU ĐỐI SOÁT KỸ THUẬT

### 3.1. Nguyên nhân gốc (Root Cause) & Phạm vi Fix:
> Frontend (`src/components/features/agency/liver/detail/AgencyLiverDetailTabsLayout.tsx`, PR `#2076` / `#2077`) đã bổ sung điều kiện `(isPendingMember && tab === AgencyLiverDetailTabs.PaymentInformation)` vào luồng `denied`, giúp render ngay **MSG254** (`このライバーを閲覧する権限がありません。`) mà không mount component `AgencyPaymentInformation` và không tự động redirect về tab `詳細`.

### 3.2. Network Log thực tế trên STG (`?tab=payment-information`, Liver `102`):
- `GET https://admin-stg.surrealdolls.com/agencies/liver/detail/102?tab=payment-information` → `200`
- `GET https://admin-stg.surrealdolls.com/api/auth/session` → `200`
- `GET https://api-admin-stg.surrealdolls.com/api/v1/my-agency/` → `200`
- `GET https://api-admin-stg.surrealdolls.com/api/v1/my-agency/users/102` → `200`
- `POST https://api-admin-stg.surrealdolls.com/api/v1/common/generate_presigned_url_for_view/` → `200`
- **Xác nhận:** Không phát sinh request tới `/payment-info` hoặc `/histories`.

### 3.3. Ảnh bằng chứng với Viền Highlight 3px:
- ![evidence_BD400_SURREALDOLLS-16138_STG_PASS_20261224.png](../../evidence/BD400/evidence_BD400_SURREALDOLLS-16138_STG_PASS_20261224.png)

---

## 4. MẪU COMMENT CHUẨN SẴN SÀNG CHO BACKLOG

```markdown
【Retest Result】: PASS (STG)
• Môi trường: STG-Agency (`https://admin-stg.surrealdolls.com`) — Tài khoản `agency123`
• Dữ liệu test: Liver ID `102` (`Yến Nguyễn 🐸`, `事務所ステータス = 申請中`)
• Kết quả kiểm tra:
  1. Truy cập trực tiếp URL `/agencies/liver/detail/102?tab=payment-information`:
     - URL giữ nguyên `?tab=payment-information`, không bị redirect về tab `詳細`.
     - Hiển thị đúng MSG254: `このライバーを閲覧する権限がありません。`
     - Không hiển thị `振込先口座`, 0 tab được render, Network không gọi `/payment-info` và `/histories`.
  2. Regression `/agencies/liver/detail/102`:
     - Mở tab `詳細` bình thường, hiển thị trạng thái `申請中`, 5 tab thành viên (gồm `決済情報`) bị disable.
• Trạng thái đề xuất: Resolved / Closed (`処理済み`)
• Bằng chứng xác thực: `evidence_BD400_SURREALDOLLS-16138_STG_PASS_20261224.png`
```

> ⚠️ **LƯU Ý BẢO MẬT:** Agent TUYỆT ĐỐI không tự ý đổi trạng thái trên Backlog. Người dùng vui lòng kiểm tra và cập nhật trạng thái thủ công trên Backlog.
