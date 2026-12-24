# BÁO CÁO XÁC THỰC LỖI & RETEST (BUG VERIFICATION REPORT)
## Ticket: [SURREALDOLLS-16160](https://issoh.backlog.com/view/SURREALDOLLS-16160) - Màn hình: `AP400` / `AQ300` (Head / Accessory / Parameter Settings / Crop Modal)
### Môi trường xác thực: `DEV` (`https://admin-dev.surrealdolls.com`) | Ngày kiểm tra: 22/12/2026
### Áp dụng: Quy chuẩn Trụ cột 6 (`Universal_Rules/06_bug_reporting_rule.md`) & Master Policy (`GEMINI.md`)

---

## 1. TỔNG QUAN TÌNH TRẠNG & KẾT LUẬN RETEST

- **Mã Ticket:** `[SURREALDOLLS-16160]`
- **Tiêu đề:** `[BUG][AP400][AQ300][FE] - Preview Unity tải lỗi không báo gì; khung cắt ảnh nằm ngoài ảnh vẫn áp dụng được`
- **Trạng thái Backlog hiện tại:** `Need Verify (Dev)` (Assignee: `Mume_ガー（テスター）`)
- **Môi trường kiểm tra:** `DEV` (`https://admin-dev.surrealdolls.com/models/detail/51/221/head`, tài khoản Master `admin@admin.com`)
- **Kết luận thẩm định:**
  - **Bước 1 (Load bình thường Head Preview & `パラメーター設定`):** **PASS**
  - **Bước 3 (Khung cắt ảnh ngoài/trong ảnh → nút `アイテム画像に適用`):** **PASS**
  - **Bước 2 (Chặn `model3.json` → Toast `CMMSG48` & tắt loading):** **PARTIAL PASS / CẦN XÁC NHẬN (FE PASS, Unity Canvas vẫn quay `Loading...`)**
    - **Phần FE (React):** Hiển thị đúng **1 toast `「読み込みに失敗しました。」`** (CMMSG48), không trùng lặp, không lộ lỗi tiếng Anh; DOM loading overlay của React đã tắt (`loadingEls: []`, `spinners: []`, các nút `Idle Motion`, `Motion Drag`, `Center` đã hiển thị).
    - **Phát hiện thực tế trên Unity WebGL thật (`<canvas>`):** Bên trong chính `<canvas>` của Unity WebGL, nền xanh + vòng xoay `Loading...` nội bộ của Unity **vẫn tiếp tục quay mãi** (đã kiểm tra sau 10 giây kể từ lúc toast xuất hiện và biến mất, vòng xoay vẫn tiếp tục chạy).
- **Đề xuất hành động (Tester quyết định & cập nhật thủ công trên Backlog):**
  - Nếu yêu cầu *"preview không quay loading mãi"* tính cả vòng xoay nội bộ bên trong `<canvas>` Unity → **REOPEN** (hoặc tạo ticket/subtask cho Unity/FE để ẩn canvas hoặc gửi tín hiệu tắt màn hình loading nội bộ của Unity khi load lỗi).
  - Nếu phạm vi ticket `[FE]` chỉ yêu cầu FE bật toast `CMMSG48` và tắt DOM loading overlay của React → **処理済み (Resolved)** kèm lưu ý phần vòng xoay nội bộ của Unity canvas.
- **Actual Time:** `0.5h` (30 phút retest live trên DEV với Unity thật, chặn `model3.json`, kiểm tra DOM/Canvas sau +10s và chụp ảnh highlight 3px)

---

## 2. KẾT QUẢ ĐỐI SOÁT CHI TIẾT TRÊN MÔI TRƯỜNG DEV (`admin-dev`)

| STT | Kịch bản kiểm thử (Theo Comment #18 của `Mume_ウエン`) | Kết quả kỳ vọng (Expected) | Kết quả thực tế trên DEV live (Actual) | Đánh giá | Bằng chứng (Evidence) |
| :-: | :--- | :--- | :--- | :-: | :--- |
| **1A** | Mở chi tiết 1 model bình thường, phần đầu (Head): `/models/detail/51/221/head`, chờ preview tải xong | Model hiện bình thường, KHÔNG có toast lỗi | Model Head (`head-01-A.zip`, `プレビュー中：2048`) hiển thị bình thường, `Loading...` tắt hẳn, **0 toast lỗi** | **PASS** | [evidence_AP400_16160_case1a_head_preview_DEV_PASS.png](../../evidence/AP400/evidence_AP400_16160_case1a_head_preview_DEV_PASS.png) |
| **1B** | Mở tiếp hộp `パラメーター設定` (cài đặt parameter), chờ preview trong modal tải xong | Model trong modal hiện bình thường, KHÔNG có toast lỗi | Modal `パラメーター設定` tải đủ danh sách parameter + preview Head bình thường, nút camera enabled, **0 toast lỗi** | **PASS** | [evidence_AP400_16160_case1b_param_modal_DEV_PASS.png](../../evidence/AP400/evidence_AP400_16160_case1b_param_modal_DEV_PASS.png) |
| **2** | Bật `Disable cache`, chặn request URL chứa `model3.json` (`head-01-A.model3.json`), tải lại trang | Hiện đúng 1 toast `「読み込みに失敗しました。」`, preview không quay loading mãi | • Request `.../head-01-A.model3.json` bị chặn (`aborted`).<br>• Hiện đúng **1 toast `「読み込みに失敗しました。」`** sau ~5s, không lỗi tiếng Anh.<br>• DOM loading overlay của React tắt hoàn toàn (`loadingEls: []`, `spinners: []`).<br>• **LƯU Ý:** Bên trong `<canvas>` Unity WebGL, màn hình nền xanh + vòng xoay `Loading...` nội bộ của Unity **vẫn tiếp tục quay** kể cả sau **+10 giây**. | **PARTIAL / LƯU Ý UNITY** | [evidence_AP400_16160_case2_model3json_blocked_toast_DEV_PASS.png](../../evidence/AP400/evidence_AP400_16160_case2_model3json_blocked_toast_DEV_PASS.png)<br>[evidence_AP400_16160_case2_after10s_unity_canvas_loading_DEV.png](../../evidence/AP400/evidence_AP400_16160_case2_after10s_unity_canvas_loading_DEV.png) |
| **3A** | Bỏ block, tải lại trang → `パラメーター設定` → bấm nút máy ảnh → thu nhỏ & kéo khung cắt ra hẳn ngoài ảnh | Nút `アイテム画像に適用` bị mờ (`disabled`) | `imgBox={x:668, y:346.5, w:104, h:120}`, `cropBox={x:527.5, y:206, w:67, h:67}` (nằm hoàn toàn ngoài ảnh) → Nút `アイテム画像に適用` bị mờ, `disabled=true` | **PASS** | [evidence_AP400_16160_case3a_crop_outside_disabled_DEV_PASS.png](../../evidence/AP400/evidence_AP400_16160_case3a_crop_outside_disabled_DEV_PASS.png) |
| **3B** | Kéo khung cắt chạm/chồng lại lên ảnh (không bấm áp dụng) | Nút `アイテム画像に適用` sáng lại (`enabled`, bấm được) | `cropBox={x:686.5, y:373, w:67, h:67}` (chồng lên ảnh) → Nút `アイテム画像に適用` sáng lại, `disabled=false` | **PASS** | [evidence_AP400_16160_case3b_crop_inside_enabled_DEV_PASS.png](../../evidence/AP400/evidence_AP400_16160_case3b_crop_inside_enabled_DEV_PASS.png) |

---

## 3. DỮ LIỆU ĐỐI SOÁT KỸ THUẬT (NETWORK / DOM LOGS)

- **URL kiểm thử:** `https://admin-dev.surrealdolls.com/models/detail/51/221/head`
- **Request bị chặn ở Bước 2:**
  `https://d1eclzxj5ex2n1.cloudfront.net/three_d_model_data/part_zip/51_2_head-01-a_20261203040728083345_2048/head-01-A/head-01-A.model3.json`
- **Toast ghi nhận ở Bước 2:** `["読み込みに失敗しました。"]` (`matchingToastCount: 1`)
- **DOM check ở Bước 2 (tại thời điểm hiện toast `+0s` và sau `+10s`):**
  - `loadingEls: []`
  - `spinners: []`
  - Kết luận kỹ thuật: Vòng xoay `Loading...` còn nhìn thấy trên màn hình ở Bước 2 là **đồ họa render trực tiếp bên trong Unity WebGL `<canvas>`**, không phải HTML overlay của React.

---

## 4. MẪU COMMENT CHUẨN SẴN SÀNG CHO BACKLOG

```markdown
【Retest Result - DEV (`admin-dev`)】:
Đã thực hiện đầy đủ 3 bước kiểm thử trên `https://admin-dev.surrealdolls.com/models/detail/51/221/head` (tài khoản Master `admin@admin.com`):

1. **Mở Head preview & hộp パラメーター設定 (tải bình thường):** ✅ PASS
   - Model `head-01-A.zip` hiển thị bình thường ở cả màn Head và modal `パラメーター設定`, không xuất hiện toast lỗi.
2. **Disable cache + Block `head-01-A.model3.json` → tải lại trang:** ⚠️ CẦN XÁC NHẬN (FE PASS / Unity Canvas vẫn quay Loading)
   - ✅ Đã hiển thị đúng 1 toast `「読み込みに失敗しました。」` (CMMSG48), không trùng lặp, không lộ lỗi tiếng Anh.
   - ✅ DOM loading overlay của React FE đã tắt (các nút `Idle Motion`, `Motion Drag`, `Center` hiện ra).
   - ⚠️ **Phát hiện trên Unity thật:** Vòng xoay `Loading...` nền xanh **bên trong chính `<canvas>` của Unity WebGL** vẫn tiếp tục quay mãi (đã kiểm tra sau +10 giây vẫn không dừng). Nhờ chị @Mume_ウエン / @Mume_ハイ（フロントエンド） xác nhận phần loading nội bộ trong Unity canvas có cần xử lý (ẩn canvas hoặc fix bên Unity) hay phạm vi ticket FE chốt đến đây là đạt ạ.
3. **Chụp ảnh từ preview → kéo khung cắt ra ngoài ảnh / chạm lại ảnh:** ✅ PASS
   - Kéo khung cắt ra hẳn ngoài ảnh: nút `アイテム画像に適用` bị mờ (`disabled`).
   - Kéo khung cắt chạm lại ảnh: nút `アイテム画像に適用` sáng và bấm được lại.

(Đính kèm 6 ảnh bằng chứng tương ứng cho các bước 1A, 1B, 2, 2 +10s, 3A, 3B)
```

> ⚠️ **LƯU Ý AN TOÀN BACKLOG:** Agent TUYỆT ĐỐI không tự ý chuyển trạng thái hay đăng comment lên Backlog. Tester vui lòng kiểm tra lại phát hiện ở Bước 2, đính kèm ảnh và chủ động cập nhật trạng thái trên Backlog.
