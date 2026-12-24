# BÁO CÁO XÁC THỰC LỖI & RETEST (BUG VERIFICATION REPORT)
## Ticket: [SURREALDOLLS-15631](https://issoh.backlog.com/view/SURREALDOLLS-15631) (liên kết [SURREALDOLLS-15639](https://issoh.backlog.com/view/SURREALDOLLS-15639)) - Màn hình: `MODEL (モデル詳細 — 頭/体/肌/アクセ)`
### Môi trường xác thực: `STG` (`admin-stg.surrealdolls.com`) | Ngày kiểm tra: 14/12/2026

---

## 1. TỔNG QUAN & KẾT LUẬN
- **Mã Ticket:** `[SURREALDOLLS-15631]` — `[ClientFB][ADMIN][モデル詳細 - 頭/体/肌/アクセ] - 色変更: không có thiết lập độ trong suốt (透明度) của màu 乗算`
- **Trạng thái Backlog:** `Need Verify (STG)`
- **Kết luận:**
  - **Admin FE (`SURREALDOLLS-15639` — Steps 1, 2, 3):** <span style="color:green; font-weight:bold;">VERIFIED PASS 100% (STG)</span>
  - **Step 4 (App STG đối chiếu):** **CHỜ BUILD APP CÓ UNITY FIX (`SURREALDOLLS-15065` đang `In Progress`)** — không thể đóng trọn vẹn `15631` trước khi đối chiếu trên App STG.
- **Actual Time:** `0.40h`

## 2. ĐỐI SOÁT CHI TIẾT (STG ADMIN FE)

| STT | Tiêu chí kiểm thử | Kết quả kỳ vọng | Kết quả thực tế trên STG | Đánh giá |
| :-: | :--- | :--- | :--- | :-: |
| **1** | **Step 1 (`頭` — `#f0de14`, `不透明度 100%`)** | Bộ phận tối màu chuyển sang vàng kim rõ ràng (không còn gần như đen), không thêm `スクリーン色` | Mở `モデル詳細 → 少女モデル → ヘッド 79` → tab `色変更`: chọn `乗算色 = #f0de14`, `不透明度 = 100%` → preview Live2D đổi sang vàng kim rất rõ | **PASS** |
| **2** | **Step 2 (`頭` — kéo `不透明度` `50%` → `15%`)** | Màu nhạt dần theo giá trị %, không bị màu đặc | Kéo thanh trượt `不透明度` từ `100% → 50% → 15%`: màu trên preview Live2D nhạt dần mượt mà theo đúng % | **PASS** |
| **3** | **Step 3 (`体` — `/models/detail/3/83/body`)** | Có đủ `乗算色` + thanh trượt `不透明度`, đổi sang màu sáng (`#f0de14`) rõ ràng | Mở `ボディ 83` → tab `色変更`: có đầy đủ `乗算色` + `不透明度` (`0–100%`), đổi `#f0de14` ở `100%` hoạt động bình thường | **PASS** |
| **4** | **Step 4 (App STG đối chiếu)** | Màu và độ trong suốt trên App giống hệt Admin | Ticket Unity `SURREALDOLLS-15065` đang `In Progress` — cần test bổ sung trên App STG khi có build | **PENDING (APP)** |

### Bằng chứng UI (STG Admin):
- **Step 1 (`頭`, `#f0de14`, `100%`):** ![evidence_MODEL_SURREALDOLLS-15631_STG_HEAD_100_20261214.png](../../evidence/MODEL/evidence_MODEL_SURREALDOLLS-15631_STG_HEAD_100_20261214.png)
- **Step 2 (`頭`, `#f0de14`, `15%`):** ![evidence_MODEL_SURREALDOLLS-15631_STG_HEAD_50_15_20261214.png](../../evidence/MODEL/evidence_MODEL_SURREALDOLLS-15631_STG_HEAD_50_15_20261214.png)
- **Step 3 (`体`, `#f0de14`, `100%`):** ![evidence_MODEL_SURREALDOLLS-15631_STG_BODY_20261214.png](../../evidence/MODEL/evidence_MODEL_SURREALDOLLS-15631_STG_BODY_20261214.png)

## 3. MẪU COMMENT CHO BACKLOG
```markdown
【Retest Result】: Admin FE PASS 100% (Steps 1–3 trên STG) — Chờ test Step 4 trên App STG (Unity 15065 đang In Progress)
• Môi trường: https://admin-stg.surrealdolls.com/models/detail/3 (少女モデル — Master admin@admin.com)
• Kết quả Admin STG (SURREALDOLLS-15639):
  1. Step 1 (頭 — ヘッド 79 → 色変更): chọn 乗算色 #f0de14, 不透明度 100% → preview Live2D chuyển sang vàng kim rõ ràng; KHÔNG thêm スクリーン色 đúng chốt PM.
  2. Step 2 (頭): kéo 不透明度 từ 100% → 50% → 15% → màu trên preview Live2D nhạt dần mượt mà theo giá trị %, không bị đặc.
  3. Step 3 (体 — ボディ 83 → 色変更): có đầy đủ 乗算色 + thanh trượt 不透明度 (0–100%), đổi sang #f0de14 ở 100% hiển thị rõ ràng.
• Lưu ý Step 4 (App STG): Ticket Unity SURREALDOLLS-15065 hiện đang In Progress → giữ chờ build App có bản export Unity để đối chiếu 2 bên trước khi giao chị Huyền báo KH (バグチェック #47).
• Bằng chứng đính kèm (3 ảnh Admin STG):
  - Step 1 (頭 100%): evidence_MODEL_SURREALDOLLS-15631_STG_HEAD_100_20261214.png
  - Step 2 (頭 15%): evidence_MODEL_SURREALDOLLS-15631_STG_HEAD_50_15_20261214.png
  - Step 3 (体 100%): evidence_MODEL_SURREALDOLLS-15631_STG_BODY_20261214.png
```
