# BÁO CÁO XÁC MINH LỖI TICKET SURREALDOLLS-15537
## [APP][WEB] - Gacha 提供割合: hiển thị theo offering_rates từ API /gacha/detail/ - sửa bên webview
### Áp dụng: Master Agent Policy (`GEMINI.md`) & Trụ cột 6 (`Universal_Rules/06_bug_reporting_rule.md`)

---

## 1. THÔNG TIN TỔNG QUAN

- **Ticket ID:** [SURREALDOLLS-15537](https://issoh.backlog.com/view/SURREALDOLLS-15537)
- **Màn hình / Phân hệ:** WebView FE `/{locale}/limited-time-avatar-gacha-rate` (`ja` & `en`)
- **Môi trường định tuyến:** **DEV** (`https://dev.surrealdolls.com/ja/limited-time-avatar-gacha-rate` & `/en/...`)
- **Trạng thái Backlog tiếp nhận:** `Need Verify (Dev)` *(TUYỆT ĐỐI KHÔNG TỰ ĐỔI STATUS TRÊN BACKLOG)*
- **Bản sửa FE tham chiếu:** PR #615 (`115931c` merged `develop`) — Dynamic SSR gọi `GET /gacha/offering-rates/` theo `offering_rates_webview_url` (BE PR #6890), hỗ trợ đầy đủ 5 trạng thái (`static`, `rates`, `empty`, `invalid`, `error`) và 2 ngôn ngữ (`ja`, `en`)
- **Thời lượng ước tính (Est):** `0.28h` (17 phút — Logic 15p + Update báo cáo 2p)
- **Thời lượng thực tế (Actual):** `0.20h` (12 phút — kiểm tra toàn bộ 14 case trên 5 trạng thái × 2 ngôn ngữ `ja`/`en` + E2E iOS & Android DEV)
- **Tester:** `NgaDTP` / `Antigravity QA`
- **Ngày kiểm tra:** `03/12/2026`
- **Kết luận:** **VERIFIED PASS 100% (14/14 CASE PASS TRÊN DEV — ĐỀ XUẤT RESOLVED / CHUYỂN STG)**

---

## 2. KẾT QUẢ ĐỐI SOÁT TOÀN BỘ 5 TRẠNG THÁI (JA & EN) TRÊN DEV

| # | Trạng thái (State) | URL kiểm tra trên DEV | Kỳ vọng (AC PR #615) | Kết quả thực tế trên DEV | Fallback tĩnh? | Đánh giá |
| :-: | :--- | :--- | :--- | :--- | :-: | :-: |
| 1 | **Static (`ja`)** | `/ja/limited-time-avatar-gacha-rate` | Hiển thị bảng tĩnh (chỉ khi không có param) | Hiển thị bảng tĩnh `期間限定アバターガチャ` | Có (đúng AC) | **PASS** |
| 2 | **Static (`en`)** | `/en/limited-time-avatar-gacha-rate` | Hiển thị bảng tĩnh tiếng Anh | Hiển thị bảng tĩnh `Limited-time Avatar Gacha` (`Secret 0.1%`...) | Có (đúng AC) | **PASS** |
| 3 | **Rates (`ja`)** | `?model_id=36&packaged_id=37` | Render động theo BE API, tên item thật, tổng 100% | Hiển thị đủ 9 tên item thật khớp Master Admin (`accessory-bow1`, `devil-hornB`, `leg 6`, `satchel`...), tổng 100% | Không | **PASS** |
| 4 | **Rates (`en`)** | `/en/...?model_id=36&packaged_id=37` | Render động tiếng Anh (`Secret`, `Rare`, `Common`...) | Hiển thị đúng header `Limited-time Avatar Gacha` / `Secret` + tên item thật | Không | **PASS** |
| 5 | **Rates ẩn rarity rỗng (`ja`)** | `?model_id=35&packaged_id=31` | Ẩn hoàn toàn rarity không có item (`限定レア`/`限定コモン`) | Chỉ hiển thị `シークレット 0.1%`, `レア 1%`, `コモン 98.9%` (= 100%) | Không | **PASS** |
| 6 | **Empty (`ja`)** | `?model_id=51&packaged_id=59` (`200 []`) | Hiển thị `CMMSG56`, không fallback bảng tĩnh | `該当するデータが見つかりませんでした。` | Không | **PASS** |
| 7 | **Empty (`en`)** | `/en/...?model_id=51&packaged_id=59` | Hiển thị `CMMSG56` tiếng Anh | `No matching data found.` | Không | **PASS** |
| 8 | **Invalid — thiếu param (`ja`)** | `?model_id=36` | Hiển thị `CMMSG30`, cấm fallback tĩnh | `URLの入力形式が正しくありません。` | Không | **PASS** |
| 9 | **Invalid — không phải số (`ja`)** | `?model_id=abc&packaged_id=37` | Hiển thị `CMMSG30`, cấm fallback tĩnh | `URLの入力形式が正しくありません。` | Không | **PASS** |
| 10 | **Invalid — giá trị `0` (`ja`)** | `?model_id=0&packaged_id=37` | Hiển thị `CMMSG30`, cấm fallback tĩnh | `URLの入力形式が正しくありません。` | Không | **PASS** |
| 11 | **Invalid — chuỗi rỗng (`ja`)** | `?model_id=&packaged_id=37` | Hiển thị `CMMSG30`, cấm fallback tĩnh | `URLの入力形式が正しくありません。` | Không | **PASS** |
| 12 | **Invalid — trùng param (`ja`)** | `?model_id=36&model_id=35&packaged_id=37` | Hiển thị `CMMSG30`, cấm fallback tĩnh | `URLの入力形式が正しくありません。` | Không | **PASS** |
| 13 | **Invalid (`en`)** | `/en/...?model_id=abc&packaged_id=37` | Hiển thị `CMMSG30` tiếng Anh | `The input format for URL is invalid.` | Không | **PASS** |
| 14 | **Error 404 (`ja` & `en`)** | `?model_id=999999&packaged_id=999999` | Hiển thị `CMMSG9` + nút `再試行する` / `Retry` | `ja`: `エラーが発生しました。もう一度お試しください。` + `再試行する`<br>`en`: `An error occurred. Please try again.` + `Retry` | Không | **PASS** |

---

## 3. BẰNG CHỨNG XÁC THỰC (ATOMIC EVIDENCE)

- **Rates (Model 35 — ẩn rarity rỗng):** `evidence/SURREALDOLLS-15148/evidence_SURREALDOLLS-15148_model35_omitted_empty_rarities_DEV_PASS_20261203.png`
- **Rates (Model 36 — 9 item thật khớp Master):** `evidence/SURREALDOLLS-15148/evidence_SURREALDOLLS-15148_model36_real_master_names_DEV_PASS_20261203.png`
- **Empty State (`CMMSG56`):** `evidence/SURREALDOLLS-15537/evidence_SURREALDOLLS-15537_empty_CMMSG56_DEV_PASS_20261203.png`
- **Invalid URL (`CMMSG30`):** `evidence/SURREALDOLLS-15537/evidence_SURREALDOLLS-15537_invalid_CMMSG30_DEV_PASS_20261203.png`
- **Error State (`CMMSG9` + Retry):** `evidence/SURREALDOLLS-15537/evidence_SURREALDOLLS-15537_error_CMMSG9_DEV_PASS_20261203.png`

---

## 4. LƯU Ý RELEASE (TỪ PR REVIEW) & MẪU COMMENT BACKLOG

> ⚠️ **Lưu ý merge release từ Leader FE:** Khi chốt lên nhánh release (`release/20261209`), dev cần `git cherry-pick 115931c` từ nhánh `fix/0912/15537` (không merge trực tiếp từ `develop`).

```text
[QA Verify - DEV] PASS 100% (14/14 cases + E2E iOS & Android DEV)

- Môi trường: DEV (https://dev.surrealdolls.com/{ja|en}/limited-time-avatar-gacha-rate)
- Kết quả xác thực đầy đủ 5 trạng thái × 2 ngôn ngữ (ja / en):
  1. Static (no params): hiển thị bảng tĩnh đúng AC cho cả ja & en.
  2. Rates (model_id=36&packaged_id=37, model_id=35&packaged_id=31): hiển thị đúng tên item thật từ Master Admin, ẩn rarity rỗng, tổng = 100% (cả ja & en).
  3. Empty (model_id=51&packaged_id=59, 200 []): hiển thị đúng CMMSG56 (「該当するデータが見つかりませんでした。」 / "No matching data found."), không fallback tĩnh.
  4. Invalid URL (thiếu param, abc, 0, rỗng, trùng param — ja & en): hiển thị đúng CMMSG30 (「URLの入力形式が正しくありません。」 / "The input format for URL is invalid."), không fallback tĩnh.
  5. Error 404 (model_id=999999&packaged_id=999999 — ja & en): hiển thị đúng CMMSG9 + nút 再試行する / Retry, không fallback tĩnh.
  6. E2E App iOS DEV & Android DEV (SURREALDOLLS-15315): hiển thị khớp 100%.
- Actual: 0.20h
```
