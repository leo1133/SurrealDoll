# Automation Test Suite — AF100: Gift List (ギフト一覧)

- **Repo Automation:** `live2d`
- **Page Object:** `src/pages/AF100Page.js`
- **API Client:** `src/api/AF100API.js`
- **Test Data:** `src/test-data/af100Data.js`, `src/test-data/apiAf100Data.js`
- **Specs:**
  - `tests/ui/af100.ui.spec.js`
  - `tests/api/af100.api.spec.js`
  - `tests/e2e/af100.e2e.spec.js`

---

## 1. Bảng Đối Soát Độ Phủ Định Lượng (Quantitative Coverage Audit — Rule 05 Phase 7)

| Tiêu chí | Số lượng | Tỷ lệ chuyển đổi |
| :--- | :---: | :---: |
| **Tổng số ca kiểm thử UI nguồn** (`testcase_ui/AF100_testcase.md`) | 88 | - |
| **Tổng số ca kiểm thử Backend API nguồn** (`testcase_api/AF100_api.md`) | 65 | - |
| **Số ca phân loại Manual-Only** (Visual / Complex DB / UX) | 11 | 12.5% UI |
| **Tổng số ca Auto-eligible** ($N_{\text{UI}} + N_{\text{API}} - N_{\text{Manual}}$) | 142 | - |
| **Tổng số ca Playwright Auto thực tế sinh ra** (UI: 70, API: 63, E2E: 2) | **135** | **95.1%** ($\ge 80\%$ ✅) |

---

## 2. Danh Mục Automated

- **UI (`tests/ui/af100.ui.spec.js` — 70 ca):** `[AF100-1]`–`[AF100-7]`, `[AF100-10]`–`[AF100-11]`, `[AF100-13]`–`[AF100-38]`, `[AF100-40]`–`[AF100-55]`, `[AF100-57]`–`[AF100-69]`, `[AF100-71]`, `[AF100-74]`, `[AF100-76]`–`[AF100-78]`, `[AF100-82]`.
- **API (`tests/api/af100.api.spec.js` — 63 ca):** Auth/Accept Matrix (`[AF100-API-01]`–`[AF100-API-08]`), Invalid Methods (`09`–`11`), Query Keys & Search (`12`–`21`, `49`–`50`), Category/Status/Animation Filters (`22`–`34`), Pagination/Sort/SLA (`35`–`48`, `52`), Delete Auth/Invalid/Lifecycle (`53`–`54`, `56`, `58`–`61`), Category List (`62`, `64`), DB Sync (`TC_DB01`, `TC_DB02`).
- **E2E (`tests/e2e/af100.e2e.spec.js` — 2 ca):** `[AF100-E2E-01]` (UI $\leftrightarrow$ API $\leftrightarrow$ DB), `[AF100-E2E-02]` (UI Search $\leftrightarrow$ API Request).

## 3. Danh Mục Manual-Only (11 ca)

- **Visual (7 ca):** `[AF100-9]` (Breadcrumb visual), `[AF100-12]` (Placeholder visual), `[AF100-39]` (Loading spinner visual), `[AF100-56]` (Thumbnail aspect ratio), `[AF100-85]` (Text overflow ellipsis tooltip), `[AF100-86]` (Hover row highlight), `[AF100-87]` (Responsive 1024px), `[AF100-88]` (Read-only role visual).
- **UX / Network (1 ca):** `[AF100-79]` (Offline network error `CMMSG8`).
- **Complex DB / Cross-App (2 ca):** `[AF100-83]` (Ẩn gift trên App Livestream `I600`), `[AF100-84]` (Giữ lịch sử mua trên `AE400`/`K9091A`).

## 4. Lệnh Chạy Nhanh (Quick Run Commands)

```bash
ENV=dev npx playwright test tests/ui/af100.ui.spec.js
ENV=dev npx playwright test tests/api/af100.api.spec.js
ENV=dev npx playwright test tests/e2e/af100.e2e.spec.js
```
