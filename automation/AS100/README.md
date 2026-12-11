# AS100 — Sales Analysis Dashboard & Modal AS101 (Automation Suite)

## 1. Cấu trúc thư mục
```text
automation/AS100/
├── data/
│   └── as100Data.js          # Selectors tĩnh, Dynamic JST Date Helpers, DDT Matrices
├── pages/
│   ├── AS100Page.js          # Page Object Model (AS100 + Modal AS101)
│   └── AS100API.js           # API Object Model (6 endpoints Sales Dashboard)
├── tests/
│   ├── as100.ui.spec.js      # UI & Data-Driven Tests (Auto-UI + Auto-Data)
│   ├── as100.api.spec.js     # Backend API Tests (6 APIs, Auth/RBAC, KPI Formula, CSV)
│   └── as100.e2e.spec.js     # E2E Integration (Deep-link AE200, CSV Download, Modal AS101)
└── README.md
```

## 2. Đối soát Độ phủ Automation (Guardrail #7)
- **Nguồn UI (`testcase_ui/AS100_testcase.md`)**: 205 TC (`164 Auto` / `41 Manual-Only`).
- **Nguồn API (`testcase_api/AS100_api.md`)**: 59 TC (`59 Auto-API`).
- **Chiến lược phủ**: Ứng dụng **Data-Driven Testing (DDT)** qua `serviceTypeMatrix` (19 loại), `searchInputMatrix` (6 loại), `storeFeeValidationMatrix` (8 biên), `urlTamperingMatrix` (4 biên), `presets` (5 nút), và kiểm thử toàn bộ 6 API endpoint + E2E.

## 3. Lưu ý trước khi chạy
- Cần thiết lập `UI_BASE_URL`, `API_BASE_URL` và phiên đăng nhập Master Admin (`storageState` / `Authorization: Bearer <token>`).
- `as100.api.spec.js` đã tích hợp `beforeAll` / `afterAll` tự động lưu và khôi phục cấu hình `%` phí Store (`APPLE`, `GOOGLE`, `GMO`) để đảm bảo an toàn môi trường Dev/STG.
