# Automation Test Suite — AF500: GIFT Animation Type (演出種類)

- **Repo Automation:** `live2d`
- **Page Object:** `src/pages/AF500Page.js`
- **API Client:** `src/api/AF500API.js`
- **Test Data:** `src/test-data/af500Data.js`, `src/test-data/apiAf500Data.js`
- **Specs:**
  - `tests/ui/af500.ui.spec.js`
  - `tests/api/af500.api.spec.js`
  - `tests/e2e/af500.e2e.spec.js`

---

## 1. Bảng Đối Soát Độ Phủ Định Lượng (Quantitative Coverage Audit — Rule 05 Phase 7)

| Tiêu chí | Số lượng | Tỷ lệ chuyển đổi |
| :--- | :---: | :---: |
| **Tổng số ca kiểm thử UI nguồn** (`testcase_ui/AF500_testcase.md`) | 28 | - |
| **Tổng số ca kiểm thử Backend API nguồn** (`testcase_api/AF500_api.md`) | 26 | - |
| **Số ca phân loại Manual-Only** (Visual / UX — Mobile App `I600`/`I601`) | 5 | 17.9% UI |
| **Tổng số ca Auto-eligible** ($N_{\text{UI}} + N_{\text{API}} - N_{\text{Manual}}$) | 49 | - |
| **Tổng số ca Playwright Auto thực tế sinh ra** (UI: 18, API: 26, E2E: 1) | **45** | **91.8%** ($\ge 80\%$ ✅) |

---

## 2. Danh Mục Automated

- **UI (`tests/ui/af500.ui.spec.js` — 18 ca):** AF200 Radio & Disabled Rules (`[AF500-1]`–`[AF500-9]`), AF300 Ephemeral Shutter/Continuous Pre-fill (`[AF500-12]`–`[AF500-13]`), AF100 Filter & Reset (`[AF500-14]`–`[AF500-20]`).
- **API (`tests/api/af500.api.spec.js` — 26 ca):** Auth (`01`), Create Valid Normal/Shutter/Continuous với Auto-Cleanup (`03`–`05`, `09`–`12`), Boundary (`15`–`17`), Invalid Prices & Enums (`06`–`08`, `13`–`14`, `18`–`19`), GET Filter (`20`–`24`), PATCH Shutter Price Update (`25`–`26`), DB Sync (`TC_DB01`).
- **E2E (`tests/e2e/af500.e2e.spec.js` — 1 ca):** `[AF500-E2E-01]` (Animation Type Filter Sync UI $\leftrightarrow$ API).

## 3. Danh Mục Manual-Only (5 ca)

- **Mobile App Visual / UX (`I600`/`I601`):** `[AF500-21]` (Shutter trên App `I600`), `[AF500-22]` (Continuous trên App `I600`), `[AF500-23]` (Hiệu ứng Shutter trên `I601`), `[AF500-24]` (Hiệu ứng Continuous trên `I601`), `[AF500-25]` (Queue nhiều hiệu ứng liên tiếp trên `I601`).

## 4. Lệnh Chạy Nhanh (Quick Run Commands)

```bash
ENV=dev npx playwright test tests/ui/af500.ui.spec.js
ENV=dev npx playwright test tests/api/af500.api.spec.js
ENV=dev npx playwright test tests/e2e/af500.e2e.spec.js
```
