# Automation Test Suite — AF400: Gift Category (ギフトカテゴリ管理)

- **Repo Automation:** `live2d`
- **Page Object:** `src/pages/AF400Page.js`
- **API Client:** `src/api/AF400API.js`
- **Test Data:** `src/test-data/af400Data.js`, `src/test-data/apiAf400Data.js`
- **Specs:**
  - `tests/ui/af400.ui.spec.js`
  - `tests/api/af400.api.spec.js`
  - `tests/e2e/af400.e2e.spec.js`

---

## 1. Bảng Đối Soát Độ Phủ Định Lượng (Quantitative Coverage Audit — Rule 05 Phase 7)

| Tiêu chí | Số lượng | Tỷ lệ chuyển đổi |
| :--- | :---: | :---: |
| **Tổng số ca kiểm thử UI nguồn** (`testcase_ui/AF400_testcase.md`) | 35 | - |
| **Tổng số ca kiểm thử Backend API nguồn** (`testcase_api/AF400_api.md`) | 28 | - |
| **Số ca phân loại Manual-Only** (Visual / Complex DB / UX) | 5 | 14.3% UI |
| **Tổng số ca Auto-eligible** ($N_{\text{UI}} + N_{\text{API}} - N_{\text{Manual}}$) | 58 | - |
| **Tổng số ca Playwright Auto thực tế sinh ra** (UI: 22, API: 27, E2E: 1) | **50** | **86.2%** ($\ge 80\%$ ✅) |

---

## 2. Danh Mục Automated

- **UI (`tests/ui/af400.ui.spec.js` — 22 ca):** Navigation/Reload/List/Scroll/Gift Count (`[AF400-1]`–`[AF400-3]`, `5`–`6`, `12`), Create Modal & Validations với Auto-Cleanup (`9`, `19`–`25`, `27`–`28`), Edit & Delete Modals (`10`–`11`, `14`, `30`–`32`).
- **API (`tests/api/af400.api.spec.js` — 27 ca):** GET Auth/List (`01`–`02`, `04`), POST Create/Boundary/Duplicate/CT/XSS/JSON với Auto-Cleanup (`05`–`13`), PATCH Update & Invalid (`14`–`18`), PUT Sort Order & Auth/Invalid (`19`–`23`), DELETE Lifecycle/Idempotency/Invalid/Guard (`24`–`28`), DB Sync (`TC_DB01`).
- **E2E (`tests/e2e/af400.e2e.spec.js` — 1 ca):** `[AF400-E2E-01]` (Category CRUD Sync UI $\leftrightarrow$ API $\leftrightarrow$ Cleanup).

## 3. Danh Mục Manual-Only (5 ca)

- **UX (1 ca):** `[AF400-8]` (Kéo thả Drag & Drop 6 dots đồng bộ App `I600`).
- **Complex DB / Cross-App (1 ca):** `[AF400-15]` (Xóa category đang có gift -> chuyển về `未設定` trên App `I600`).
- **Visual (3 ca):** `[AF400-33]` (Text overflow 20 ký tự), `[AF400-34]` (Responsive 1024px), `[AF400-35]` (Read-only role visual).

## 4. Lệnh Chạy Nhanh (Quick Run Commands)

```bash
ENV=dev npx playwright test tests/ui/af400.ui.spec.js
ENV=dev npx playwright test tests/api/af400.api.spec.js
ENV=dev npx playwright test tests/e2e/af400.e2e.spec.js
```
