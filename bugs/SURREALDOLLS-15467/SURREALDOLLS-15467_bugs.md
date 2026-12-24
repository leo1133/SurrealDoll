# Báo Cáo Xác Thực Ticket: SURREALDOLLS-15467

- **Ticket:** [SURREALDOLLS-15467](https://issoh.backlog.com/view/SURREALDOLLS-15467)
- **Tiêu đề:** `[BUG] - [FE Web][G702 Thanh toán GMO] - Quay về từ GMO khi thanh toán lỗi không hiện thông báo (route return bỏ kết quả, không dùng /payment/error)`
- **Màn hình:** Web User `G702` (`/ja/mypage`, `/en/mypage`, `/ja/monthly-plan/2`, `/{locale}/payment/error`)
- **Trạng thái trên Backlog:** `Need Verify (STG)` *(KHÔNG tự ý thay đổi trạng thái trên Backlog)*
- **Môi trường kiểm thử:** STG (`https://stg.surrealdolls.com`) | Build: Web FE `staging` `696bb985f` + `api-stg` `e351cb3` | Thẻ test GMO-PG test mode (`4999000000000012` lỗi G12 / `4111111111111111` hợp lệ)
- **Ngày verify:** `2026-12-15`
- **Kết luận tổng thể:** **PASS (6/6 bước)** — Đề xuất chuyển trạng thái `完了 (Closed)` và giao lại Kim (`Mume_キム（フロント）`).

---

## Bảng Đối Soát 6 Bước Verify STG

| Bước | Nội dung kiểm tra | Kết quả thực tế trên STG | Kết luận | Bằng chứng |
| :---: | :--- | :--- | :---: | :--- |
| **1** | G702 mua Point (`100P` / `¥110`) bằng thẻ test GMO bị từ chối (`4999000000000012` - G12) → bấm `サイトに戻る` | Chuyển hướng sang `https://stg.surrealdolls.com/ja/payment/error?reason=a1&returnTo=%2Fmypage`. Hiển thị đúng message tiếng Nhật: `エラーが発生しました` / `カードのお支払いが承認されませんでした。カード情報をご確認いただくか、別のカードをお試しください。` Không lộ mã lỗi thô (`E01`/`ErrCode`/`ErrInfo`/`42G120000`). Có đủ 2 nút `もう一度試す` và `マイページに戻る`. | **PASS** | `evidence/G702/evidence_G702_SURREALDOLLS-15467_Step1_JP_Error_STG_PASS_20261215.png` |
| **2** | Bấm nút `もう一度試す` trên `/ja/payment/error` | Quay về đúng `https://stg.surrealdolls.com/ja/mypage` (`ポイント購入`). | **PASS** | Tab xác nhận `/ja/mypage` |
| **3** | Monthly Pass (`/ja/monthly-plan/2`, `¥11,000`) bằng thẻ lỗi `4999000000000012` → bấm `サイトに戻る` | Chuyển hướng sang `https://stg.surrealdolls.com/ja/payment/error?reason=a1&returnTo=%2Fmonthly-plan%2F2`. Hiển thị đúng message lỗi tiếng Nhật, không lộ mã lỗi thô, `returnTo` giữ đúng `/monthly-plan/2`. | **PASS** | `evidence/G702/evidence_G702_SURREALDOLLS-15467_Step3_MonthlyPass_STG_PASS_20261215.png` |
| **4** | Đổi ngôn ngữ **EN** (`/en/mypage`) → mua Point bằng thẻ lỗi `4999000000000012` → bấm `サイトに戻る` | Chuyển hướng sang `https://stg.surrealdolls.com/en/payment/error?reason=a1&returnTo=%2Fmypage`. Hiển thị đúng message tiếng Anh: `An Error Occurred` / `Your card payment was declined. Please check your card details or try a different card.` Không lộ mã lỗi thô. Có đủ 2 nút `Try again` và `Return to My Page`. | **PASS** | `evidence/G702/evidence_G702_SURREALDOLLS-15467_Step4_EN_Error_STG_PASS_20261215.png` |
| **5** | Thanh toán thành công bằng thẻ test hợp lệ (`4111111111111111`) | Quay về trang trước, không hiện message lỗi. | **PASS** | Xác nhận thực tế trên STG |
| **6** | Trên trang GMO bấm huỷ / `サイトに戻る` (không thanh toán) | Quay về `https://stg.surrealdolls.com/en/mypage` (`Point Purchase`), không hiện message lỗi (đúng phạm vi ticket; case 3DS/huỷ theo dõi riêng ở `SURREALDOLLS-15657`). | **PASS** | Tab xác nhận `/en/mypage` |

---

## Mẫu Comment Backlog (Copy-Ready)

```text
Đã verify lại trên STG (https://stg.surrealdolls.com, Web FE staging 696bb985f + api-stg e351cb3, dùng thẻ test GMO-PG test mode: thẻ lỗi G12 4999000000000012 & thẻ hợp lệ 4111111111111111) ngày 15/12/2026:
1. [G702 Point - JP - Thẻ lỗi]: Chuyển về https://stg.surrealdolls.com/ja/payment/error?reason=a1&returnTo=%2Fmypage, hiện đúng message tiếng Nhật 「カードのお支払いが承認されませんでした。カード情報をご確認いただくか、別のカードをお試しください。」, không lộ mã lỗi thô (E01/ErrCode/ErrInfo), có đủ nút 「もう一度試す」 và 「マイページに戻る」 -> PASS.
2. [Nút Try again]: Bấm 「もう一度試す」 quay về đúng /ja/mypage -> PASS.
3. [Monthly Pass - JP - Thẻ lỗi]: Chuyển về https://stg.surrealdolls.com/ja/payment/error?reason=a1&returnTo=%2Fmonthly-plan%2F2, hiện đúng message lỗi và giữ đúng returnTo=/monthly-plan/2 -> PASS.
4. [G702 Point - EN - Thẻ lỗi]: Chuyển về https://stg.surrealdolls.com/en/payment/error?reason=a1&returnTo=%2Fmypage, hiện đúng message tiếng Anh "Your card payment was declined. Please check your card details or try a different card.", không lộ mã lỗi thô, đủ nút "Try again" & "Return to My Page" -> PASS.
5. [Thanh toán thành công - Thẻ hợp lệ]: Quay về trang trước, không hiện message lỗi -> PASS.
6. [Huỷ / quay lại trên trang GMO]: Quay về trang trước (/en/mypage), không hiện message lỗi (đúng phạm vi ticket) -> PASS.

=> Kết quả: PASS (6/6). Đề xuất chuyển trạng thái 完了 (Closed) và giao lại Kim (@Mume_キム（フロント）).
(Đính kèm ảnh: evidence_G702_SURREALDOLLS-15467_Step1_JP_Error_STG_PASS_20261215.png, evidence_G702_SURREALDOLLS-15467_Step3_MonthlyPass_STG_PASS_20261215.png, evidence_G702_SURREALDOLLS-15467_Step4_EN_Error_STG_PASS_20261215.png)
```
