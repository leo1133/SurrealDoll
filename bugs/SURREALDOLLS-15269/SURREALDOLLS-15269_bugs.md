# Báo Cáo Xác Thực (STG Verify Report) — SURREALDOLLS-15269

## 1. Thông tin chung
- **Ticket:** [SURREALDOLLS-15269](https://issoh.backlog.com/view/SURREALDOLLS-15269)
- **Tiêu đề:** `[BUG] - [BB200/BB300] - Lỗi trùng (MSG72 / MSG14 / CMMSG57) hiện bằng toast, không hiện dưới ô (1h)`
- **Màn hình:** `BB200` (`事務所管理者新規登録`) & `BB300` (`事務所管理者詳細`)
- **Môi trường Verify:** **STG Agency Portal** (`https://admin-stg.surrealdolls.com/sign-in/agency`)
- **Tài khoản thực thi:** Owner `qa15536` (事務所 test ID `42` — `QA Verify 15536`) · đối chứng với sub-admin `subadmin15508` (ID `127`)
- **Thời gian Verify:** `2026-12-10 13:37 – 13:41 (GMT+7)`
- **Kết quả tổng thể:** **PASS** ✅
- **Đề xuất trạng thái Backlog:** **完了 / Closed**, giao lại **`Mume_ハイ（フロントエンド）`** *(theo hướng dẫn comment #26; Agent không tự đổi trạng thái trên Backlog)*

---

## 2. Bảng đối soát kết quả kiểm thử (STG)

### 2.1. Màn hình BB200 (`事務所管理者新規登録` — `POST /api/v1/my-agency/admins/`)
| STT | Trường trùng | Input test | Kết quả thực tế (STG) | Toast | Trạng thái |
| :-: | :--- | :--- | :--- | :-: | :-: |
| 1 | `事務所管理者ID` (`login_id`) | `subadmin15508` | HTTP `422` → lỗi **`この管理者IDは登録済みです。`** + viền đỏ ngay dưới ô ID | Không có | **PASS** ✅ |
| 2 | `名前` (`display_name`) | `QA SubAdmin 15508` | HTTP `422` → lỗi **`名前は既に存在しています。`** + viền đỏ ngay dưới ô 名前 | Không có | **PASS** ✅ |
| 3 | `メールアドレス` (`email`) | `37needstorage@gmail.com` | HTTP `422` → lỗi **`このメールアドレスは登録済みです。`** + viền đỏ ngay dưới ô email | Không có | **PASS** ✅ |
| 4 | Trùng đồng thời cả 3 trường | Cả 3 giá trị trên | HTTP `422` → hiển thị đồng thời cả 3 lỗi inline dưới 3 ô tương ứng + viền đỏ | Không có | **PASS** ✅ |

### 2.2. Màn hình BB300 (`事務所管理者詳細` — `PATCH /api/v1/my-agency/admins/127`)
| STT | Trường trùng | Input test | Kết quả thực tế (STG) | Toast | Trạng thái |
| :-: | :--- | :--- | :--- | :-: | :-: |
| 1 | `事務所管理者ID` (`login_id`) | `qa15536` | HTTP `422` → lỗi **`この管理者IDは登録済みです。`** + viền đỏ ngay dưới ô ID | Không có | **PASS** ✅ |
| 2 | `名前` (`display_name`) | `QA Owner` | HTTP `422` → lỗi **`名前は既に存在しています。`** + viền đỏ ngay dưới ô 名前 | Không có | **PASS** ✅ |
| 3 | `メールアドレス` (`email`) | `admin@admin.com` | HTTP `422` → lỗi **`このメールアドレスは登録済みです。`** + viền đỏ ngay dưới ô email | Không có | **PASS** ✅ |

*(Kiểm tra dọn dẹp: danh sách `事務所管理者一覧` giữ nguyên 2 tài khoản ban đầu, không phát sinh dữ liệu rác.)*

---

## 3. Bằng chứng trực quan (Evidence có highlight 3px)
- **BB200 — Đồng thời 3 lỗi inline (không toast):**
  [evidence_BB200_SURREALDOLLS-15269_ALL3_INLINE_STG_PASS_20261210.png](../../evidence/BB200_BB300/evidence_BB200_SURREALDOLLS-15269_ALL3_INLINE_STG_PASS_20261210.png)
- **BB300 — Lỗi trùng inline dưới ô (không toast):**
  [evidence_BB300_SURREALDOLLS-15269_INLINE_STG_PASS_20261210.png](../../evidence/BB200_BB300/evidence_BB300_SURREALDOLLS-15269_INLINE_STG_PASS_20261210.png)

---

## 4. Mẫu Comment cho Backlog (Sẵn sàng copy)
```text
@Mume_ハイ（フロントエンド） cc @Mume_ウエン
Em đã verify E2E trên môi trường STG (https://admin-stg.surrealdolls.com — tài khoản 事務所 test qa15536) → PASS ạ:

1. BB200 (事務所管理者新規登録 — POST /api/v1/my-agency/admins/ trả HTTP 422):
   - Trùng ログインID (subadmin15508): hiện inline 「この管理者IDは登録済みです。」 + viền đỏ dưới ô ID, không hiện toast.
   - Trùng 名前 (QA SubAdmin 15508): hiện inline 「名前は既に存在しています。」 + viền đỏ dưới ô 名前, không hiện toast.
   - Trùng メールアドレス (37needstorage@gmail.com): hiện inline 「このメールアドレスは登録済みです。」 + viền đỏ dưới ô email, không hiện toast.
   - Nhập trùng đồng thời cả 3 trường: hiển thị đồng thời cả 3 lỗi inline dưới từng ô, không hiện toast.

2. BB300 (事務所管理者詳細 — PATCH /api/v1/my-agency/admins/127 trả HTTP 422):
   - Sửa trùng ログインID (qa15536), 名前 (QA Owner), メールアドレス (admin@admin.com): đều hiện đúng lỗi inline + viền đỏ ngay dưới từng ô tương ứng, không hiện toast.
```
