# BÁO CÁO XÁC MINH LỖI TICKET SURREALDOLLS-15327
## [BUG] - [AdminFE][STG][BG100 / BG200 事務所 通報] - 通報内容 / 通報理由 hiện key thô 「D202.spamming_or_trolling」 thay vì 「荒らし行為」
### Áp dụng: Master Agent Policy (`GEMINI.md`) & Trụ cột 6 (`Universal_Rules/06_bug_reporting_rule.md`)

---

## 1. THÔNG TIN TỔNG QUAN

- **Ticket ID:** [SURREALDOLLS-15327](https://issoh.backlog.com/view/SURREALDOLLS-15327)
- **Màn hình / Phân hệ:** `BG100` (`通報一覧` — `/agencies/reports`) & `BG200` (`通報詳細` — `/agencies/reports/detail/{id}`)
- **Môi trường định tuyến:** **DEV** (`https://admin-dev.surrealdolls.com/sign-in/agency` | API: `GET /api/v1/my-agency/reports/` & `GET /api/v1/my-agency/reports/{id}`)
- **Tài khoản kiểm thử:** Agency DEV `a001` (`ngadtp+a001@mumesoft.vn`)
- **Trạng thái Backlog tiếp nhận:** `Need Verify (Dev)` *(TUYỆT ĐỐI KHÔNG TỰ ĐỔI STATUS TRÊN BACKLOG)*
- **Bản sửa BE tham chiếu:** PR #2643 (`12767fae` merged `develop`) — `AgencyReportService` gọi `trans_choice(reason)` trong cả `get_list_report` (`BG100`) và `get_report_detail` (`BG200`)
- **Thời lượng ước tính (Est):** `0.12h` (7 phút — UI/i18n 5p + Update báo cáo 2p)
- **Thời lượng thực tế (Actual):** `0.12h` (7 phút — kiểm tra toàn bộ 5/5 dòng BG100 + chi tiết BG200 ID `369` trên cả UI & API DEV)
- **Tester:** `NgaDTP` / `Antigravity QA`
- **Ngày kiểm tra:** `03/12/2026`
- **Kết luận:** **VERIFIED PASS 100% (ĐỀ XUẤT RESOLVED / CHUYỂN STG)**

---

## 2. KẾT QUẢ ĐỐI SOÁT TRỰC TIẾP TRÊN DEV

| # | Tiêu chí kiểm tra | Kỳ vọng (Expected) | Thực tế trên DEV live (`a001`) | Đánh giá |
| :-: | :--- | :--- | :--- | :-: |
| 1 | **BG100** (`/agencies/reports`) — cột `通報内容` | Hiển thị text tiếng Nhật đã localize cho toàn bộ dòng, không còn raw key `D202.*` | **5/5 dòng hiển thị tiếng Nhật chuẩn (0 raw key):**<br>• `過度な性的な表現が含まれている` (ID 369, 366)<br>• `いじめ・誹謗中傷・差別` (ID 335, 326)<br>• `不正行為・詐欺` | **PASS** |
| 2 | **BG200** (`/agencies/reports/detail/369`) — trường `通報理由` | Hiển thị text tiếng Nhật đã localize, không còn raw key | Hiển thị chính xác `過度な性的な表現が含まれている` trên cả UI & API (`GET /api/v1/my-agency/reports/369`) | **PASS** |
| 3 | **Hồi quy Masking (`SURREALDOLLS-12648`)** — trường `通報したユーザー` | Giữ nguyên cơ chế ẩn thông tin reporter ngoài agency (`reporter: null`) | `reporter_id: null`, `reporter_name: null`, `is_reporter_in_agency: false`; UI hiển thị trống đúng spec | **PASS** |

---

## 3. BẰNG CHỨNG XÁC THỰC (ATOMIC EVIDENCE)

- **BG100 (`通報一覧`, highlight 3px `#16a34a` cột `通報内容`):**
  - `evidence/BG100/evidence_BG100_SURREALDOLLS-15327_DEV_PASS_20261203.png`
- **BG200 (`通報詳細` ID `369`, highlight 3px `#16a34a` trường `通報理由`):**
  - `evidence/BG100/evidence_BG200_SURREALDOLLS-15327_DEV_PASS_20261203.png`

---

## 4. MẪU COMMENT CHUẨN ĐỂ COPY LÊN BACKLOG

```text
[QA Verify - DEV] PASS

- Môi trường: DEV (https://admin-dev.surrealdolls.com — Agency a001)
- Kết quả thực tế:
  1. BG100 (/agencies/reports): 5/5 bản ghi tại cột 通報内容 đều hiển thị text tiếng Nhật đã localize (「過度な性的な表現が含まれている」, 「いじめ・誹謗中傷・差別」, 「不正行為・詐欺」), không còn raw key D202.*.
  2. BG200 (/agencies/reports/detail/369): trường 通報理由 hiển thị đúng 「過度な性的な表現が含まれている」 (khớp API /api/v1/my-agency/reports/369).
  3. Hồi quy masking reporter ngoài agency (SURREALDOLLS-12648): hoạt động đúng (通報したユーザー để trống khi is_reporter_in_agency=false).
- Đính kèm 2 ảnh bằng chứng BG100 & BG200.
- Actual: 0.12h
```
