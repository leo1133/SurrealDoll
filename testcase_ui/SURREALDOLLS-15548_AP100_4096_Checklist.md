# 📋 CHECKLIST KIỂM THỬ CR — HỖ TRỢ UPLOAD MODEL TEXTURE 4096 (APP TỐI ĐA 2048)

> **Mã Ticket:** [SURREALDOLLS-15548](https://issoh.backlog.com/view/SURREALDOLLS-15548) *(Dev: [SURREALDOLLS-15341](https://issoh.backlog.com/view/SURREALDOLLS-15341))*  
> **Màn hình / Phạm vi:** `AP100`, `AP101`, `AP212`, `AP320`, `AP404`, BE Admin/Lambda, BE User, App `M0011`  
> **Đặc tả tham chiếu:** `CR30/11/2026` trong `1-Surreal SPEC`  
> **Môi trường thực thi:** **DEV** (`https://admin-dev.surrealdolls.com`, `https://api-admin-dev.surrealdolls.com`, DB `surreal-db-dev`)  
> **Ngày thực thi:** 03/12/2026  
> **Thư mục Evidence:** `evidence/AP100/` *(16 ảnh chụp thực tế)*  
> **Tổng kết:** **23 PASS** · **0 FAIL** · **3 PARTIAL** (`CHK-05`, `CHK-20`, `CHK-34`) · **8 NOT RUN** *(Mobile `CHK-30..32`, File KH `CHK-33`, và 4 ca phụ `CHK-07`, `CHK-18`, `CHK-19`, `CHK-22`)*

---

## 1. Modal Upload Part (`AP101` / `AP100` — Item 17 & 19)

| ID | Hạng mục kiểm tra | Kết quả thực tế (DEV — 03/12/2026) | Mức ưu tiên | Trạng thái |
| :--- | :--- | :--- | :---: | :---: |
| `CHK-01` | Text ghi chú dưới ô upload Live2D (Item 17) | Đã bỏ câu cảnh báo 2048 cũ; hiển thị đúng đủ 4 dòng JP mới trên Head, Body, Body Acc (`evidence_AP100_CHK01_modal_label_head_DEV_PASS_20261203.png`). | High | `[x] PASS` |
| `CHK-02` | Upload thành công part `4096` | Upload `test_head_4096.zip` thành công (`sub_id = 219` trên `LESCA02`), không treo `抽出中` (`evidence_AP100_CHK02_CHK03_head4096_DEV_PASS_20261203.png`). | High | `[x] PASS` |
| `CHK-03` | Tự động tạo bản `2048` sau khi upload gốc `4096` | Hệ thống tự động tạo `2048` (`is_origin=false, resize_status=2`) sau ~30s; `1024`/`512` giữ nguyên `未作成`. | High | `[x] PASS` |
| `CHK-04` | Polling dừng đúng khi hoàn tất hoặc lỗi | Polling dừng sạch sau khi chuyển `利用可能`/`作成済み` và sau khi `8192` bị reject (0 request thừa). | High | `[x] PASS` |
| `CHK-05` | Chặn độ phân giải không hợp lệ (`> 4096`) | Upload `test_invalid_8192.zip` (`sub_id = 220`): BE Lambda reject sạch (`extract_status = 3`, không treo `抽出中`). **Lưu ý UI:** part 8192 biến mất âm thầm sau ~5s, **không hiện toast/trạng thái lỗi** cho Admin biết nguyên nhân (`evidence_AP100_CHK05_8192_rejected_no_toast_DEV_20261203.png`). | High | `[~] PARTIAL` |
| `CHK-06` | Validate định dạng, dung lượng & trường bắt buộc | Empty submit: báo `Live2Dファイルは空欄にできません。`. Upload `.pdf` vào ô `.zip`: báo `無効な画像形式です。サポート形式: ZIP。` *(minor wording: ghi "画像形式" cho ô zip)*. (`evidence_AP101_CHK06_*.png`). | Medium | `[x] PASS` |
| `CHK-07` | Regression upload part gốc `≤ 2048` | Chưa chạy upload mới trong lượt này (đã xác nhận part `2048` hiện hữu `sub_id=216, 209` trên `LESCA02` hoạt động bình thường). | Medium | `[ ] NOT RUN` |

---

## 2. Màn Hình Chi Tiết Model (`AP100` — Item 6.4 & 6.6)

| ID | Hạng mục kiểm tra | Kết quả thực tế (DEV — 03/12/2026) | Mức ưu tiên | Trạng thái |
| :--- | :--- | :--- | :---: | :---: |
| `CHK-08` | UI & giá trị `デフォルト解像度` (Item 6.4) | Chỉ có 3 nút `2048`/`1024`/`512` (mặc định `2048`), không có `4096`; đổi sang `1024` và khôi phục `2048` lưu thành công (`evidence_AP100_CHK08_default_res_DEV_PASS_20261203.png`). | High | `[x] PASS` |
| `CHK-09` | Badge dưới thumbnail part gốc `4096` (Item 6.6) | Part `sub_id=218` và `sub_id=219` hiển thị đủ 4 ô đúng thứ tự `4096 - 2048 - 1024 - 512`; mức đã tạo highlight xanh dương theo theme (`evidence_AP100_CHK09_CHK10_badges_DEV_PASS_20261203.png`). | High | `[x] PASS` |
| `CHK-10` | Badge dưới thumbnail part gốc `≤ 2048` (Item 6.6) | Part `sub_id=216`, `209` chỉ hiển thị 3 ô `2048 - 1024 - 512`, không có ô `4096`. | High | `[x] PASS` |

---

## 3. Tab Độ Phân Giải & Unity Preview (`AP212` / `AP320` / `AP404` — Item 0, 4, 5)

| ID | Hạng mục kiểm tra | Kết quả thực tế (DEV — 03/12/2026) | Mức ưu tiên | Trạng thái |
| :--- | :--- | :--- | :---: | :---: |
| `CHK-11` | Danh sách ô độ phân giải & nhãn `オリジナル` | Gốc `4096` (`sub_id=218, 219`): 4 ô `4096-2048-1024-512`, nhãn `オリジナル` ở `4096`. Gốc `2048` (`sub_id=216`): 3 ô `2048-1024-512`, nhãn `オリジナル` ở `2048` (`evidence_AP404_CHK11_CHK12_CHK16_DEV_PASS_20261203.png`, `evidence_AP320_CHK11_2048_only_DEV_PASS_20261203.png`). | High | `[x] PASS` |
| `CHK-12` | Label ghi chú cuối tab độ phân giải (Item 5) | Đủ 3 dòng gồm dòng cuối mới `※ アプリでの表示は最大2048pxです。元ファイルが4096pxの場合、アプリでは2048px版が表示されます。` trên cả Head & Accessory. | Medium | `[x] PASS` |
| `CHK-13` | Unity Preview texture `4096` & chuyển đổi | Click `4096` render được texture 4096 trên Unity, hiển thị `プレビュー中： 4096`, đổi qua lại `2048 ↔ 4096` mượt (`evidence_AP404_CHK13_unity_4096_DEV_PASS_20261203.png`). | High | `[x] PASS` |
| `CHK-14` | Regression Bug `SURREALDOLLS-15512` tại `AP404` | Kiểm tra read-only trên `LESCA01` (`sub_id=215`): chuyển `2048 → 4096 → 2048` load đúng `texture_00.png` 4096, **Head & Body vẫn hiển thị đầy đủ**, không bị mất (`evidence_AP404_CHK14_15512_unity_4096_DEV_PASS_20261203.png`). | High | `[x] PASS` |
| `CHK-15` | Hiển thị mặc định lần đầu upload `4096` | **PASS (BA chốt Option B — 03/12/2026):** Mở lần đầu Head `4096` mới upload (`sub_id=219`) mặc định preview **`プレビュー中： 2048`** theo default `AP100 = 2048` (do bản `2048` đã tự tạo sẵn), BA đã chốt giữ hành vi này và cập nhật lại Spec (`evidence_AP212_CHK15_first_open_2048_DEV_FAIL_20261203.png`). | High | `[x] PASS` |
| `CHK-16` | Hiển thị lần ≥ 2 khi default = `2048` (gốc `4096`) | Mở lại `sub_id=218` khi `LESCA02` default = `2048` → mặc định preview `プレビュー中： 2048`. | High | `[x] PASS` |
| `CHK-17` | Fallback lần ≥ 2 khi default chưa tạo (gốc `4096`) | Đổi default `LESCA02` sang `1024`, mở `sub_id=218` (chưa tạo `1024`) → fallback đúng về **`プレビュー中： 2048`**, không về `4096` (`evidence_AP404_CHK17_fallback_2048_DEV_PASS_20261203.png`). | High | `[x] PASS` |
| `CHK-18` | Hiển thị lần ≥ 2 khi default đã tạo (gốc `4096`) | Chưa kiểm tra riêng (có thể test nhanh bằng cách chọn default `512` trên `LESCA02` sau khi `sub_id=218` đã tạo `512`). | Medium | `[ ] NOT RUN` |
| `CHK-19` | Regression fallback lần ≥ 2 (gốc `≤ 2048`) | Chưa kiểm tra riêng trên part gốc `1024` với default `2048`. | Medium | `[ ] NOT RUN` |
| `CHK-20` | Nút `作成` / `Retry` ở ô `2048` của part gốc `4096` | Đã xác nhận ô `2048` không có nút `作成` khi `作成済み`/`処理中`. **Chưa test được nhánh `失敗` → `Retry`** (cần Dev hỗ trợ mô phỏng lỗi Lambda). | High | `[~] PARTIAL` |
| `CHK-21` | Tạo thủ công `1024` / `512` trên part gốc `4096` | Bấm `作成` ở `512` (`sub_id=218`): toast `解像度の作成をリクエストしました。` → `処理中...` → `✓ 作成済み`, polling dừng sạch (`evidence_AP404_CHK21_create_512_DEV_PASS_20261203.png`). | High | `[x] PASS` |
| `CHK-22` | Chặn tạo độ phân giải cao hơn gốc (`MSG229`) | Chưa chạy trên part gốc `1024` (đã xác nhận part gốc `2048` không có ô `4096`). | Medium | `[ ] NOT RUN` |
| `CHK-23` | Edge case: vào màn khi `2048` đang `処理中` / `失敗` | Kiểm tra read-only `sub_id=214` (`resize_status=1`): hiển thị `処理中...` + spinner, disable form Save, preview `4096`, trang không crash/treo (`evidence_AP404_CHK23_processing_2048_DEV_PASS_20261203.png`). | Medium | `[x] PASS` |

---

## 4. Backend API & Đối Soát CSDL (Read-Only)

| ID | Hạng mục kiểm tra | Kết quả thực tế (DEV — 03/12/2026) | Mức ưu tiên | Trạng thái |
| :--- | :--- | :--- | :---: | :---: |
| `CHK-24` | Admin API trả đủ list resolutions gồm `4096` | `GET /3d-models/51` và `GET .../sub-models/218` trả đủ `4096` (`is_origin=true`) & `2048` (`is_origin=false`). `PATCH /3d-models/51` với `resolution=4096` bị chặn **422** (`Default model resolution must be 512, 1024, or 2048`). | High | `[x] PASS` |
| `CHK-25` | User API chặn lọt `4096` (Output) | `GET /api/v1/user-model-setting/`: `LESCA01` trả `available_resolutions=[512, 1024, 2048]`, `LESCA02` trả `[512, 2048]` (0 `4096`). Chọn `1024` trên `LESCA02` → `GET /3d-model/51` fallback đúng sang `..._2048.zip` cho cả `sub_id=219` & `218`. Part `sub_id=211, 212, 214` (2048 đang `処理中`) trả `model3=null`, không lọt `4096`. | High | `[x] PASS` |
| `CHK-26` | User API chặn nhận `resolution=4096` (Input) | Cả `POST /api/v1/user-model-setting/override/three_d_model/resolution` và `POST /api/v1/user-model-setting/save/three_d_model` khi truyền `resolution=4096` đều bị BE chặn **`HTTP 400`** (`{"detail":"Resolution above 2048 is not supported."}`). | High | `[x] PASS` |
| `CHK-27` | Đối soát CSDL (`three_d_sub_model_variants` & `user_model_resolution_settings`) | `surreal-db-dev`: `sub_id=218, 219` lưu đúng `4096` (`is_origin=true`) và `2048` (`is_origin=false, resize_status=2`); `sub_id=220` (8192) lưu `extract_status=3`; `user_model_resolution_settings` chỉ có `2048/1024/512` (0 bản ghi `4096`). | Medium | `[x] PASS` |

---

## 5. Phía App (`M0011`, Livestream, Preview)

| ID | Hạng mục kiểm tra | Kết quả thực tế (DEV — 03/12/2026) | Mức ưu tiên | Trạng thái |
| :--- | :--- | :--- | :---: | :---: |
| `CHK-28` | Pulldown độ phân giải `M0011` (Item 11) | Đã kiểm tra trên App thật (`LESCA01`): pulldown hiển thị đúng `✓ 2048`, `1024`, `512`, không hiển thị `4096` (`10_App_M0011_Pulldown_Max_2048_PASS.png`). | High | `[x] PASS` |
| `CHK-29` | Chọn độ phân giải `2048` trên App | Avatar (Head + Body) hiển thị rõ nét, đúng hình ở độ phân giải `2048` (`10_App_M0011_Pulldown_Max_2048_PASS.png`). | High | `[x] PASS` |
| `CHK-30` | Fallback khi chọn mức chưa tạo trên App | Cần test trên thiết bị Mobile App (iOS/Android). | High | `[ ] NOT RUN` |
| `CHK-31` | Model hỗn hợp nhiều độ phân giải | Cần test trên thiết bị Mobile App (iOS/Android). | High | `[ ] NOT RUN` |
| `CHK-32` | Livestream & các màn Preview khác trên App | Cần test trên thiết bị Mobile App (iOS/Android). | High | `[ ] NOT RUN` |

---

## 6. E2E File Thực Tế KH & Chức Năng Liên Quan (Regression)

| ID | Hạng mục kiểm tra | Kết quả thực tế (DEV — 03/12/2026) | Mức ưu tiên | Trạng thái |
| :--- | :--- | :--- | :---: | :---: |
| `CHK-33` | Test E2E bằng file model KH (`最新テクスチャ4096`) | Chờ nhận file `.zip` 4096 thật của KH từ PM (`Mume_ウエン`). | High | `[ ] NOT RUN` |
| `CHK-34` | Chức năng phụ trợ hoạt động với part `4096` | Đã kiểm tra **Tracking Settings** (`AP213`) trên `sub_id=219`: hiển thị & mở rộng đủ 17 tham số bình thường (`evidence_AP213_CHK34_tracking_4096_DEV_PASS_20261203.png`). Các mục Coordinate / Customize / Color / Gacha cần verify bổ sung nếu cần. | Medium | `[~] PARTIAL` |
