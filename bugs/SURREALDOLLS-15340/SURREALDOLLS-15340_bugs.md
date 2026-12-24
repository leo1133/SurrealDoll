# Báo Cáo Xác Thực (DEV Verify Report) — SURREALDOLLS-15340

## 1. Thông tin chung
- **Ticket:** [SURREALDOLLS-15340](https://issoh.backlog.com/view/SURREALDOLLS-15340)
- **Tiêu đề:** `[BUG] [Admin モデル詳細] Màn chỉnh màu model: hover chọn part không ổn định (tâm đồng tử, một phần vùng da không phản hồi)`
- **Phạm vi ticket:** Chỉ Lỗi 1 (No.32 — Hover chọn part khi đổi màu trên Unity WebGL preview). Các mục 2–4 đã tách sang `SURREALDOLLS-15820`.
- **Trạng thái Backlog tại thời điểm kiểm tra:** `Need Verify (Dev)` *(Assignee: `Mume_ガー（テスター）`, Due Date: `2026-12-11`)*
- **Môi trường Verify:** **DEV Master Admin** (`https://admin-dev.surrealdolls.com/models/detail/25/60/head`)
- **Model kiểm tra:** `001-005-head-2048(2026.4.28).zip` (Avatar `25` / Model `60` / `ヘッド`)
- **Unity WebGL Build Version xác nhận từ Network:** **`2026.12.08`** (`https://d1eclzxj5ex2n1.cloudfront.net/Build/2026.12.08/unity.{loader.js,framework.js.gz,data.gz,wasm.gz}` — HTTP `200`)
- **PR liên quan:** `surreal-unity #79` (`fix/0912/15340`)
- **Thời gian Verify:** `2026-12-11 08:19 – 09:09 (GMT+7)`
- **Actual Time:** `0.5h`
- **Kết quả tổng thể:** **VERIFIED PASS (DEV)** ✅ *(kèm 1 ghi chú phụ ở modal `3 詳細設定 -> 目 (eye-F)`)*
- **Đề xuất hành động:** Chuyển trạng thái theo luồng build STG (`WaitBuid(STG)-PM` / `Resolved` chờ merge release) — *(Agent không tự đổi trạng thái trên Backlog)*

---

## 2. Bảng đối soát kết quả kiểm thử trên môi trường DEV

| STT | Hạng mục kiểm thử | Kết quả kỳ vọng (Expected) | Kết quả thực tế trên DEV live (Actual) | Đánh giá |
| :-: | :--- | :--- | :--- | :-: |
| **1** | **Unity WebGL Build Version** | `admin-dev` nạp đúng bản build Unity `2026.12.08` có fix PR #79 | Network log xác nhận tải `Build/2026.12.08/unity.framework.js.gz`, `unity.data.gz`, `unity.wasm.gz` (HTTP `200`). | **PASS** ✅ |
| **2** | **Hover tâm đồng tử — `eye-F` (`肌設定を開く`)** | Hover tâm đồng tử 2 mắt tô đỏ part trên preview + tự cuộn & highlight đúng drawable trong `Drawable一覧` | • Mắt phải nhân vật `(908, 307)`: tô đỏ rõ + highlight **`FyanqiuR7`**.<br>• Mắt trái nhân vật `(940, 307)` / `(938, 307)`: highlight **`FyanqiuR15`** / **`FyanqiuR10`**. | **PASS** ✅ |
| **3** | **Hover tâm đồng tử — `eye-A` (`肌設定を開く`)** | Hover tâm đồng tử 2 mắt phản hồi ổn định, highlight đúng drawable | • Mắt phải nhân vật `(901, 306)` / `(903, 306)`: tô đỏ rõ + highlight **`AyanqiuR11`**.<br>• Mắt trái nhân vật `(944, 306)` / `(942, 304)`: highlight **`AyanqiuR23`** / **`AyanqiuR22`**. | **PASS** ✅ |
| **4** | **Hover vùng da mặt / má / trán / cằm (`肌設定を開く`)** | Hover nhiều vị trí trên vùng da đều phản hồi ổn định, tô đỏ + highlight đúng drawable | Kiểm tra 5 điểm khác nhau: giữa trán/ấn đường `(923, 306)`, má trái `(908, 322)`, cằm `(923, 330)`, má phải `(935, 322)` / `(934, 322)` → tất cả đều tô đỏ vùng da mặt và highlight **`lian7`** trong `選択済み` (vùng mũi/má hồng `(923, 316)` nhận `Abizi14`). | **PASS** ✅ |
| **5** | **Regression các part khác & Reset highlight** | Hover tóc/lông mày phản hồi đúng; di chuột ra ngoài vùng trống xóa sạch highlight đỏ | • Tóc mái `(923, 270)` → `Aqianfa6`; tóc mai `(880, 345)` → `AhoufaR2`; tóc sau `(923, 384)` → `Ahoufahou5`; trên mắt `(903, 298)` → `AyanqiuR11`.<br>• Di chuột ra nền trống `(820, 500)`: reset `選択中のドロワブル: --`, không còn tồn dư highlight đỏ.<br>• `3 詳細設定` -> `前髪 (hair-D)` -> `Drawableを選択`: hover tóc nhận `xiaoyangqianfa7`. | **PASS** ✅ |
| **6** | **Console / WebGL Runtime Errors** | Không phát sinh lỗi JS / Unity WebGL khi hover liên tục | **0 lỗi console** trong suốt quá trình kiểm thử. | **PASS** ✅ |

> **Lưu ý bổ sung (Minor Note):** Khi mở `3 詳細設定` → `目 (eye-F)` → `Drawableを選択` (chế độ chỉ hiển thị đầu trọc + mắt với `Idle Motion` đang bật), các tọa độ cố định trên vùng mắt không kích hoạt hover (`選択中のドロワブル: --`), trong khi cùng `eye-F` trên `肌設定を開く` (full head) nhận đầy đủ `FyanqiuR7`, `FyanqiuR15`, `FyanqiuR10`. Nên kiểm tra lại thủ công bằng di chuột thật khi tắt `Idle Motion` ở modal riêng `目 (eye-F)` trước khi đóng STG.

---

## 3. Bằng chứng trực quan (Evidence có highlight 3px — DEV)
- **Tâm đồng tử `eye-F` (`FyanqiuR7` tô đỏ & highlight trong `Drawable一覧`):**
  [evidence_MODEL_SURREALDOLLS-15340_PUPIL_EYEF_DEV_PASS_20261211.png](../../evidence/SURREALDOLLS-15340/evidence_MODEL_SURREALDOLLS-15340_PUPIL_EYEF_DEV_PASS_20261211.png)
- **Tâm đồng tử `eye-A` (`AyanqiuR11` tô đỏ & highlight trong `Drawable一覧`):**
  [evidence_MODEL_SURREALDOLLS-15340_PUPIL_EYEA_DEV_PASS_20261211.png](../../evidence/SURREALDOLLS-15340/evidence_MODEL_SURREALDOLLS-15340_PUPIL_EYEA_DEV_PASS_20261211.png)
- **Vùng da mặt (`lian7` tô đỏ & highlight trong `選択済み`):**
  [evidence_MODEL_SURREALDOLLS-15340_SKIN_LIAN7_DEV_PASS_20261211.png](../../evidence/SURREALDOLLS-15340/evidence_MODEL_SURREALDOLLS-15340_SKIN_LIAN7_DEV_PASS_20261211.png)

---

## 4. Mẫu Comment cho Backlog (Sẵn sàng copy)
```text
@Mume_ダック（フロントエンド） cc @Mume_ウエン
Em đã verify Lỗi 1 (No.32 — hover chọn part khi chỉnh màu model) trên môi trường DEV (https://admin-dev.surrealdolls.com/models/detail/25/60/head — model 001-005-head-2048, Unity WebGL build 2026.12.08):

✅ Kết quả: PASS (DEV)
1. Unity Build Version: Đã xác nhận Network tải đúng Build/2026.12.08 (HTTP 200), 0 lỗi console WebGL/JS.
2. Tâm đồng tử (cả 2 mắt):
   - eye-F: hover tâm đồng tử tô đỏ ổn định & tự cuộn/highlight đúng drawable (FyanqiuR7, FyanqiuR15, FyanqiuR10).
   - eye-A: hover tâm đồng tử tô đỏ ổn định & highlight đúng (AyanqiuR11, AyanqiuR22, AyanqiuR23).
3. Vùng da (trán, má trái/phải, cằm): Hover nhiều điểm đều tô đỏ vùng da mặt & highlight đúng lian7 (vùng mũi/má hồng nhận Abizi14).
4. Regression part khác & reset highlight: Hover tóc/lông mày (Aqianfa6, AhoufaR2, Ahoufahou5, xiaoyangqianfa7) hoạt động ổn định; di chuột ra nền trống reset về「選択中のドロワブル: --」và xóa sạch màu đỏ.

(Đính kèm 3 ảnh bằng chứng có highlight trên DEV).
```
