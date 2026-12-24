# Báo cáo Verify Bug — SURREALDOLLS-12569 (`AE700`)

## 1. Thông tin chung
- **Ticket:** [SURREALDOLLS-12569](https://issoh.backlog.com/view/SURREALDOLLS-12569) — `[Draft] [AMFE] [AFSEC-11] Màn eKYC hiển thị đầy đủ số 免許証 / 在留カード, 住所, 生年月日 không che; có nút copy từng trường; không có vết ai đã xem (cần BE plan: 13319)`
- **Trạng thái trên Backlog:** `Need Verify (Dev)` | **Milestone:** `0912 (T4) - Release`
- **Màn hình:** `AE700` — User Details - eKYC & OCR (`利用者詳細 - 認証`)
- **Môi trường kiểm thử:** **DEV** (`https://admin-dev.surrealdolls.com`) + DB Read-Only `surreal-db-dev` (`localhost:15432`)
- **Ngày verify:** `09/12/2026`
- **Kết quả tổng thể (FE Scope — Milestone 0912):** **PASS (5/5 AC)**
- **Lưu ý BE phụ thuộc ([SURREALDOLLS-13319](https://issoh.backlog.com/view/SURREALDOLLS-13319)):** Đang ở trạng thái `Open` (Milestone `1612 (T4) - Release`, chưa implement/deploy). Phần server-side masking `card_info` và audit log xem eKYC sẽ được verify riêng khi `13319` hoàn thành.

---

## 2. Dữ liệu kiểm thử (DEV DB Read-Only)
- **User chính:** `user_id = 409` (`driver_license` OCR data trong bảng `user_ekyc`, `id = 297`):
  - `full_name`: `I燿 C巡G一O硴只冶江R恒P稟彗児と糖CO品走品梁県品M`
  - `birth_day`: `1987-02-18` (hiển thị UI: `1987/02/18`)
  - `address`: `w器上""懸親`
  - `id` (`免許証番号`): `0010018010103801470088`
  - `expire_date`: `2029-3-18` (hiển thị UI: `2029/03/18`)
- **User phụ (test chuyển user auto-reset):** `user_id = 410`
- **Tài khoản test:**
  - `マスター`: `admin@admin.com`
  - `管理者` (kiểm tra RBAC): `adm001` (`ngadtp+adm001@mumesoft.vn`)
- *Ghi chú coverage loại giấy tờ:* Hiện tại trên DB DEV (`user_ekyc`) chỉ có dữ liệu `driver_license` (`user_id = 409`, `410`), chưa có bản ghi `my_number_card` hoặc `residence_card`.

---

## 3. Bảng đối soát kết quả Verify (Theo Spec AE700 `I47:I51` chốt ngày 08/12/2026)

| # | Tiêu chí kiểm thử (AC) | Kết quả thực tế trên DEV | Kết luận |
| :---: | :--- | :--- | :---: |
| **AC1** | **Che mặc định (Default Masking):**<br>- `生年月日`, `住所`: full mask `••••••••` (8 ký tự)<br>- `免許証番号`: hiện 3 số cuối<br>- `氏名`: không che | Trên `https://admin-dev.surrealdolls.com/users/409?tab=ekyc`:<br>- `氏名`: `I燿 C巡G一O硴只冶江R恒P稟彗児と糖CO品走品梁県品M` (không che)<br>- `生年月日`: `••••••••` (8 ký tự)<br>- `住所`: `••••••••` (8 ký tự)<br>- `免許証番号`: `•••••••••••••••••••088` (hiện 3 số cuối `088`)<br>- Đủ 3 nút icon mắt `[data-slot="ekyc-reveal-button"]` (`生年月日を表示`, `住所を表示`, `免許証番号を表示`) | **PASS** |
| **AC2** | **Nút icon mắt Xem / Ẩn (Reveal/Hide Toggle):**<br>- Click mở mắt $\rightarrow$ hiện giá trị gốc<br>- Click lần nữa $\rightarrow$ ẩn lại | - Click mở mắt cả 3 trường $\rightarrow$ hiển thị đúng: `1987/02/18`, `w器上""懸親`, `0010018010103801470088` (aria-label đổi sang `...を隠す`)<br>- Click ẩn lại `免許証番号` $\rightarrow$ quay về `•••••••••••••••••••088` | **PASS** |
| **AC3** | **Nút `コピー` khi đang che (Không gọi thêm API):**<br>- Giữ nút `コピー`, bấm copy khi đang che phải copy ra giá trị gốc đầy đủ và **không** gọi API | - Số network request trước & sau khi bấm `コピー` cả 3 trường đang che: `50` $\rightarrow$ `50` (**0 API call phát sinh**)<br>- Giá trị trong clipboard:<br>&nbsp;&nbsp;• `免許証番号`: `0010018010103801470088`<br>&nbsp;&nbsp;• `生年月日`: `1987/02/18`<br>&nbsp;&nbsp;• `住所`: `w器上""懸親` | **PASS** |
| **AC4** | **Tự động reset về trạng thái che khi đổi User:**<br>- Đang mở mắt ở user 409 $\rightarrow$ chuyển sang user 410 rồi quay lại 409 | - Khi điều hướng SPA sang `410` rồi quay lại `409?tab=ekyc`: cả 3 trường (`生年月日`, `住所`, `免許証番号`) tự động reset về trạng thái che mặc định | **PASS** |
| **AC5** | **Phân quyền RBAC (`認証` chỉ cho `マスター`):**<br>- Đăng nhập `adm001` (`管理者`) không thấy tab `認証` và không vào được bằng URL trực tiếp | - Đăng nhập `adm001` mở `users/409`: chỉ hiển thị 5 tab (`詳細`, `所持アイテム`, `利用履歴`, `課金情報`, `決済情報`), **ẩn hoàn toàn tab `認証`**<br>- Truy cập trực tiếp `users/409?tab=ekyc`: tự fallback về tab `詳細`, không render dữ liệu eKYC/OCR và không gọi API eKYC | **PASS** |

---

## 4. Bằng chứng trực quan (Evidence — Highlight 3px `#16a34a`)
1. **Trạng thái che mặc định (`AE700` — User `409`):** [evidence_AE700_12569_DEV_masked_20261209.png](file:///home/nga/Documents/SurrealDoll/evidence/AE700/evidence_AE700_12569_DEV_masked_20261209.png)
2. **Trạng thái sau khi bấm icon mắt hiển thị (`AE700` — User `409`):** [evidence_AE700_12569_DEV_revealed_20261209.png](file:///home/nga/Documents/SurrealDoll/evidence/AE700/evidence_AE700_12569_DEV_revealed_20261209.png)
3. **Kiểm tra phân quyền RBAC (`adm001` — ẩn tab `認証`):** [evidence_AE700_12569_DEV_rbac_20261209.png](file:///home/nga/Documents/SurrealDoll/evidence/AE700/evidence_AE700_12569_DEV_rbac_20261209.png)

---

## 5. Đề xuất trạng thái & Mẫu comment Backlog
- **Đề xuất trạng thái:** **Verified on DEV (PASS)** — Đủ điều kiện merge sang nhánh release / chuyển `Need Verify (STG)` (hoặc `Resolved` theo quy trình team). *(Không tự ý đổi trạng thái trên Backlog theo quy định).*
- **Mẫu comment copy lên Backlog:**

```text
[Verify DEV - PASS] Đã kiểm tra SURREALDOLLS-12569 trên môi trường DEV (https://admin-dev.surrealdolls.com, màn AE700, User ID: 409 & 410) theo spec chốt ngày 08/12:

1. Che mặc định (Default Masking): PASS
   - 氏名: hiển thị đầy đủ (không che).
   - 生年月日, 住所: che mặc định 8 ký tự (••••••••).
   - 免許証番号: che và hiển thị 3 số cuối (•••••••••••••••••••088).
2. Icon mắt Xem/Ẩn: PASS — toggle hiển thị đúng giá trị gốc (1987/02/18, w器上""懸親, 0010018010103801470088) và ẩn lại được.
3. Nút コピー khi đang che: PASS — copy ra đúng giá trị gốc đầy đủ vào clipboard, không phát sinh thêm API call (0 request).
4. Auto-reset khi chuyển User: PASS — chuyển từ User 409 sang 410 rồi quay lại 409, toàn bộ trường tự reset về trạng thái che.
5. Phân quyền RBAC (adm001 - 管理者): PASS — ẩn tab 認証; truy cập trực tiếp /users/409?tab=ekyc tự fallback về tab 詳細, không lộ dữ liệu/API eKYC.

*Lưu ý:*
- DB DEV hiện chỉ có dữ liệu mẫu loại 免許証 (chưa có 在留カード / マイナンバーカード).
- Phần BE server-side masking & audit log thuộc SURREALDOLLS-13319 (hiện đang Open, Milestone 1612) sẽ được verify riêng khi BE deploy.
```
