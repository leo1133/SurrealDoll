# BÁO CÁO XÁC THỰC LỖI & RETEST (BUG VERIFICATION REPORT)
## Ticket: [SURREALDOLLS-15401](https://issoh.backlog.com/view/SURREALDOLLS-15401) - Màn hình: `AS300`
### Môi trường xác thực: `DEV` | Ngày kiểm tra: 14/12/2026
### Áp dụng: Quy chuẩn Trụ cột 6 (`Universal_Rules/06_bug_reporting_rule.md`) & Master Policy (`GEMINI.md`)

---

## 1. TỔNG QUAN TÌNH TRẠNG & KẾT LUẬN RETEST

- **Mã Ticket:** `[SURREALDOLLS-15401]` — `[AS300][FE][CR] - 交換レート: thêm dòng ファミリア売上報酬分配率 70% (chỉ hiển thị)`
- **Màn hình liên quan:** `AS300` (交換レート - `https://admin-dev.surrealdolls.com/exchange-rate`)
- **Trạng thái Backlog hiện tại:** `Need Verify (Dev)`
- **Môi trường kiểm tra:** `DEV` (Master Admin `admin@admin.com` tại `https://admin-dev.surrealdolls.com/exchange-rate`)
- **Kết luận thẩm định:** <span style="color:green; font-weight:bold;">VERIFIED PASS 100% (FIXED)</span>
- **Đề xuất hành động:** Chuyển trạng thái ticket sang **`WaitBuid(STG)-PM`** giao **anh Đức** *(cần lên STG: Admin FE #1940, cùng Admin BE #2703 của SURREALDOLLS-15400 — Tester cập nhật thủ công trên Backlog)*.
- **Actual Time:** `0.25h` (15 phút retest live UI + đối soát DOM/Console + chụp bằng chứng highlight 3px)

---

## 2. KẾT QUẢ ĐỐI SOÁT CHI TIẾT TRÊN MÔI TRƯỜNG RETEST (DEV)

| STT | Tiêu chí kiểm thử | Kết quả kỳ vọng (Expected) | Kết quả thực tế trên live (Actual) | Đánh giá | Bằng chứng (Evidence) |
| :-: | :--- | :--- | :--- | :-: | :--- |
| **1** | **Số lượng & thứ tự dòng trong card `GOLD 交換レート`** | Có đủ 4 dòng; dòng 4 nằm ngay dưới dòng 3 (`交換レート G → 円`) | Hiển thị đủ 4 dòng theo đúng thứ tự: (1) `交換レート P/GP → G`, (2) `交換レート G → P`, (3) `交換レート G → 円`, (4) `ファミリア売上報酬分配率` | **PASS** | [evidence_AS300_SURREALDOLLS-15401_DEV_PASS_20261214.png](../../evidence/AS300/evidence_AS300_SURREALDOLLS-15401_DEV_PASS_20261214.png) |
| **2** | **Nhãn, giá trị & mô tả dòng 4** | Nhãn: `ファミリア売上報酬分配率` \| Giá trị: `70%` (từ `exchange_type=3` = `0.7`) \| Mô tả: `ファミリア売上のうちライバー報酬とする割合（固定）` | Hiển thị chính xác 100%: nhãn `ファミリア売上報酬分配率`, giá trị `70%`, mô tả `ファミリア売上のうちライバー報酬とする割合（固定）` | **PASS** | [evidence_AS300_SURREALDOLLS-15401_DEV_PASS_20261214.png](../../evidence/AS300/evidence_AS300_SURREALDOLLS-15401_DEV_PASS_20261214.png) |
| **3** | **Chế độ chỉ hiển thị (Read-Only)** | Không có ô nhập liệu (`input`), không có nút `保存` | Badge `閲覧のみ`, DOM xác nhận `inputCount = 0`, `hasSaveButton = false` | **PASS** | [evidence_AS300_SURREALDOLLS-15401_DEV_PASS_20261214.png](../../evidence/AS300/evidence_AS300_SURREALDOLLS-15401_DEV_PASS_20261214.png) |
| **4** | **Không tách `日本 / 日本外` & không lỗi Console** | Không tách `日本 / 日本外`, tải trang không phát sinh lỗi Console | DOM xác nhận `hasJapanSplit = false`; Console errors = `0` | **PASS** | [evidence_AS300_SURREALDOLLS-15401_DEV_PASS_20261214.png](../../evidence/AS300/evidence_AS300_SURREALDOLLS-15401_DEV_PASS_20261214.png) |

---

## 3. DỮ LIỆU ĐỐI SOÁT KỸ THUẬT (DOM & CONSOLE)

- **URL kiểm tra:** `https://admin-dev.surrealdolls.com/exchange-rate`
- **DOM Audit:**
  - `inputCount`: `0`
  - `hasSaveButton`: `false`
  - `hasJapanSplit`: `false`
  - `hasFamiliaRow`: `true` (`ファミリア売上報酬分配率`)
  - `has70Percent`: `true` (`70%`)
  - `hasDescription`: `true` (`ファミリア売上のうちライバー報酬とする割合（固定）`)
- **Console Errors (on page load):** `0`

### Ảnh bằng chứng với Viền Highlight 3px:
- ![evidence_AS300_SURREALDOLLS-15401_DEV_PASS_20261214.png](../../evidence/AS300/evidence_AS300_SURREALDOLLS-15401_DEV_PASS_20261214.png)

---

## 4. MẪU COMMENT CHUẨN SẴN SÀNG CHO BACKLOG

```markdown
【Retest Result】: PASS (DEV)
• Trạng thái đề xuất: WaitBuid(STG)-PM (giao anh Đức — cần lên STG: Admin FE #1940, cùng Admin BE #2703 của SURREALDOLLS-15400)
• Nội dung kiểm tra trên DEV (master admin-dev → 交換レート → card GOLD 交換レート):
  - Hiển thị đủ 4 dòng; dòng 4 nằm dưới 「交換レート G → 円」.
  - Nhãn: 「ファミリア売上報酬分配率」 | Giá trị: 「70%」 | Mô tả: 「ファミリア売上のうちライバー報酬とする割合（固定）」.
  - Chỉ hiển thị (閲覧のみ): không có ô nhập liệu, không có nút 保存, không tách 日本 / 日本外, không lỗi console.
• Bằng chứng xác thực: Đính kèm ảnh chụp màn hình live có viền highlight.
```

> ⚠️ **LƯU Ý BẢO MẬT:** Agent TUYỆT ĐỐI không tự ý đổi trạng thái trên Backlog. Người dùng vui lòng copy mẫu comment trên và cập nhật trạng thái thủ công trên Backlog.
