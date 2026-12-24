# BÁO CÁO XÁC MINH LỖI TICKET SURREALDOLLS-15542
## [ClientFB][ADMIN][アバター管理 - モデル詳細 - 頭詳細] - Một số bộ phận thiếu mục 「調整」「色変更」「差分変更」; 「耳」 thiếu 「差分変更」 (bug) + KH hỏi thêm 「調整」 cho 「口」「鼻」「耳」 (バグチェック #42)
### Áp dụng: Master Agent Policy (`GEMINI.md`) & Trụ cột 6 (`Universal_Rules/06_bug_reporting_rule.md`)

---

## 1. THÔNG TIN TỔNG QUAN

- **Ticket ID:** [SURREALDOLLS-15542](https://issoh.backlog.com/view/SURREALDOLLS-15542)
- **Màn hình / Phân hệ:** `AP200` — アバター管理 - モデル詳細 - 頭詳細 (`Head detail`)
- **Môi trường định tuyến:** **DEV** (`https://admin-dev.surrealdolls.com/models/detail/25/60/head` — Model `LESCA01(không sửa)` ID `25`, Head ID `60`, thao tác hoàn toàn read-only; đã rà soát sơ bộ thêm `51/221/head`, `36/110/head`, `2/6/head`, `6/33/head`)
- **Tài khoản kiểm thử:** Admin `admin@admin.com` (Role: `マスター`, HTTP Basic Auth: `suriaru` / `suriaru`)
- **Trạng thái Backlog tiếp nhận:** `Need Verify (Dev)` *(TUYỆT ĐỐI KHÔNG TỰ Ý ĐỔI TRẠNG THÁI TRÊN BACKLOG)*
- **Bản sửa FE tham chiếu:** `surreal-app-frontend` PR #1917 (`develop`), Draft PR #1916 (`release/20261209`)
- **Thời lượng ước tính (Est):** `0.37h` (22 phút — Logic/Config 20p + Báo cáo & Evidence 2p theo Rule 08)
- **Thời lượng thực tế (Actual):** `0.25h` (15 phút — kiểm tra live 15 danh mục trên DEV, interactive tab switching, multi-select `顔オプション`, Console/Network & 8 ảnh highlight 3px)
- **Tester:** `NgaDTP` / `Antigravity QA`
- **Ngày kiểm tra:** `07/12/2026`
- **Kết luận:** **VERIFIED PASS TRÊN DEV (ĐỀ XUẤT CHUYỂN `Resolved`)**

---

## 2. STEPS TO REPRODUCE ĐÃ THỰC THI

| # | Hành động (Action) | Dữ liệu đầu vào (Input Data) | Trạng thái tiền điều kiện |
| :--- | :--- | :--- | :--- |
| 1 | Mở trình duyệt, truy cập URL Admin DEV | `https://admin-dev.surrealdolls.com/sign-in` (Basic Auth: `suriaru` / `suriaru`) | Môi trường DEV hoạt động |
| 2 | Đăng nhập tài khoản Admin | `admin@admin.com` / `!Ch4ng3Th1sP4ssW0rd!1` | Role `マスター` |
| 3 | Điều hướng tới `アバター管理` → Model `25` → Head `60` | `https://admin-dev.surrealdolls.com/models/detail/25/60/head` | Model có dữ liệu các bộ phận đầu (`目`, `目オプション`, `眉毛`, `鼻`, `口`, `耳`, `前髪`, `後ろ髪`, `横髪`, `あほ毛`, `髪オプション`, `輪郭`, `顔オプション`, `感情表現`) |
| 4 | Chọn bộ phận `耳` và kiểm tra 3 tab | Category: `耳` (Item: `Front-hair-A`) → click `差分変更`, `調整`, `色変更` | — |
| 5 | Chọn lần lượt `口` (Item: `Mouth-A`) và `鼻` (Item: `Nose-A`), kiểm tra 3 tab | Click `調整`, `色変更`, `差分変更` | — |
| 6 | Kiểm tra toàn bộ 9 bộ phận không loại trừ còn lại hiển thị trên UI | `目`, `目オプション` (`Eye-star2`), `眉毛`, `前髪`, `後ろ髪`, `横髪`, `あほ毛`, `髪オプション` (`front-hair-option6`), `顔オプション` (`Face-option-nevus2`) | — |
| 7 | Kiểm tra 3 bộ phận thuộc nhóm loại trừ | `輪郭` (`girl-face2`), `肌の色`, `感情表現` | — |
| 8 | Kiểm tra tương tác chuyển tab nhanh & multi-select/deselect `顔オプション` | Chọn cả `Face-option-nevus2` + `Face-option-nevus1`, bỏ chọn 1 item; chuyển nhanh `耳 → 輪郭 → 口 → 肌の色 → 鼻 → 感情表現 → 目` | Mở Console & Network DevTools |

---

## 3. KẾT QUẢ ĐỐI SOÁT CHI TIẾT TOÀN BỘ BỘ PHẬN ĐẦU (`AP200` - DEV)

### 3.1. Ma trận 15 danh mục hiển thị + `ベース髪` + kiểm tra tương tác

| STT | Bộ phận (Category) | Nhóm | Item mẫu kiểm tra trên `25/60/head` | Preview Tabs (Khối trái) | `3 詳細設定` Tabs (Khối phải) | Đánh giá |
| :-: | :--- | :---: | :--- | :--- | :--- | :---: |
| 1 | **`耳`** *(Bug gốc)* | Không loại trừ | `Front-hair-A` | `調整` / `色変更` / `差分変更` *(Variant1 hiển thị)* | `調整` / `色変更` / `差分変更` | **PASS** |
| 2 | **`口`** *(KH hỏi thêm)* | Không loại trừ | `Mouth-A` | `調整` / `色変更` / `差分変更` *(Adjustment1 slider hiển thị)* | `調整` / `色変更` / `差分変更` | **PASS** |
| 3 | **`鼻`** *(KH hỏi thêm)* | Không loại trừ | `Nose-A` | `調整` / `色変更` / `差分変更` *(Adjustment1 slider hiển thị)* | `調整` / `色変更` / `差分変更` | **PASS** |
| 4 | **`目`** | Không loại trừ | `eye-F` | `調整` / `色変更` / `差分変更` | `調整` / `色変更` / `差分変更` | **PASS** |
| 5 | **`目オプション`** | Không loại trừ | `Eye-star2` | `調整` / `色変更` / `差分変更` | `調整` / `色変更` / `差分変更` | **PASS** |
| 6 | **`眉毛`** | Không loại trừ | `Brow-A`..`Brow-F` | `調整` / `色変更` / `差分変更` | `調整` / `色変更` / `差分変更` | **PASS** |
| 7 | **`前髪`** | Không loại trừ | `hair B`, `hair-D` | `調整` / `色変更` / `差分変更` | `調整` / `色変更` / `差分変更` | **PASS** |
| 8 | **`後ろ髪`** | Không loại trừ | `back B`, `Back-hair-A` | `調整` / `色変更` / `差分変更` | `調整` / `色変更` / `差分変更` | **PASS** |
| 9 | **`横髪`** | Không loại trừ | `side F`, `Side-hair-B` | `調整` / `色変更` / `差分変更` | `調整` / `色変更` / `差分変更` | **PASS** |
| 10 | **`あほ毛`** | Không loại trừ | `dumb D`, `Dumb-hairA` | `調整` / `色変更` / `差分変更` | `調整` / `色変更` / `差分変更` | **PASS** |
| 11 | **`髪オプション`** | Không loại trừ | `front-hair-option6` | `調整` / `色変更` / `差分変更` | `調整` / `色変更` / `差分変更` | **PASS** |
| 12 | **`顔オプション`** | Không loại trừ | `Face-option-nevus2`, `Face-option-nevus1` | `調整` / `色変更` / `差分変更` | `調整` / `色変更` / `差分変更` | **PASS** |
| 13 | *`ベース髪` (`category_type=7`)* | Không loại trừ (ẩn UI) | Không hiển thị trong `コーデカテゴリ` | *(Ẩn trên UI theo `HEAD_MODEL_PART_OPTIONS`)* | *(Ẩn trên UI)* | **N/A (Theo thiết kế)** |
| 14 | **`輪郭`** | **Loại trừ** | `girl-face2` | Chỉ **`調整`** *(Không có `色変更`/`差分変更`)* | Chỉ **`調整`** | **PASS** |
| 15 | **`肌の色`** | **Loại trừ** | `0 items` trên các model DEV đã rà soát | **Không có tab chi tiết** | **Không có tab chi tiết** | **PASS** |
| 16 | **`感情表現`** | **Loại trừ** | `ggg`, `emotion-eyeA`... | Nhóm emotion riêng (`カスタム 目`/`まゆげ`/`口`/`まゆげの角度`/`カスタム 顔`), **không có 3 tab chi tiết** | Không có 3 tab chi tiết | **PASS** |

### 3.2. Kiểm tra tương tác, Multi-select `顔オプション` & Console/Network

| Hạng mục kiểm tra | Kỳ vọng | Thực tế trên DEV | Đánh giá |
| :--- | :--- | :--- | :---: |
| **Chuyển tab trong `耳`, `口`, `鼻`** | Click `調整` / `色変更` / `差分変更` ở cả khối Preview & `詳細設定` render bình thường | `耳` (`Adjustment1`, `Palette1`, `Variant1`), `鼻` (`Adjustment1`, `Palette1`, `Variant1`), `口` (`Mouth-A`: `Adjustment1`) đều render đủ nội dung & form `追加` | **PASS** |
| **Multi-select `顔オプション` & reset `SUB_VARIANT`** | Chọn nhiều item và bỏ chọn hoạt động ổn định, không lỗi JS; nếu có `SUB_VARIANT` lồng trong `VARIANT` thì reset về `value_hide ?? 0` | Chọn 2 item `Face-option-nevus2` + `Face-option-nevus1` và bỏ chọn `Face-option-nevus1` hoạt động mượt, giữ đủ 3 tab, không lỗi JS. *(Lưu ý dữ liệu DEV: `Variant1` của 2 item này hiển thị `このバリアントにはサブバリアントがありません` nên nhánh reset `SUB_VARIANT` chưa có item lồng trên DEV để kích hoạt trực tiếp, đã được cover bởi unit test `face-option-reset-sources.test.ts` trong PR #1917)* | **PASS (với ghi chú dữ liệu DEV)** |
| **Chuyển nhanh giữa các category (`耳→輪郭→口→肌の色→鼻→感情表現→目`)** | Danh sách tab cập nhật đúng theo từng category | Chuyển tab chính xác 7/7 bước, không dính tab cũ sang `輪郭`/`肌の色`/`感情表現` | **PASS** |
| **Console & Network (`api-admin-dev.surrealdolls.com`)** | Không có JS error mới, không có HTTP 4xx/5xx ở API `/customizes` | 0 `[error]` trong Console trong suốt phiên test `25/60/head`; toàn bộ request `api-admin-dev.surrealdolls.com` trả `[200]` | **PASS** |
| **Đối soát CSDL DEV (Rule 07)** | — | SSM Tunnel cổng `15432` không bật; ticket này là cấu hình tab hiển thị thuần FE (`CATEGORY_AVAILABLE_TABS`) nên không yêu cầu đối soát bảng DB | **N/A** |

---

## 4. LƯU Ý PHẠM VI & TECH DEBT LIÊN QUAN

1. **Xác nhận phạm vi với PM/BrSE:** Mô tả ticket ban đầu tách 3 phần — (1) mong muốn toàn bộ bộ phận không loại trừ đủ 3 tab, (2) nếu khó thì báo giá thêm `調整` cho `口`/`鼻`/`耳`, (3) `耳` thiếu `差分変更` là bug. Thực tế trên DEV, Dev đã hoàn thành **toàn bộ mục (1)** (đủ 3 tab cho cả 13 bộ phận không loại trừ), bao hàm luôn mục (2) và (3) trong `1.5h` (< `2h` estimate).
2. **Tech Debt đã tách ticket riêng (không tính FAIL cho 15542):**
   - `SURREALDOLLS-15584`: Pre-existing bounce-back khi bỏ chọn item `顔オプション` cuối cùng / uncontrolled Tabs ở `輪郭`.
   - `SURREALDOLLS-15585`: Lệch chính sách Esthetic Ticket `EYE_OPTION` & Gacha Lock `SUB_VARIANT` giữa BE User và Mobile.

---

## 5. BẰNG CHỨNG KIỂM THỬ (ATOMIC EVIDENCE — VIỀN HIGHLIGHT 3PX)

- `耳` (`差分変更` active + 3 tabs): [evidence_AP200_SURREALDOLLS-15542_DEV_PASS_ear_3tabs_diff.png](file:///home/nga/Documents/SurrealDoll/evidence/AP200/evidence_AP200_SURREALDOLLS-15542_DEV_PASS_ear_3tabs_diff.png)
- `口` (`Mouth-A`, `調整` active + 3 tabs): [evidence_AP200_SURREALDOLLS-15542_DEV_PASS_mouth_3tabs_adjust.png](file:///home/nga/Documents/SurrealDoll/evidence/AP200/evidence_AP200_SURREALDOLLS-15542_DEV_PASS_mouth_3tabs_adjust.png)
- `鼻` (`調整` active + 3 tabs): [evidence_AP200_SURREALDOLLS-15542_DEV_PASS_nose_3tabs_adjust.png](file:///home/nga/Documents/SurrealDoll/evidence/AP200/evidence_AP200_SURREALDOLLS-15542_DEV_PASS_nose_3tabs_adjust.png)
- `目オプション` (`Eye-star2`, 3 tabs): [evidence_AP200_SURREALDOLLS-15542_DEV_PASS_eye_option_3tabs.png](file:///home/nga/Documents/SurrealDoll/evidence/AP200/evidence_AP200_SURREALDOLLS-15542_DEV_PASS_eye_option_3tabs.png)
- `顔オプション` (3 tabs): [evidence_AP200_SURREALDOLLS-15542_DEV_PASS_face_option_3tabs.png](file:///home/nga/Documents/SurrealDoll/evidence/AP200/evidence_AP200_SURREALDOLLS-15542_DEV_PASS_face_option_3tabs.png)
- `輪郭` (Loại trừ — chỉ `調整`): [evidence_AP200_SURREALDOLLS-15542_DEV_PASS_excluded_contour_only_adjust.png](file:///home/nga/Documents/SurrealDoll/evidence/AP200/evidence_AP200_SURREALDOLLS-15542_DEV_PASS_excluded_contour_only_adjust.png)
- `肌の色` (Loại trừ — không tab chi tiết): [evidence_AP200_SURREALDOLLS-15542_DEV_PASS_excluded_skin_no_tabs.png](file:///home/nga/Documents/SurrealDoll/evidence/AP200/evidence_AP200_SURREALDOLLS-15542_DEV_PASS_excluded_skin_no_tabs.png)
- `感情表現` (Loại trừ — nhóm emotion riêng): [evidence_AP200_SURREALDOLLS-15542_DEV_PASS_excluded_emotion_no_tabs.png](file:///home/nga/Documents/SurrealDoll/evidence/AP200/evidence_AP200_SURREALDOLLS-15542_DEV_PASS_excluded_emotion_no_tabs.png)

---

## 6. MẪU COMMENT ĐỀ XUẤT CHO BACKLOG

```markdown
Đã tiến hành xác minh lại lỗi trên môi trường **DEV** (`https://admin-dev.surrealdolls.com/models/detail/25/60/head`, Model `LESCA01(không sửa)` ID 25 / Head 60):
- **Kết quả:** **PASS** — Đã khắc phục theo đúng đặc tả (bao gồm đầy đủ Mục 1, 2 và 3 của ticket).
  + Toàn bộ **12 bộ phận đầu không loại trừ hiển thị trên UI** (`目`, `目オプション`, `眉毛`, `鼻`, `口`, `耳`, `前髪`, `後ろ髪`, `横髪`, `あほ毛`, `髪オプション`, `顔オプション`) đều đã có đủ **3 tab** `調整` / `色変更` / `差分変更` ở cả khối Preview và khối `3 詳細設定` *(riêng `ベース髪` ẩn trên UI theo `HEAD_MODEL_PART_OPTIONS`)*.
  + Đặc biệt kiểm tra trực tiếp **`耳`** (đã có `差分変更` + `調整` + `色変更`), **`口`** (`Mouth-A` đã có `調整` + `色変更` + `差分変更`) và **`鼻`** (`調整` + `色変更` + `差分変更`) hoạt động bình thường, không lỗi Console hay API 4xx/5xx.
  + **3 bộ phận loại trừ** giữ nguyên đúng spec: `輪郭` chỉ có `調整`; `肌の色` không có tab chi tiết *(0 items trên dữ liệu DEV)*; `感情表現` dùng nhóm emotion riêng, không có 3 tab chi tiết.
  + `顔オプション`: multi-select/deselect hoạt động bình thường *(lưu ý trên dữ liệu DEV hiện tại chưa có `sub_customizes` lồng trong `VARIANT` nên nhánh reset `SUB_VARIANT` chưa kích hoạt trực tiếp qua data live, đã được cover bởi unit test trong PR #1917)*.
- **Bằng chứng xác thực:** Đính kèm 8 ảnh chụp màn hình DEV có khung viền highlight xanh (`evidence/AP200/evidence_AP200_SURREALDOLLS-15542_DEV_PASS_*.png`).
- **Trạng thái đề xuất:** **Resolved** (hoặc chờ merge release `release/20261209` PR #1916).
- **Actual Time:** `0.25h`
```
