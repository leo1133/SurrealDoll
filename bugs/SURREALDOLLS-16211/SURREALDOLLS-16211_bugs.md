# BÁO CÁO XÁC THỰC LỖI & RETEST (BUG VERIFICATION REPORT)
## Ticket: [SURREALDOLLS-16211](https://issoh.backlog.com/view/SURREALDOLLS-16211) - Màn hình: `AD3033`
### Môi trường xác thực: `DEV` | Ngày kiểm tra: 22/12/2026
### Áp dụng: Quy chuẩn Trụ cột 6 (`Universal_Rules/06_bug_reporting_rule.md`) & Master Policy (`GEMINI.md`)

---

## 1. TỔNG QUAN TÌNH TRẠNG & KẾT LUẬN RETEST

- **Mã Ticket:** `[SURREALDOLLS-16211]` — `[BUG] - [AD3033] - Tên file PDF tải về sai quy tắc đặt tên theo Spec`
- **Màn hình liên quan:** `AD3033` (Modal `支払明細書` trên `AD303` — Agency Revenue Analysis)
- **Môi trường kiểm tra:** `DEV` (`https://admin-dev.surrealdolls.com/agencies/detail/224?tab=revenue`, tài khoản `admin@admin.com` — Role `マスター`, đúng theo trạng thái `Need Verify (Dev)`)
- **Kết luận thẩm định:** <span style="color:green; font-weight:bold;">VERIFIED PASS 100% (FIXED)</span>
- **Đề xuất hành động:** Chuyển trạng thái ticket sang **`Resolved / Closed`** *(Tester cập nhật thủ công trên Backlog)*
- **Actual Time:** `0.25h` (15 phút retest live trên DEV, kiểm tra Network Header, Download Event & nội dung file PDF)

---

## 2. KẾT QUẢ ĐỐI SOÁT CHI TIẾT TRÊN MÔI TRƯỜNG RETEST (DEV)

| STT | Tiêu chí kiểm thử / Bước tái hiện | Kết quả kỳ vọng (Expected) | Kết quả thực tế trên live (Actual) | Đánh giá | Bằng chứng (Evidence) |
| :-: | :--- | :--- | :--- | :-: | :--- |
| **1** | Mở `AD303` của Agency `a001` (`/agencies/detail/224?tab=revenue`), chọn tháng `2026/11` trong bảng `報酬履歴` và click icon `支払明細書` | Mở Modal `AD3033`, hiển thị đúng `事務所ID = a001` | Modal `AD3033` mở thành công (`明細書番号 = 10`, `支払日 = 2026年12月18日`, `支払い金額 = ￥1,500`), trường `事務所ID` hiển thị **`a001`** | **PASS** | [evidence_AD3033_SURREALDOLLS-16211_DEV_PASS_20261222.png](file:///home/nga/Documents/SurrealDoll/evidence/AD3033/evidence_AD3033_SURREALDOLLS-16211_DEV_PASS_20261222.png) |
| **2** | Click nút `ダウンロード` (Item No. 76) trên Modal `AD3033` và kiểm tra tên file PDF tải về | Tên file đúng quy tắc Spec `ID-{agencyID}_{YYYYMM}_支払明細書.pdf` → **`ID-a001_202611_支払明細書.pdf`** | File tải xuống thực tế trong `~/Downloads`: **`ID-a001_202611_支払明細書.pdf`** (`3.1 kB`, `12/22/26 2:09:10 PM`, đối chiếu ngay bên dưới file lỗi cũ `ID-224_2026-11_支払明細書.pdf`); HTTP `200`, header `Content-Disposition: attachment; filename*=UTF-8''ID-a001_202611_%E6%94%AF%E6%89%95%E6%98%8E%E7%B4%B0%E6%9B%B8.pdf` | **PASS** | [evidence_AD3033_SURREALDOLLS-16211_DEV_PASS_FILENAME_20261222.png](file:///home/nga/Documents/SurrealDoll/evidence/AD3033/evidence_AD3033_SURREALDOLLS-16211_DEV_PASS_FILENAME_20261222.png) |
| **3** | Kiểm tra nội dung file PDF vừa tải về (3,133 bytes) | File PDF hợp lệ, dòng `事務所ID` bên trong file hiển thị `a001` (không phải `224`) | Mở trực tiếp file `ID-a001_202611_支払明細書.pdf` trên Chrome PDF Viewer xác nhận hiển thị đúng `明細書番号: 10`, `支払日: 2026年12月18日`, `支払い金額: ￥1,500`, `事務所名: a001`, **`事務所ID: a001`** | **PASS** | [evidence_AD3033_SURREALDOLLS-16211_DEV_PASS_PDF_CONTENT_20261222.png](file:///home/nga/Documents/SurrealDoll/evidence/AD3033/evidence_AD3033_SURREALDOLLS-16211_DEV_PASS_PDF_CONTENT_20261222.png) |

---

## 3. PHÂN TÍCH NGUYÊN NHÂN & DỮ LIỆU ĐỐI SOÁT KỸ THUẬT

### 3.1. Nguyên nhân gốc & Bản sửa lỗi (Root Cause & Fix):
> Trước khi sửa, hệ thống dùng numeric DB ID (`224`) thay vì `事務所ID` (`agency_code = a001`) và định dạng tháng có dấu gạch ngang (`2026-11`), sinh ra tên file `ID-224_2026-11_支払明細書.pdf`.
> BE ([PR #2891](https://github.com/mumesoft/surreal-app-backend/pull/2891)) và FE ([PR #2118](https://github.com/mumesoft/surreal-app-frontend/pull/2118)) đã được merge lên `develop`, chuẩn hóa sử dụng `agency_code` (`a001`) và định dạng tháng `YYYYMM` (`202611`) cho cả header `Content-Disposition`, tên file download phía FE, và nội dung `事務所ID` trong PDF/Modal.

### 3.2. Log API & Network thực tế trên DEV:
- **Request URL:** `GET https://api-admin-dev.surrealdolls.com/api/v1/agency/224/revenue/rewards/10/statement?agency_type=corporation&format=pdf`
- **HTTP Status:** `200 OK`
- **Header `Content-Disposition`:** `attachment; filename*=UTF-8''ID-a001_202611_%E6%94%AF%E6%89%95%E6%98%8E%E7%B4%B0%E6%9B%B8.pdf`
- **Decoded / Suggested Filename:** `ID-a001_202611_支払明細書.pdf`
- **PDF Size:** `3,133 bytes` (`事務所ID: a001`)

### 3.3. Ảnh bằng chứng với Viền Highlight (3px `#16a34a`):
- **Tên file PDF tải về thực tế (`~/Downloads`):** ![evidence_AD3033_SURREALDOLLS-16211_DEV_PASS_FILENAME_20261222.png](file:///home/nga/Documents/SurrealDoll/evidence/AD3033/evidence_AD3033_SURREALDOLLS-16211_DEV_PASS_FILENAME_20261222.png)
- **Nội dung file PDF (`事務所ID: a001`):** ![evidence_AD3033_SURREALDOLLS-16211_DEV_PASS_PDF_CONTENT_20261222.png](file:///home/nga/Documents/SurrealDoll/evidence/AD3033/evidence_AD3033_SURREALDOLLS-16211_DEV_PASS_PDF_CONTENT_20261222.png)
- **Modal AD3033 trên DEV:** ![evidence_AD3033_SURREALDOLLS-16211_DEV_PASS_20261222.png](file:///home/nga/Documents/SurrealDoll/evidence/AD3033/evidence_AD3033_SURREALDOLLS-16211_DEV_PASS_20261222.png)

---

## 4. MẪU COMMENT CHUẨN SẴN SÀNG CHO BACKLOG

```markdown
【Retest Result】: PASS (DEV)
• Trạng thái đề xuất: Resolved / Closed
• Nội dung kiểm tra:
  - Môi trường: DEV Admin (https://admin-dev.surrealdolls.com/agencies/detail/224?tab=revenue), tài khoản admin@admin.com
  - Mở Modal AD3033 (支払明細書) của bản ghi tháng 2026/11 (明細書番号: 10) và bấm ダウンロード:
    + Tên file PDF tải về: ID-a001_202611_支払明細書.pdf (đúng quy tắc Spec ID-{agencyID}_{YYYYMM}_支払明細書.pdf).
    + Header API Content-Disposition: attachment; filename*=UTF-8''ID-a001_202611_%E6%94%AF%E6%89%95%E6%98%8E%E7%B4%B0%E6%9B%B8.pdf (HTTP 200).
    + Nội dung file PDF & Modal AD3033 đều hiển thị đúng 事務所ID = a001 (không còn hiển thị 224).
• Bằng chứng xác thực: Đã chụp ảnh live có viền highlight xanh đối soát.
```

> ⚠️ **LƯU Ý BẢO MẬT:** Agent TUYỆT ĐỐI không tự ý đổi trạng thái trên Backlog. Người dùng vui lòng copy mẫu comment trên và cập nhật trạng thái thủ công trên Backlog.
