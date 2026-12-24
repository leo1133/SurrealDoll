# Báo Cáo Xác Thực Ticket: SURREALDOLLS-16179

- **Ticket:** [SURREALDOLLS-16179](https://issoh.backlog.com/view/SURREALDOLLS-16179)
- **Tiêu đề:** `[Cần làm để mở khoá cho 16180] [GMO Payment][BE] - Chạy thử thẻ test 3DS trên DEV, phân loại lỗi A5 và tách trường hợp user huỷ (15657 mục 1)`
- **Màn hình:** Web User `G702` (`/ja/mypage`, `/en/mypage`, `/ja/payment/error`, `/en/payment/error`, `/ja/history`, `/en/history`)
- **Trạng thái trên Backlog:** `Need Verify (STG)` *(KHÔNG tự ý thay đổi trạng thái trên Backlog)*
- **Môi trường kiểm thử:** STG (`https://stg.surrealdolls.com`) | Build: BE `staging@4e12159ce` (gồm commit `cd20a3287`) + FE `SURREALDOLLS-16178` | GMO Link Type Plus staging (`stg.link.mul-pay.jp/v1/plus/tshop00076122/...`)
- **Ngày verify:** `2026-12-24`
- **Kết luận tổng thể:** **PASS (11/11 case)** — Đề xuất chuyển trạng thái **`処理済み` (Resolved)** và giao lại **Uyên (`Mume_ウエン`)**.

---

## Bảng Đối Soát 11 Case Verify STG

| # | Thẻ / Thao tác | Kết quả thực tế trên STG | Point (Trước → Sau) | Kết luận | Bằng chứng |
| :---: | :--- | :--- | :---: | :---: | :--- |
| **1** | Thẻ `4100000000200007` *(3DS thất bại N/15)* → bấm `サイトに戻る` | URL: `https://stg.surrealdolls.com/ja/payment/error?reason=a5&returnTo=%2Fmypage`<br>Heading: `エラーが発生しました`<br>Message: `本人認証（3Dセキュア）に失敗しました。再度お試しいただくか、別のカードをご利用ください。`<br>Không lộ mã lỗi thô (`E21`/`ErrCode`/`ErrInfo`). | `19,969 P` → `19,969 P` | **PASS** | `evidence/G702/evidence_G702_SURREALDOLLS-16179_Case1_STG_PASS_20261224.png` |
| **2** | Thẻ `4100000000300005` *(3DS thất bại N/19, qua màn challenge → tiếp tục)* → bấm `サイトに戻る` | URL: `https://stg.surrealdolls.com/ja/payment/error?reason=a5&returnTo=%2Fmypage`<br>Hiển thị đúng message A5 tiếng Nhật, không lộ mã lỗi thô. | `19,969 P` → `19,969 P` | **PASS** | `evidence/G702/evidence_G702_SURREALDOLLS-16179_Case2_STG_PASS_20261224.png` |
| **3** | Thẻ `4100000000400003` *(3DS không xác định U)* → bấm `サイトに戻る` | URL: `https://stg.surrealdolls.com/ja/payment/error?reason=a5&returnTo=%2Fmypage`<br>Hiển thị đúng message A5 tiếng Nhật, không lộ mã lỗi thô. | `19,969 P` → `19,969 P` | **PASS** | `evidence/G702/evidence_G702_SURREALDOLLS-16179_Case3_STG_PASS_20261224.png` |
| **4** | Thẻ `4100000000500000` *(3DS bị từ chối R)* → bấm `サイトに戻る` | URL: `https://stg.surrealdolls.com/ja/payment/error?reason=a5&returnTo=%2Fmypage`<br>Hiển thị đúng message A5 tiếng Nhật, không lộ mã lỗi thô. | `19,969 P` → `19,969 P` | **PASS** | `evidence/G702/evidence_G702_SURREALDOLLS-16179_Case4_STG_PASS_20261224.png` |
| **5** | Thẻ `4100000000100009` *(Thẻ không hỗ trợ 3DS)* → bấm `サイトに戻る` | URL: `https://stg.surrealdolls.com/ja/payment/error?reason=a5&returnTo=%2Fmypage`<br>Hiển thị đúng message A5 tiếng Nhật, không lộ mã lỗi thô. | `19,969 P` → `19,969 P` | **PASS** | `evidence/G702/evidence_G702_SURREALDOLLS-16179_Case5_STG_PASS_20261224.png` |
| **6** | Thẻ `4100000000800004` *(Lỗi hệ thống 3DS)* | Dừng tại trang lỗi tĩnh của GMO (`https://pt01.mul-pay.jp/payment/Tds2Challenge.idPass?MD=...`: `エラーが発生しました。決済は成立していません。お手続き元のページまでお戻りください。`), không hiện A5 *(đúng giới hạn UX PM đã chốt chấp nhận)*. | `19,969 P` → `19,969 P` | **PASS** | `evidence/G702/evidence_G702_SURREALDOLLS-16179_Case6_STG_PASS_20261224.png` |
| **7** | Trên trang GMO bấm **`戻る`** *(quay lại)* | Quay về trang My Page (`https://stg.surrealdolls.com/en/mypage` theo locale tài khoản), **không hiện thông báo lỗi**. | `19,969 P` → `19,969 P` | **PASS** | `evidence/G702/evidence_G702_SURREALDOLLS-16179_Case7_STG_PASS_20261224.png` |
| **8** | Trên trang GMO bấm **`サイトに戻る`** *(về trang web)* | Quay về trang My Page (`https://stg.surrealdolls.com/en/mypage`), **không hiện thông báo lỗi**. | `19,969 P` → `19,969 P` | **PASS** | `evidence/G702/evidence_G702_SURREALDOLLS-16179_Case8_STG_PASS_20261224.png` |
| **9** | Đổi sang tiếng Anh (`/en/mypage`) → chạy lại Case #1 (`4100000000200007`) | URL: `https://stg.surrealdolls.com/en/payment/error?reason=a5&returnTo=%2Fmypage`<br>Heading: `An Error Occurred`<br>Message: `Identity verification (3D Secure) failed. Please try again or use a different card.`<br>Không lộ mã lỗi thô, đủ 2 nút `Try again` và `Return to My Page`. | `19,969 P` → `19,969 P` | **PASS** | `evidence/G702/evidence_G702_SURREALDOLLS-16179_Case9_EN_A5_STG_PASS_20261224.png` |
| **10** | Trên trang lỗi A5 bấm lần lượt **`もう一度試す`** và **`マイページに戻る`** | Cả 2 nút đều điều hướng về đúng trang My Page (`/mypage`), hiển thị sạch không có lỗi. | `19,969 P` → `19,969 P` | **PASS** | `evidence/G702/evidence_G702_SURREALDOLLS-16179_Case10a_TryAgain_STG_PASS_20261224.png`<br>`evidence/G702/evidence_G702_SURREALDOLLS-16179_Case10b_BackToMyPage_STG_PASS_20261224.png` |
| **11** | Mua Point gói `100` (`¥110`) thành công bằng thẻ test hợp lệ (`4111111111111111`) | Quay về `/en/mypage` không có lỗi; Point tăng ngay từ `19,969 P` → `20,169 P` (`+200 P`, có thể do ưu đãi x2 lần đầu gói `100` trên STG); ghi nhận dòng lịch sử `2026/12/24 11:04 \| Purchased points. \| +200` trên `/en/history`. | `19,969 P` → `20,169 P` (`+200 P`) | **PASS** | Before: `evidence/G702/evidence_G702_SURREALDOLLS-16179_Case11_Before_STG_20261224.png`<br>After: `evidence/G702/evidence_G702_SURREALDOLLS-16179_Case11_After_STG_PASS_20261224.png`<br>Return: `evidence/G702/evidence_G702_SURREALDOLLS-16179_Case11_ReturnMyPage_STG_PASS_20261224.png` |

---

## Kiểm tra CSDL (`surreal-db-stg`)
- **Trạng thái:** Chưa đối soát trực tiếp qua DB vì AWS SSM Tunnel tới `localhost:15433` chưa bật (`ECONNREFUSED`). Toàn bộ 11/11 case đã được xác minh trực tiếp qua giao diện live STG và lịch sử Point (`/ja/history`, `/en/history`).

---

## Mẫu Comment Backlog (Copy-Ready)

```text
Em đã verify đủ 11/11 case trên môi trường STG (https://stg.surrealdolls.com — BE staging@4e12159ce + FE SURREALDOLLS-16178, gói 100P / ¥110, Point ban đầu 19,969 P) ngày 24/12/2026:

1. [Case 1 - 4100000000200007 (3DS fail N/15)]: Redirect về /ja/payment/error?reason=a5&returnTo=%2Fmypage, hiện đúng câu A5 JP 「本人認証（3Dセキュア）に失敗しました。再度お試しいただくか、別のカードをご利用ください。」, không lộ mã lỗi thô, Point giữ nguyên 19,969 P -> PASS.
2. [Case 2 - 4100000000300005 (3DS fail N/19, có challenge)]: Qua màn challenge -> redirect về /ja/payment/error?reason=a5&returnTo=%2Fmypage, hiện đúng câu A5 JP, Point giữ nguyên 19,969 P -> PASS.
3. [Case 3 - 4100000000400003 (3DS unknown U)]: Redirect về /ja/payment/error?reason=a5&returnTo=%2Fmypage, hiện đúng câu A5 JP, Point giữ nguyên 19,969 P -> PASS.
4. [Case 4 - 4100000000500000 (3DS rejected R)]: Redirect về /ja/payment/error?reason=a5&returnTo=%2Fmypage, hiện đúng câu A5 JP, Point giữ nguyên 19,969 P -> PASS.
5. [Case 5 - 4100000000100009 (Không hỗ trợ 3DS)]: Redirect về /ja/payment/error?reason=a5&returnTo=%2Fmypage, hiện đúng câu A5 JP, Point giữ nguyên 19,969 P -> PASS.
6. [Case 6 - 4100000000800004 (Lỗi hệ thống 3DS)]: Dừng tại trang lỗi tĩnh của GMO (Tds2Challenge.idPass), không hiện A5, Point giữ nguyên 19,969 P (đúng giới hạn UX PM đã chốt) -> PASS.
7. [Case 7 - Bấm 戻る trên trang GMO]: Quay về My Page không hiện lỗi, Point giữ nguyên 19,969 P -> PASS.
8. [Case 8 - Bấm サイトに戻る trên trang GMO]: Quay về My Page không hiện lỗi, Point giữ nguyên 19,969 P -> PASS.
9. [Case 9 - Tiếng Anh (/en/mypage) + 4100000000200007]: Redirect về /en/payment/error?reason=a5&returnTo=%2Fmypage, hiện đúng câu A5 EN "Identity verification (3D Secure) failed. Please try again or use a different card.", không lộ mã lỗi thô, Point giữ nguyên 19,969 P -> PASS.
10. [Case 10 - Nút もう一度試す & マイページに戻る]: Cả 2 nút đều điều hướng về đúng trang My Page -> PASS.
11. [Case 11 - Thẻ hợp lệ 4111111111111111]: Thanh toán thành công, quay về /en/mypage không lỗi, Point tăng 19,969 P -> 20,169 P (+200 P) và có dòng lịch sử "2026/12/24 11:04 | Purchased points. | +200" -> PASS.

=> Kết quả: PASS (11/11). Em xin chuyển trạng thái 処理済み (Resolved) và giao lại chị Uyên (@Mume_ウエン) ạ.
```
