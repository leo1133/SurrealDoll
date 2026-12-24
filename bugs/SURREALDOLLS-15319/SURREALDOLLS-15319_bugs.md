# Báo Cáo Xác Thực (STG Verify Report) — SURREALDOLLS-15319

## 1. Thông tin chung
- **Ticket:** [SURREALDOLLS-15319](https://issoh.backlog.com/view/SURREALDOLLS-15319)
- **Tiêu đề:** `[AD301][FE][CR] - Hiển thị label 「認証待ち：{新メールアドレス}」 khi đổi email chờ xác thực PEM4`
- **Màn hình:** `AD301` (`事務所詳細`, `https://admin-stg.surrealdolls.com/agencies/detail/42`)
- **Môi trường Verify:** **STG** (`admin-stg.surrealdolls.com` / `api-admin-stg.surrealdolls.com`)
- **Tài khoản / Dữ liệu test:** Master Admin `admin@admin.com` · 事務所 test **ID `42`** (`QA Verify 15536`)
- **Thời gian Verify:** `2026-12-10 11:59 – 12:03 (GMT+7)`
- **Trạng thái hiện tại:** **Bước 0, 1, 2 (hiển thị & F5 persist label `認証待ち`) PASS ✅ · Đang chờ link mail PEM4 để hoàn tất Bước 3–4 (xác thực email & label biến mất)**

---

## 2. Bảng đối soát kết quả kiểm thử (STG)

| Bước | Kịch bản kiểm thử | Kết quả thực tế (STG) | Trạng thái |
| :-: | :--- | :--- | :-: |
| 0 (Step 5) | Mở AD301 khi chưa có `pending_email` (`pending_email: null`) | Không hiện label `認証待ち` | **PASS** ✅ |
| 1 | Đổi `メールアドレス` từ `ngaphgg+verify15536@gmail.com` → `ngaphgg+verify15319new@gmail.com` → bấm `保存` | `PATCH /api/v1/agency/42/` → **HTTP 200** (`正常に更新されました。`, không 503 — cờ `AGENCY_OWNER_EMAIL_CHANGE_ENABLED` đã bật trên STG). Ô email giữ email cũ `ngaphgg+verify15536@gmail.com`; dưới ô hiện chính xác **`認証待ち：ngaphgg+verify15319new@gmail.com`** | **PASS** ✅ |
| 2 | F5 (Reload) trang AD301 | `GET /api/v1/agency/42/` trả `pending_email: "ngaphgg+verify15319new@gmail.com"`; label **`認証待ち：ngaphgg+verify15319new@gmail.com`** vẫn hiển thị | **PASS** ✅ |
| 3 | Mở mail PEM4 `「メールアドレス変更のご確認」` → bấm `メールアドレスを認証する` | Đang chờ link xác thực PEM4 từ hộp thư `ngaphgg+verify15319new@gmail.com` | **Chờ link** |
| 4 | F5 lại AD301 sau khi xác thực | Kiểm tra email đổi sang `ngaphgg+verify15319new@gmail.com` và label `認証待ち` biến mất | **Chờ bước 3** |

---

## 3. Bằng chứng trực quan (Evidence có highlight 3px)
- **AD301 hiển thị `認証待ち：ngaphgg+verify15319new@gmail.com` (sau F5):**
  [evidence_AD301_SURREALDOLLS-15319_PENDING_STG_PASS_20261210.png](../../evidence/AD301/evidence_AD301_SURREALDOLLS-15319_PENDING_STG_PASS_20261210.png)
