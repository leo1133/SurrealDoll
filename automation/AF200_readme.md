# Automation Test Suite — AF200: Gift Create (ギフト登録)

- **Repo Automation:** `live2d`
- **Page Object:** `src/pages/AF200Page.js`
- **API Client:** `src/api/AF200API.js`
- **Test Data:** `src/test-data/af200Data.js`, `src/test-data/apiAf200Data.js`
- **Specs:**
  - `tests/ui/af200.ui.spec.js`
  - `tests/api/af200.api.spec.js`
  - `tests/e2e/af200.e2e.spec.js`

---

## 1. Bảng Đối Soát Độ Phủ Định Lượng (Quantitative Coverage Audit — Rule 05 Phase 7)

| Tiêu chí | Số lượng | Tỷ lệ chuyển đổi |
| :--- | :---: | :---: |
| **Tổng số ca kiểm thử UI nguồn** (`testcase_ui/AF200_testcase.md`) | 76 | - |
| **Tổng số ca kiểm thử Backend API nguồn** (`testcase_api/AF200_api.md`) | 66 | - |
| **Số ca phân loại Manual-Only** (Visual / Complex DB / UX) | 9 | 11.8% UI |
| **Tổng số ca Auto-eligible** ($N_{\text{UI}} + N_{\text{API}} - N_{\text{Manual}}$) | 133 | - |
| **Tổng số ca Playwright Auto thực tế sinh ra** (UI: 60, API: 58, E2E: 1) | **119** | **89.5%** ($\ge 80\%$ ✅) |

---

## 2. Danh Mục Automated

- **UI (`tests/ui/af200.ui.spec.js` — 60 ca):** Navigation (`[AF200-1]`–`[AF200-3]`, `5`–`8`), AF500 Radios & Status (`9`–`12`, `43`–`44`), Name/Sort/Price Validations (`14`–`22`, `45`–`52`, `54`–`57`), CMR50 Icon & Content Uploads (`24`–`28`, `30`, `32`–`33`, `35`, `37`–`42`), Category & Popover (`58`–`63`), Submit & Cancel Modals (`65`–`67`, `74`–`75`).
- **API (`tests/api/af200.api.spec.js` — 58 ca):** Auth/Content-Type/Body (`01`–`12`), Happy Path Create & AF500 Animation Types với Auto-Cleanup (`13`–`24`, `32`, `34`–`35`, `44`, `47`), Required & Field Validation + Security (`25`–`31`, `33`, `36`–`43`, `45`–`46`, `48`–`49`, `61`), Inline Category Create với Auto-Cleanup (`62`–`66`), DB Sync (`TC_DB01`).
- **E2E (`tests/e2e/af200.e2e.spec.js` — 1 ca):** `[AF200-E2E-01]` (Tạo gift trên UI $\leftrightarrow$ Xác thực API/DB $\leftrightarrow$ Cleanup).

## 3. Danh Mục Manual-Only (9 ca)

- **Visual (3 ca):** `[AF200-13]` (Label/Placeholder), `[AF200-23]` (Upload button visual), `[AF200-36]` (Hint text visual), `[AF200-73]` (Lottie/GIF animation playback).
- **UX (3 ca):** `[AF200-29]` (OS File Dialog Cancel), `[AF200-70]` (Offline `CMMSG8`), `[AF200-76]` (Responsive 1024px & Tab order).
- **Complex DB / Cross-App (2 ca):** `[AF200-53]` (Q&A price=0 rule), `[AF200-69]` (Đồng bộ hiển thị trên App Livestream `I600`).

## 4. Lệnh Chạy Nhanh (Quick Run Commands)

```bash
ENV=dev npx playwright test tests/ui/af200.ui.spec.js
ENV=dev npx playwright test tests/api/af200.api.spec.js
ENV=dev npx playwright test tests/e2e/af200.e2e.spec.js
```
