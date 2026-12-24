# Báo Cáo Xác Thực (STG Verify Report) — SURREALDOLLS-15679

## 1. Thông tin chung
- **Ticket:** [SURREALDOLLS-15679](https://issoh.backlog.com/view/SURREALDOLLS-15679)
- **Tiêu đề:** `[BD400][BE] - Bổ sung API mở che thông tin tài khoản ngân hàng cho Agency`
- **Màn hình / API:** `BD400` (`ライバー詳細 > 決済情報`) · `POST /api/v1/my-agency/users/{user_id}/payment-info/reveal`
- **Môi trường Verify:** **STG** (`https://admin-stg.surrealdolls.com/sign-in/agency`, API `https://api-admin-stg.surrealdolls.com`)
- **Tài khoản thực thi:** `agency123` (STG Agency) · đối chứng hồi quy bằng `admin@admin.com` (STG Admin)
- **Thời gian Verify:** `2026-12-10 10:50 – 10:54 (GMT+7)`
- **Kết quả tổng thể:** **PASS** ✅
- **Đề xuất trạng thái Backlog:** **PASS → Giao lại `Mume_ウエン` / Resolved (Closed)** *(Agent không tự đổi trạng thái trên Backlog)*

---

## 2. Bảng đối soát kết quả kiểm thử (STG)

### 2.1. Kiểm thử E2E trên UI STG Agency (`BD400`, Liver `137` — `Leo Leo`, `所属済み`)
| STT | Kịch bản kiểm thử | Kết quả mong đợi | Kết quả thực tế (STG) | Trạng thái |
| :-: | :--- | :--- | :--- | :-: |
| 1 | Trạng thái mặc định khi mở tab `決済情報` | Item 7–9 hiển thị dạng đã che (`●●●●084`, `ﾊ●●`, `ng●●●●●●●●@g●●●●.com`), có nút `👁` | Hiển thị đúng dạng đã che; nút `👁` có mặt ở `口座番号` & `口座名義（カナ）`; `認証メール送信先` không hiện nút `👁` (do TK đang ở `status=4 PENDING_CHANGE`) | **PASS** |
| 2 | Bấm `👁` tại **口座番号** | Gọi `POST /api/v1/my-agency/users/137/payment-info/reveal` → `200`, header `Cache-Control: no-store, private`, hiển thị `1258084` | HTTP `200`, `cache-control: no-store, private`, `pragma: no-cache`, UI hiển thị `1258084` | **PASS** |
| 3 | Bấm `👁` tại **口座名義（カナ）** | Gọi `POST .../reveal` → `200`, header `no-store`, hiển thị `ﾊﾊﾞ` | HTTP `200`, `cache-control: no-store, private`, UI hiển thị `ﾊﾊﾞ` | **PASS** |
| 4 | Bấm đóng `👁` (`口座番号を隠す`) | Che lại thành `●●●●084` | UI lập tức che lại thành `●●●●084` (không gọi thừa API) | **PASS** |

### 2.2. Kiểm thử trực tiếp API STG (`POST /api/v1/my-agency/users/{user_id}/payment-info/reveal`)
| STT | Case kiểm thử | Request / Điều kiện | Expected | Actual (STG Live) | Trạng thái |
| :-: | :--- | :--- | :---: | :--- | :-: |
| 1 | Reveal `account_number` | `user_id=137`, `registered_at=2026-11-27T09:15:32.466586Z` | `200` + `no-store` | `200`, `Cache-Control: no-store, private`, `Pragma: no-cache`, `{"field":"account_number","value":"1258084"}` | **PASS** |
| 2 | Reveal `account_holder_name` | `user_id=137`, `registered_at=2026-11-27T09:15:32.466586Z` | `200` + `no-store` | `200`, `Cache-Control: no-store, private`, `Pragma: no-cache`, `{"field":"account_holder_name","value":"ﾊﾊﾞ"}` | **PASS** |
| 3 | Reveal `verification_email` (TK `PENDING_CHANGE`) | `user_id=137` (`status=4`) | `200`, `value: null` | `200`, `Cache-Control: no-store, private`, `{"field":"verification_email","value":null}` | **PASS** |
| 4 | Không có token | No `Authorization` header | `401` | `401` (`認証されていないアクセスです。再度ログインしてください。`) | **PASS** |
| 5 | Token Master Admin gọi API Agency | Bearer Admin token | `403` | `403` (`この操作を行う権限がありません。`) | **PASS** |
| 6 | Liver ngoài phạm vi Agency (IDOR) | `user_id=1` bằng token `agency123` | `403 MSG254` | `403` (`このライバーを閲覧する権限がありません。`) | **PASS** |
| 7 | Liver thuộc Agency chưa có TK xác thực | `user_id=134` (`status=0 未登録`) | `404` | `404` (`リクエストされたリソースが見つかりません。`) | **PASS** |
| 8 | `registered_at` lệch phiên bản TK hiện tại | `registered_at=2020-01-01T00:00:00+00:00` | `409` | `409` (`PAYMENT_ACCOUNT_CHANGED`) | **PASS** |
| 9 | `field` không hợp lệ | `field="invalid_field"` | `422` | `422` (enum validation: `account_number`, `account_holder_name`, `verification_email`) | **PASS** |
| 10 | `registered_at` thiếu timezone (naive) | `registered_at="2026-11-27T09:15:32"` | `422` | `422` (`timezone_aware`: `Input should have timezone info`) | **PASS** |
| 11 | Hồi quy 2 API GET Agency | `GET .../payment-info` & `.../payment-info/histories` | `200`, dữ liệu vẫn che | `200`, trả đầy đủ `●●●●084`, `ﾊ●●`, lịch sử che hoàn toàn | **PASS** |
| 12 | Hồi quy AE600 Admin reveal | `POST /api/v1/user/137/payment-info/reveal` (Admin token) | `200` | `200`, `Cache-Control: no-store, private`, `{"field":"account_number","value":"1258084"}` | **PASS** |

---

## 3. Bằng chứng trực quan (Evidence)
- **Trạng thái ban đầu (Masked):**
  [evidence_BD400_SURREALDOLLS-15679_MASKED_STG_PASS_20261210.png](../../evidence/BD400/evidence_BD400_SURREALDOLLS-15679_MASKED_STG_PASS_20261210.png)
- **Trạng thái sau khi bấm mở che `👁` (Revealed):**
  [evidence_BD400_SURREALDOLLS-15679_REVEALED_STG_PASS_20261210.png](../../evidence/BD400/evidence_BD400_SURREALDOLLS-15679_REVEALED_STG_PASS_20261210.png)

---

## 4. Mẫu Comment cho Backlog (Sẵn sàng copy)
```text
@Mume_ウエン Em đã verify E2E + API trên môi trường STG (admin-stg.surrealdolls.com / api-admin-stg.surrealdolls.com) → PASS ạ:

1. E2E trên UI STG Agency (tài khoản agency123, màn BD400 tab 決済情報 của liver Leo Leo / user_id=137):
   - Ban đầu hiển thị dạng đã che (●●●●084, ﾊ●●, ng●●●●●●●●@g●●●●.com).
   - Bấm nút 👁 ở 口座番号 & 口座名義（カナ） → gọi POST /api/v1/my-agency/users/137/payment-info/reveal trả HTTP 200, header Cache-Control: no-store, private & Pragma: no-cache, hiển thị đúng giá trị 1258084 và ﾊﾊﾞ (khớp AE600 Admin).
   - Bấm đóng 👁 → che lại ngay thành ●●●●084.
   - Trường verification_email trả value: null khi TK ở trạng thái PENDING_CHANGE (status=4), đúng spec.

2. Kiểm tra phân quyền, biên lỗi & hồi quy API STG:
   - Không có token → 401.
   - Token Admin gọi API Agency → 403.
   - Liver ngoài Agency (user_id=1) → 403 MSG254 (このライバーを閲覧する権限がありません。).
   - Liver chưa có TK ngân hàng (user_id=134) → 404.
   - registered_at lệch phiên bản → 409 PAYMENT_ACCOUNT_CHANGED.
   - field không hợp lệ / registered_at thiếu timezone → 422.
   - Hồi quy GET /payment-info, GET /payment-info/histories (vẫn che) và AE600 Admin reveal (/user/137/payment-info/reveal → 200): PASS.
```
