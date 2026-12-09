# Automation Test Suite — AF300: Gift Update / Delete (ギフト更新・削除)

- **Repo Automation:** `live2d`
- **Page Object:** `src/pages/AF300Page.js`
- **API Client:** `src/api/AF300API.js`
- **Test Data:** `src/test-data/af300Data.js`, `src/test-data/apiAf300Data.js`
- **Specs:**
  - `tests/ui/af300.ui.spec.js`
  - `tests/api/af300.api.spec.js`
  - `tests/e2e/af300.e2e.spec.js`

---

## 1. Bảng Đối Soát Độ Phủ Định Lượng (Quantitative Coverage Audit — Rule 05 Phase 7)

| Tiêu chí | Số lượng | Tỷ lệ chuyển đổi |
| :--- | :---: | :---: |
| **Tổng số ca kiểm thử UI nguồn** (`testcase_ui/AF300_testcase.md`) | 68 | - |
| **Tổng số ca kiểm thử Backend API nguồn** (`testcase_api/AF300_api.md`) | 48 | - |
| **Số ca phân loại Manual-Only** (Visual / Complex DB / UX) | 10 | 14.7% UI |
| **Tổng số ca Auto-eligible** ($N_{\text{UI}} + N_{\text{API}} - N_{\text{Manual}}$) | 106 | - |
| **Tổng số ca Playwright Auto thực tế sinh ra** (UI: 50, API: 39, E2E: 1) | **90** | **84.9%** ($\ge 80\%$ ✅) |

---

## 2. Danh Mục Automated

- **UI (`tests/ui/af300.ui.spec.js` — 50 ca):** Dynamic Ephemeral Gift Setup/Teardown, Invalid Routes & Pre-fill (`[AF300-1]`–`[AF300-3]`, `5`–`7`), AF500 Radios & Field Validations (`8`–`9`, `11`–`17`, `35`–`42`, `44`–`47`), CMR50 Uploads (`18`–`22`, `24`–`25`, `27`–`31`, `33`), Category/Save/Delete/Cancel Modals (`48`–`50`, `52`–`54`, `57`, `61`, `66`–`67`).
- **API (`tests/api/af300.api.spec.js` — 39 ca):** GET Detail Auth/Path/Method (`01`–`02`, `04`–`08`, `10`), PATCH Auth/Content-Type/Happy Path/AF500/Validation/Security (`11`, `13`–`32`, `38`–`40`), DELETE Auth/Invalid/Collection Guard/Soft-Delete Lifecycle (`09`, `41`, `43`, `45`–`48`), DB Sync (`TC_DB01`).
- **E2E (`tests/e2e/af300.e2e.spec.js` — 1 ca):** `[AF300-E2E-01]` (Update/Delete Lifecycle UI $\leftrightarrow$ API $\leftrightarrow$ Cleanup).

## 3. Danh Mục Manual-Only (10 ca)

- **Visual (3 ca):** `[AF300-10]` (Label/Placeholder), `[AF300-56]` (Read-only RBAC visual), `[AF300-68]` (Preview modal & Responsive 1024px).
- **UX (2 ca):** `[AF300-32]` (OS File Dialog Cancel), `[AF300-58]` (Offline `CMMSG8`).
- **Complex DB / Cross-App (5 ca):** `[AF300-34]` (Ẩn trên `I600`), `[AF300-43]` (Q&A price=0), `[AF300-62]` (Xóa ẩn trên `I600`), `[AF300-63]` (Giữ lịch sử mua `AE400`), `[AF300-64]` (Wishlist `M1011`).

## 4. Lệnh Chạy Nhanh (Quick Run Commands)

```bash
ENV=dev npx playwright test tests/ui/af300.ui.spec.js
ENV=dev npx playwright test tests/api/af300.api.spec.js
ENV=dev npx playwright test tests/e2e/af300.e2e.spec.js
```
