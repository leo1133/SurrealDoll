# BÁO CÁO XÁC THỰC LỖI & RETEST (BUG VERIFICATION REPORT)
## Ticket: [SURREALDOLLS-15639](https://issoh.backlog.com/view/SURREALDOLLS-15639) - Màn hình: `MODEL (モデル詳細 — 色変更)`
### Môi trường xác thực: `STG` (`admin-stg.surrealdolls.com`, Unity WebGL `2026.12.08`) | Ngày kiểm tra: 14/12/2026

---

## 1. TỔNG QUAN & KẾT LUẬN
- **Mã Ticket:** `[SURREALDOLLS-15639]` — `[BUG] FE [M00121 Streaming Setup – Initial – Costume Settings – Custom Sub-screen] - Lỗi Chức năng thay đổi màu sắc`
- **Trạng thái Backlog:** `Need Verify (STG)`
- **Kết luận:** <span style="color:green; font-weight:bold;">VERIFIED PASS 100% (Admin FE + Unity WebGL trên STG)</span>
- **Đề xuất hành động:** Chuyển **`Resolved` / `完了`** giao **`Mume_ウエン`** *(Tester cập nhật thủ công trên Backlog)*.
- **Actual Time:** `0.15h`

## 2. ĐỐI SOÁT CHI TIẾT (STG LIVE UI — `https://admin-stg.surrealdolls.com/models/detail/3/79/head`)

| STT | Nội dung lỗi cần kiểm tra | Kết quả kỳ vọng | Kết quả thực tế trên STG | Đánh giá |
| :-: | :--- | :--- | :--- | :-: |
| **1** | **① Độ trong suốt (`不透明度` / Opacity)** | Kéo thanh `不透明度` (`100% → 50% → 15%`) áp dụng độ trong suốt chính xác, màu nhạt dần chứ không hiển thị màu đặc | Kéo `100% → 50% → 15%` trên Live2D preview nhạt dần mượt mà đúng theo giá trị % | **PASS** |
| **2** | **② Ánh xạ màu trắng (`#FFFFFF`) khi dùng Multiply** | Chọn màu trắng (`#FFFFFF`) nhuộm trắng được màu mắt đỏ mặc định, không bị trả về màu mặc định | Chọn `乗算色 = #FFFFFF`, `不透明度 = 100%` trên `Palette1` → mắt đỏ chuyển sang màu trắng sáng rõ ràng trên Live2D preview | **PASS** |

### Bằng chứng UI (STG Admin):
- **Ảnh 1 — Multiply màu trắng `#FFFFFF` (nhuộm trắng mắt đỏ thành công):** ![evidence_MODEL_SURREALDOLLS-15639_STG_WHITE_PASS_20261214.png](../../evidence/MODEL/evidence_MODEL_SURREALDOLLS-15639_STG_WHITE_PASS_20261214.png)
- **Ảnh 2 — Opacity `100%` (`#f0de14`):** ![evidence_MODEL_SURREALDOLLS-15631_STG_HEAD_100_20261214.png](../../evidence/MODEL/evidence_MODEL_SURREALDOLLS-15631_STG_HEAD_100_20261214.png)
- **Ảnh 3 — Opacity `15%` (`#f0de14`, nhạt dần rõ ràng):** ![evidence_MODEL_SURREALDOLLS-15631_STG_HEAD_50_15_20261214.png](../../evidence/MODEL/evidence_MODEL_SURREALDOLLS-15631_STG_HEAD_50_15_20261214.png)

## 3. MẪU COMMENT CHO BACKLOG
```markdown
【Kết quả Retest】: PASS (STG — Admin FE + Unity WebGL 2026.12.08)
• Trạng thái đề xuất: Resolved (giao Mume_ウエン)
• Môi trường: https://admin-stg.surrealdolls.com/models/detail/3/79/head (少女モデル — Master admin@admin.com)

• Nội dung đã kiểm tra trên STG:
  1. Lỗi ① (Độ trong suốt Opacity / 不透明度): Kéo thanh trượt 不透明度 từ 100% → 50% → 15% → màu sắc trên preview Live2D nhạt dần chính xác theo giá trị %, không còn bị màu đặc.
  2. Lỗi ② (Ánh xạ màu trắng #FFFFFF khi dùng Multiply): Chọn màu trắng (#FFFFFF) + 不透明度 100% → màu mắt đỏ mặc định chuyển sang màu trắng rõ ràng, không còn bị trả về màu mặc định.

• Bằng chứng đính kèm:
  - Ảnh chọn màu trắng #FFFFFF (100%): evidence_MODEL_SURREALDOLLS-15639_STG_WHITE_PASS_20261214.png
  - Ảnh Opacity 100% vs 15%: evidence_MODEL_SURREALDOLLS-15631_STG_HEAD_100_20261214.png / evidence_MODEL_SURREALDOLLS-15631_STG_HEAD_50_15_20261214.png
```
