# BÁO CÁO XÁC MINH LỖI TICKET SURREALDOLLS-15148
## [BUG] - [APP][PROD] - Gacha 提供割合 hiển thị tỉ lệ rarity không có item (シークレット/限定コモン) và tên item placeholder, không khớp master admin
### Áp dụng: Master Agent Policy (`GEMINI.md`) & Trụ cột 6 (`Universal_Rules/06_bug_reporting_rule.md`)

---

## 1. THÔNG TIN TỔNG QUAN

- **Ticket ID:** [SURREALDOLLS-15148](https://issoh.backlog.com/view/SURREALDOLLS-15148)
- **Màn hình / Phân hệ:** Backend API `GET /api/v1/gacha/offering-rates/` & WebView FE `limited-time-avatar-gacha-rate`
- **Môi trường định tuyến:** **DEV**
  - BE API DEV: `https://api-dev.surrealdolls.com/api/v1/gacha/offering-rates/`
  - WebView FE DEV: `https://dev.surrealdolls.com/ja/limited-time-avatar-gacha-rate`
  - Admin Master DEV: `https://api-admin-dev.surrealdolls.com/api/v1/model-gacha/`
- **Trạng thái Backlog tiếp nhận:** `Need Verify (Dev)` *(TUYỆT ĐỐI KHÔNG TỰ ĐỔI STATUS TRÊN BACKLOG)*
- **Bản sửa BE tham chiếu:** PR #6865 + PR #6890 (merged `main`)
- **Thời lượng ước tính (Est):** `0.37h` (22 phút — Logic 20p + Update báo cáo 2p)
- **Thời lượng thực tế (Actual):** `0.25h` (15 phút — đối soát 4 model Master Admin vs BE DEV API + test 3 case biên 404/422 + kiểm tra trực tiếp 2 model trên WebView FE DEV)
- **Tester:** `NgaDTP` / `Antigravity QA`
- **Ngày kiểm tra:** `03/12/2026`
- **Kết luận:** **VERIFIED PASS (BE API + WEBVIEW FE DEV)** *(Lưu ý: nút mở WebView trong Native App iOS/Android được tách riêng tại ticket `SURREALDOLLS-15315`)*

---

## 2. KẾT QUẢ ĐỐI SOÁT TRỰC TIẾP TRÊN DEV

### 2.1. Đối soát BE API `GET /api/v1/gacha/offering-rates/` vs Master Admin DEV

| # | Model / Package DEV | Dữ liệu Master Admin | Kết quả BE API DEV (`200 OK`) | Tổng tỉ lệ | Đánh giá |
| :-: | :--- | :--- | :--- | :-: | :-: |
| 1 | Model `51` (`LESCA02`) / Pkg `59` (`LIMITED`) | 0 items | `[]` (mảng rỗng đúng contract) | — | **PASS** |
| 2 | Model `38` (`model test 123`) / Pkg `43` (`LIMITED`) | 1 item (`146` — `新規カスタマイズ`, Secret `item_type=5`) | Chỉ trả về `item_type=5` (`rate: 1.0`, `新規カスタマイズ: 1.0`), ẩn toàn bộ rarity rỗng | `1.0` (100%) | **PASS** |
| 3 | Model `35` (`model manh`) / Pkg `31` (`LIMITED`) | 3 items (`item_type` 5, 2, 1 — **không có** `限定レア` & `限定コモン`) | Chỉ trả về `item_type` 5 (`0.001`), 2 (`0.01`), 1 (`0.989`). **Đã ẩn hoàn toàn** `限定レア` & `限定コモン` | `1.0` (100%) | **PASS** |
| 4 | Model `36` (`girl_1024`) / Pkg `37` (`LIMITED`) | 9 items đủ 5 rarity (`accessory-bow1`, `devil-hornB`, `arm`, `leg 6`, `leg 8 wounded`, `accessory-hairpinA`, `leg 5`, `satchel`, `新規カスタマイズ`) | Trả đúng 9 tên item thật theo master admin, không còn tên placeholder (`コモン1`, `レア1`...) | `1.0` (100%) | **PASS** |
| 5 | Negative: Normal Gacha `type=1` (`model_id=51&packaged_id=60`) | Gacha thường (không phải Limited) | HTTP `404` `{"detail":"リクエストされたリソースが見つかりません。"}` | — | **PASS** |
| 6 | Negative: Non-existent (`model_id=999999&packaged_id=999999`) | Không tồn tại | HTTP `404` `{"detail":"リクエストされたリソースが見つかりません。"}` | — | **PASS** |
| 7 | Negative: Invalid param (`model_id=abc&packaged_id=37`) | Tham số sai kiểu | HTTP `422` `{"detail":[{"loc":["query","model_id"],"msg":"半角数字のみ入力してください。","type":"int_parsing"}]}` | — | **PASS** |

### 2.2. Đối soát trực tiếp trên WebView FE DEV (`https://dev.surrealdolls.com/ja/limited-time-avatar-gacha-rate`)

| # | URL kiểm tra | Kết quả thực tế trên trình duyệt | Đánh giá |
| :-: | :--- | :--- | :-: |
| 1 | `?model_id=35&packaged_id=31` | Chỉ hiển thị 3 rarity có item (`シークレット 0.1%`, `レア 1%`, `コモン 98.9%` = **100%**). Không còn hiển thị rarity rỗng (`限定レア` / `限定コモン`) hay tên placeholder. | **PASS** |
| 2 | `?model_id=36&packaged_id=37` | Hiển thị đủ 5 rarity và đúng 9 tên item thật khớp 100% Master Admin (`accessory-bow1`, `devil-hornB`, `arm`, `leg 8 wounded`, `leg 6`, `satchel`, `新規カスタマイズ`, `accessory-hairpinA`, `leg 5`), tổng tỉ lệ = **100.00%**. | **PASS** |

---

## 3. BẰNG CHỨNG XÁC THỰC (ATOMIC EVIDENCE)

- **Ảnh 1 (Model 35 / Pkg 31 — ẩn rarity rỗng, tổng 100%):**
  - `evidence/SURREALDOLLS-15148/evidence_SURREALDOLLS-15148_model35_omitted_empty_rarities_DEV_PASS_20261203.png`
- **Ảnh 2 (Model 36 / Pkg 37 — 9 tên item thật khớp Master Admin, tổng 100%):**
  - `evidence/SURREALDOLLS-15148/evidence_SURREALDOLLS-15148_model36_real_master_names_DEV_PASS_20261203.png`

---

## 4. MẪU COMMENT CHUẨN ĐỂ COPY LÊN BACKLOG

```text
[QA Verify - DEV] PASS (BE API + WebView FE)

- Môi trường: DEV
  - BE API: https://api-dev.surrealdolls.com/api/v1/gacha/offering-rates/
  - WebView FE: https://dev.surrealdolls.com/ja/limited-time-avatar-gacha-rate
- Kết quả đối soát với Admin Master DEV:
  1. Model 51 / Pkg 59 (0 items): API trả 200 [].
  2. Model 38 / Pkg 43 (1 item Secret): API chỉ trả item_type=5 (rate 1.0 = 100%), ẩn toàn bộ rarity rỗng.
  3. Model 35 / Pkg 31 (thiếu 限定レア & 限定コモン): API & WebView chỉ hiển thị シークレット 0.1% / レア 1% / コモン 98.9% (tổng 100%), không hiển thị rarity rỗng.
  4. Model 36 / Pkg 37 (9 items đủ 5 rarity): API & WebView hiển thị đúng 9 tên item thật khớp 100% Master Admin (accessory-bow1, devil-hornB, arm, leg 8 wounded, leg 6, satchel, 新規カスタマイズ, accessory-hairpinA, leg 5), không còn placeholder, tổng tỉ lệ = 100%.
  5. Edge cases: Normal gacha (type=1) -> 404, ID không tồn tại -> 404, param không hợp lệ -> 422 (message tiếng Nhật).
- Lưu ý: Phần luồng mở WebView từ Native App iOS/Android sẽ được xác nhận cùng ticket SURREALDOLLS-15315.
- Actual: 0.25h
```
