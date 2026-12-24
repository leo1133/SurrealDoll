# BÁO CÁO XÁC THỰC LỖI & RETEST (BUG VERIFICATION REPORT)
## Ticket: [SURREALDOLLS-15626](https://issoh.backlog.com/view/SURREALDOLLS-15626) - Màn hình: `BA100 / BA1001〜1003`
### Môi trường xác thực: `STG` (`api-admin-stg a3841e5`) | Ngày kiểm tra: 14/12/2026

---

## 1. TỔNG QUAN & KẾT LUẬN
- **Mã Ticket:** `[SURREALDOLLS-15626]` — `[BUG] - [AdminBE][BA100/BA1001〜1003] - Rate limit 5 API auth 事務所 đồng bộ theo admin/auth.py (theo phút)`
- **Trạng thái Backlog:** `Need Verify (STG)`
- **Kết luận:** <span style="color:green; font-weight:bold;">VERIFIED PASS 100%</span>
- **Đề xuất hành động:** Chuyển trạng thái sang **`完了`** giao **Hiếu** (Tester cập nhật thủ công trên Backlog).
- **Actual Time:** `0.25h`

## 2. ĐỐI SOÁT CHI TIẾT (STG LIVE API)

| STT | Tiêu chí kiểm thử | Kết quả kỳ vọng | Kết quả thực tế trên STG | Đánh giá |
| :-: | :--- | :--- | :--- | :-: |
| **1** | `POST /api/v1/agency/auth/forgot-password` (6 lần/phút) | 5 lần đầu xử lý bình thường; lần 6 trả HTTP `429` (`5 per 1 minute`) | Lần 1–5: HTTP `200`; Lần 6: HTTP `429` `{"error":"Rate limit exceeded: 5 per 1 minute"}` | **PASS** |
| **2** | `POST /api/v1/agency/auth/login/` (11 lần/phút với ID không tồn tại) | 10 lần đầu trả `401`; lần 11 trả HTTP `429` (`10 per 1 minute`) | Lần 1–10: HTTP `401`; Lần 11: HTTP `429` `{"error":"Rate limit exceeded: 10 per 1 minute"}` | **PASS** |
| **3** | Chờ sang phút sau (~60s) đăng nhập bằng TK `agency123` | Đăng nhập thành công (`HTTP 200`), không còn bị khoá 1 giờ | Sau ~60s gọi `POST /api/v1/agency/auth/login/` với `agency123` → HTTP `200 OK` | **PASS** |

- **Bằng chứng API:** ![evidence_BA100_SURREALDOLLS-15626_STG_PASS_20261214.png](../../evidence/BA100/evidence_BA100_SURREALDOLLS-15626_STG_PASS_20261214.png)
- **Bằng chứng UI (STG BA1001 hiện MSG270 ở lần gửi thứ 6/phút):** ![evidence_BA100_SURREALDOLLS-15626_STG_UI_PASS_20261214.png](../../evidence/BA100/evidence_BA100_SURREALDOLLS-15626_STG_UI_PASS_20261214.png)

## 3. MẪU COMMENT CHO BACKLOG
```markdown
【Retest Result】: PASS (STG — build api-admin-stg a3841e5)
• Trạng thái đề xuất: 完了 (giao Hiếu)
• Tài khoản / dữ liệu test: ID không tồn tại (nonexistent_qa_15626_*) + TK 事務所 agency123
• Kết quả kiểm tra trên STG:
  1. POST /api/v1/agency/auth/forgot-password: lần 1–5 trả HTTP 200; lần 6 trả HTTP 429 ("Rate limit exceeded: 5 per 1 minute").
  2. POST /api/v1/agency/auth/login/ (ID không tồn tại): lần 1–10 trả HTTP 401; lần 11 trả HTTP 429 ("Rate limit exceeded: 10 per 1 minute").
  3. Chờ sang phút sau (~60s): đăng nhập bằng TK agency123 thành công (HTTP 200), không còn bị chặn 1 giờ.
• Bằng chứng: Đính kèm ảnh API live verification có viền highlight.
```
