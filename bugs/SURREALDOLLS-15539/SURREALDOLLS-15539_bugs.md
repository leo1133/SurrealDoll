# BÁO CÁO XÁC THỰC LỖI & RETEST (BUG VERIFICATION REPORT)
## Ticket: [SURREALDOLLS-15539](https://issoh.backlog.com/view/SURREALDOLLS-15539) - Màn hình: `AK203 / AK303`
### Môi trường xác thực: `STG` (`api-admin-stg a3841e5`) | Ngày kiểm tra: 14/12/2026

---

## 1. TỔNG QUAN & KẾT LUẬN
- **Mã Ticket:** `[SURREALDOLLS-15539]` — `[AK203][AK303][BE][CR] - Không cho xoá background (illustration / mini garden) đang được set làm item gacha, trả lỗi MSG272`
- **Trạng thái Backlog:** `Need Verify (STG)`
- **Kết luận:** <span style="color:green; font-weight:bold;">VERIFIED PASS 100%</span>
- **Đề xuất hành động:** Chuyển trạng thái sang **`完了 / Resolved`** (Tester cập nhật thủ công trên Backlog).
- **Actual Time:** `0.25h`

## 2. ĐỐI SOÁT CHI TIẾT (STG LIVE API & DB)

| STT | Tiêu chí kiểm thử | Kết quả kỳ vọng | Kết quả thực tế trên STG | Đánh giá |
| :-: | :--- | :--- | :--- | :-: |
| **1** | Xoá Illustration BG đang là item gacha (`id=12`, `gacha_item_id=3`) | HTTP `400` + `MSG272`, không xoá BG/item | `DELETE /api/v1/background/background-illustrations/12/` → HTTP `400`: `{"detail":"ガチャアイテムとして設定されているため、削除できません。"}` (`x-request-id: 54f10dbe-e3ac-468d-9729-77bbf805356b`) | **PASS** |
| **2** | Xoá Mini Garden BG đang là item gacha (`id=12`, `gacha_item_id=3`) | HTTP `400` + `MSG272`, không xoá BG/item | `DELETE /api/v1/background/background-mini-garden/12/` → HTTP `400`: `{"detail":"ガチャアイテムとして設定されているため、削除できません。"}` | **PASS** |
| **3** | Xoá Default Illustration BG (`id=1`) | Giữ nguyên HTTP `400` + `MSG140` | `DELETE /api/v1/background/background-illustrations/1/` → HTTP `400`: `{"detail":"デフォルトの背景は削除できません。"}` | **PASS** |
| **4** | Đối soát DB STG (`surreal-db-stg`) | `is_deleted=false` cho cả BG và gacha item | Cả `background_illustrations.id=12`, `background_mini_gardens.id=12` và 2 `gacha_item_id=3` đều `is_deleted=false` | **PASS** |

- **Bằng chứng API & DB (cả AK203 & AK303):** ![evidence_AK203_SURREALDOLLS-15539_STG_PASS_20261214.png](../../evidence/AK203/evidence_AK203_SURREALDOLLS-15539_STG_PASS_20261214.png)
- **Bằng chứng UI AK201/AK203 (STG `イラスト背景一覧` — ID=12 hiện toast MSG272):** ![evidence_AK203_SURREALDOLLS-15539_STG_UI_PASS_20261214.png](../../evidence/AK203/evidence_AK203_SURREALDOLLS-15539_STG_UI_PASS_20261214.png)
- **Bằng chứng UI AK301/AK303 (STG `箱庭背景一覧` — ID=12 hiện toast MSG272):** ![evidence_AK303_SURREALDOLLS-15539_STG_UI_PASS_20261214.png](../../evidence/AK303/evidence_AK303_SURREALDOLLS-15539_STG_UI_PASS_20261214.png)

## 3. MẪU COMMENT CHO BACKLOG
```markdown
【Retest Result】: PASS (STG — build api-admin-stg a3841e5)
• Trạng thái đề xuất: 完了
• Nội dung kiểm tra trên STG (Master admin@admin.com):
  1. DELETE /api/v1/background/background-illustrations/12/ (đang gắn gacha_item_id=3) → HTTP 400 MSG272 「ガチャアイテムとして設定されているため、削除できません。」.
  2. DELETE /api/v1/background/background-mini-garden/12/ (đang gắn gacha_item_id=3) → HTTP 400 MSG272 「ガチャアイテムとして設定されているため、削除できません。」.
  3. DELETE /api/v1/background/background-illustrations/1/ (default) → HTTP 400 MSG140 「デフォルトの背景は削除できません。」 (không ảnh hưởng).
  4. Đối soát DB STG: cả 2 background và 2 gacha item vẫn nguyên vẹn (is_deleted=false).
• Bằng chứng: Đính kèm ảnh API & DB live verification có viền highlight.
```
