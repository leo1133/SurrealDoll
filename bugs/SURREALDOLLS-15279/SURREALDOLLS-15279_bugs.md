# Báo Cáo Xác Thực (STG Verify Report) — SURREALDOLLS-15279

## 1. Thông tin chung
- **Ticket:** [SURREALDOLLS-15279](https://issoh.backlog.com/view/SURREALDOLLS-15279)
- **Tiêu đề:** `[BUG] - [BB100] - Tìm bằng từ khoá dài (300 ký tự) hiện lỗi 「データの取得に失敗しました」 và giữ danh sách cũ (0.5h)`
- **Màn hình:** `BB100` (`事務所管理者一覧` — `/agencies/admins`)
- **Trạng thái Backlog tại thời điểm kiểm tra:** `Need Verify (STG)` *(Assignee: `Mume_ガー（テスター）`, Due Date: `2026-12-11`)*
- **Môi trường Verify:** **STG Agency Portal** (`https://admin-stg.surrealdolls.com/sign-in/agency` → `/agencies/admins`)
- **Tài khoản thực thi:** `agency123` (`ngaphgg+agency123@gmail.com`)
- **PR liên quan:** `surreal-app-frontend #1897` (`AGENCY_ADMIN_SEARCH_KEYWORD_MAX_LENGTH = 100`, `maxLength`/`nativeMaxLength`, clamp `.trim().slice(0, 100)`)
- **Thời gian Verify:** `2026-12-11 09:24 – 09:28 (GMT+7)`
- **Actual Time:** `0.1h` (~5 phút)
- **Kết quả tổng thể:** **VERIFIED PASS (STG)** ✅
- **Đề xuất hành động:** Chuyển trạng thái sang **`完了` / `Closed`** (hoặc giao lại `Mume_ウエン` theo hướng dẫn ở comment #17) — *(Agent không tự đổi trạng thái trên Backlog)*

---

## 2. Bảng đối soát kết quả kiểm thử trên môi trường STG

| STT | Hạng mục kiểm thử | Kết quả kỳ vọng (Expected) | Kết quả thực tế trên STG live (Actual) | Đánh giá |
| :-: | :--- | :--- | :--- | :-: |
| **1** | **Bước 1 — Dán chuỗi 300 ký tự vào ô tìm kiếm (`事務所管理者名・ID`)** | Ô input có `maxlength="100"`, chỉ nhận tối đa **100 ký tự** | Thuộc tính HTML `maxlength="100"`. Dán chuỗi `"abcdefghij" × 30` (300 ký tự) → giá trị thực tế trong ô bị giới hạn đúng **100 ký tự** (`"abcdefghij" × 10`). | **PASS** ✅ |
| **2** | **Bước 2 — Bấm `検索` với chuỗi đã cắt 100 ký tự** | API trả `200 OK` (không `422`), không hiện banner lỗi `データの取得に失敗しました`, không giữ danh sách cũ, hiển thị `一致する検索結果はありません。` | • Network: `GET https://api-admin-stg.surrealdolls.com/api/v1/my-agency/admins/?page=1&items_per_page=10&keyword=<100 chars>&sort_order=desc` → **HTTP `200 OK`**.<br>• UI: Không xuất hiện banner lỗi `データの取得に失敗しました` / `前回取得した結果を表示しています`, không giữ dòng cũ, hiển thị sạch **`一致する検索結果はありません。`** và **`全 0 件中 0 件を表示`**. | **PASS** ✅ |
| **3** | **Bước 3 — Regression tìm kiếm từ khóa ngắn thật (`agency`)** | Lọc đúng bản ghi khớp từ khóa như bình thường | Nhập `agency` → `検索`: `GET /api/v1/my-agency/admins/?page=1&items_per_page=10&keyword=agency&sort_order=desc` (**HTTP `200 OK`**), hiển thị đúng dòng ID `66` (`agency123`, `オーナー`, `利用中`) và `全 1 件中 1〜1 件を表示`. | **PASS** ✅ |
| **4** | **Console Errors** | 0 lỗi console trong quá trình thao tác | **0 lỗi console** trên `/agencies/admins`. | **PASS** ✅ |

---

## 3. Bằng chứng trực quan (Evidence có highlight 3px — STG)
- **Bước 1 & 2 (Dán 300 ký tự → giới hạn 100 ký tự & bấm `検索` trả `200 OK` + `一致する検索結果はありません。`):**
  [evidence_BB100_SURREALDOLLS-15279_MAXLEN100_EMPTY_STG_PASS_20261211.png](../../evidence/BB100/evidence_BB100_SURREALDOLLS-15279_MAXLEN100_EMPTY_STG_PASS_20261211.png)
- **Bước 3 (Regression từ khóa ngắn `agency` → lọc đúng bản ghi `agency123`):**
  [evidence_BB100_SURREALDOLLS-15279_SHORT_KEYWORD_STG_PASS_20261211.png](../../evidence/BB100/evidence_BB100_SURREALDOLLS-15279_SHORT_KEYWORD_STG_PASS_20261211.png)

---

## 4. Mẫu Comment cho Backlog (Sẵn sàng copy)
```text
@Mume_ウエン cc @Mume_ハイ（フロントエンド）
Em đã verify trên môi trường STG (https://admin-stg.surrealdolls.com/agencies/admins — tài khoản agency123):

✅ Kết quả: PASS (STG)
1. Bước 1 (Dán chuỗi 300 ký tự vào ô 「事務所管理者名・ID」): PASS — input có maxlength="100", giá trị lưu lại đúng 100 ký tự (abcdefghij × 10).
2. Bước 2 (Bấm 検索): PASS — GET /api/v1/my-agency/admins/?page=1&items_per_page=10&keyword=<100 chars>&sort_order=desc trả HTTP 200 OK; không còn banner lỗi 「データの取得に失敗しました。再読み込みしてください。」, không giữ danh sách cũ, hiển thị đúng 「一致する検索結果はありません。」 (全 0 件中 0 件を表示).
3. Bước 3 (Tìm từ khóa ngắn "agency"): PASS — HTTP 200 OK, lọc đúng bản ghi ID 66 (agency123, 全 1 件中 1〜1 件を表示), 0 lỗi console.

(Đính kèm 2 ảnh bằng chứng có highlight trên STG).
```
