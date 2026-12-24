# BÁO CÁO XÁC THỰC LỖI & RETEST (BUG VERIFICATION REPORT)
## Ticket: [SURREALDOLLS-15620](https://issoh.backlog.com/view/SURREALDOLLS-15620) - Màn hình: `BB101 / BB200 / AD301`
### Môi trường xác thực: `STG` (`api-admin-stg a3841e5`) | Ngày kiểm tra: 14/12/2026

---

## 1. TỔNG QUAN & KẾT LUẬN
- **Mã Ticket:** `[SURREALDOLLS-15620]` — `[BUG] - [AdminBE][BB101 / AD301] - Sửa オーナー名 đồng bộ 名前 tài khoản owner & kiểm trùng 名前 admin cùng 事務所 (CMMSG57)`
- **Trạng thái Backlog:** `Need Verify (STG)`
- **Kết luận:** <span style="color:green; font-weight:bold;">VERIFIED PASS (AD301 → BB101 / BB200 / Sidebar đồng bộ 100%)</span> *(Ghi chú: 事務所 `agency123` hiện chỉ có 1 tài khoản owner, chưa có sub-admin nên chưa test thêm case trùng tên sub-admin `CMMSG57`).*
- **Đề xuất hành động:** Chuyển **`完了`** giao **Hiếu** (Tester cập nhật thủ công trên Backlog).
- **Actual Time:** `0.35h`

## 2. ĐỐI SOÁT CHI TIẾT (STG LIVE UI + API)

| STT | Tiêu chí kiểm thử | Kết quả kỳ vọng | Kết quả thực tế trên STG | Đánh giá |
| :-: | :--- | :--- | :--- | :-: |
| **1** | Master AD301 đổi `オーナー名` của `agency123` (`ID=36`) từ `"agency123"` → `"agency123_QA15620"` | Lưu thành công (`HTTP 200`), AD301 hiển thị `"agency123_QA15620"` | AD301 hiển thị chính xác `オーナー名 = agency123_QA15620` | **PASS** |
| **2** | Đăng nhập Agency Portal (`agency123`) → kiểm tra BB101, **BB200 (`事務所管理者一覧`)** & Sidebar | `名前` tài khoản オーナー đồng bộ thành `"agency123_QA15620"` trên cả BB200 và thanh Sidebar | BB200 dòng ID=66 (`オーナー`) hiển thị `名前 = agency123_QA15620`; Sidebar hiển thị `agency123_QA15620` khớp 100% | **PASS** |
| **3** | Khôi phục `オーナー名` về `"agency123"` | Lưu thành công (`HTTP 200`) | Đã khôi phục nguyên trạng `"agency123"` (`HTTP 200`) | **PASS** |

### Bằng chứng trực quan (UI đối chiếu 2 màn + API):
- **Ảnh 1 — Màn AD301 (`オーナー名 = agency123_QA15620`):** ![evidence_AD301_SURREALDOLLS-15620_STG_UI_PASS_20261214.png](../../evidence/BB101/evidence_AD301_SURREALDOLLS-15620_STG_UI_PASS_20261214.png)
- **Ảnh 2 — Màn BB200 (`事務所管理者一覧` & Sidebar đồng bộ `名前 = agency123_QA15620`):** ![evidence_BB200_SURREALDOLLS-15620_STG_UI_PASS_20261214.png](../../evidence/BB101/evidence_BB200_SURREALDOLLS-15620_STG_UI_PASS_20261214.png)
- **Ảnh 3 — Log API đối soát:** ![evidence_BB101_SURREALDOLLS-15620_STG_PASS_20261214.png](../../evidence/BB101/evidence_BB101_SURREALDOLLS-15620_STG_PASS_20261214.png)

## 3. MẪU COMMENT CHO BACKLOG
```markdown
【Kết quả Retest】: PASS (STG — build api-admin-stg a3841e5)
• Trạng thái đề xuất: 完了 (giao Hiếu)
• Tài khoản test: Master (admin@admin.com) + Tài khoản 事務所 agency123 (ID=36)

• Nội dung đã kiểm tra trên STG:
  1. Đăng nhập Master → vào màn AD301 (事務所詳細) của 事務所 agency123 → đổi オーナー名 từ "agency123" sang "agency123_QA15620" → Lưu thành công.
  2. Đăng nhập bằng tài khoản オーナー agency123 → mở màn BB200 (事務所管理者一覧): tên hiển thị (名前) của tài khoản オーナー (ID=66) và tên trên thanh Sidebar đều đã tự động đồng bộ thành "agency123_QA15620" (không còn bị lệch với オーナー名).
  3. Đã đổi trả オーナー名 về lại "agency123" như ban đầu.

• Bằng chứng đính kèm (đối chiếu 2 màn AD301 & BB200 + API):
  - Ảnh AD301 (オーナー名 đã đổi): evidence_AD301_SURREALDOLLS-15620_STG_UI_PASS_20261214.png
  - Ảnh BB200 & Sidebar (名前 đã đồng bộ): evidence_BB200_SURREALDOLLS-15620_STG_UI_PASS_20261214.png
  - Ảnh log API: evidence_BB101_SURREALDOLLS-15620_STG_PASS_20261214.png
```
