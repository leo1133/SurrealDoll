# BÁO CÁO BUG MÀN HÌNH AE800 (User Detail - Revenue) — DEV

- **Parent Task Backlog:** [SURREALDOLLS-15900](https://issoh.backlog.com/view/SURREALDOLLS-15900) — `[Verify bug] - [AE800] - User Detail - Revenue - Test`
- **Môi trường:** DEV (`https://admin-dev.surrealdolls.com`)
- **Ngày log:** `14/12/2026` *(Retest Round 2: `10/12/2026`)*
- **Phạm vi:** 19 ca Fail (100% lỗi FE), gộp thành 6 Child Issue loại `BUG` theo đúng Root Cause và thứ tự TC từ trên xuống dưới.

---

| # | Backlog Bug ID | Mã TC | Tiêu đề Bug | Ảnh bằng chứng (R2) |
| :-: | :--- | :--- | :--- | :--- |
| 1 | [SURREALDOLLS-15901](https://issoh.backlog.com/view/SURREALDOLLS-15901) | `AE800-9` | `[BUG] - [AE800] - Mất điều kiện lọc tại màn AE100 khi quay lại qua Breadcrumb 利用者一覧` | `evidence/AE800/evidence_AE800_AE800-9_DEV_FAIL_R2_20261210.png` |
| 2 | [SURREALDOLLS-15902](https://issoh.backlog.com/view/SURREALDOLLS-15902) | `AE800-47`, `48`, `59`, `63..71` | `[BUG] - [AE800] - Dropdown サービス và 獲得種別 thiếu option 全サービス / 全獲得種別 trong danh sách xổ xuống` | `evidence/AE800/evidence_AE800_AE800-47_DEV_FAIL_R2_20261210.png`, `AE800-48`, `AE800-59`, `AE800-63` |
| 3 | [SURREALDOLLS-15903](https://issoh.backlog.com/view/SURREALDOLLS-15903) | `AE800-158`, `163` | `[BUG] - [AE800] - Click link cột 利用者 và 元ソース mở trên cùng tab thay vì mở tab mới` | `evidence/AE800/evidence_AE800_AE800-158_DEV_FAIL_R2_20261210.png`, `AE800-163` |
| 4 | [SURREALDOLLS-15904](https://issoh.backlog.com/view/SURREALDOLLS-15904) | `AE800-180` | `[BUG] - [AE800] - Không hiển thị thông báo lỗi chuẩn CMMSG8 khi mất kết nối mạng lúc bấm 検索` | `evidence/AE800/evidence_AE800_AE800-180_DEV_FAIL_R2_20261210.png` |
| 5 | [SURREALDOLLS-15905](https://issoh.backlog.com/view/SURREALDOLLS-15905) | `AE800-181` | `[BUG] - [AE800] - Không hiển thị thông báo lỗi chuẩn CMMSG1 kèm nút 再試行 khi API trả về HTTP 500` | `evidence/AE800/evidence_AE800_AE800-181_DEV_FAIL_R2_20261210.png` |
| 6 | [SURREALDOLLS-15906](https://issoh.backlog.com/view/SURREALDOLLS-15906) | `AE800-182`, `183` | `[BUG] - [AE800] - Role 管理者 và 監視員 bị ẩn tab 売上 trong màn hình AE200` | `evidence/AE800/evidence_AE800_AE800-182_DEV_FAIL_R2_20261210.png`, `AE800-183` |

---

## Kết quả Verify Bug — `17/12/2026` (Môi trường DEV)

- **Môi trường:** DEV (`https://admin-dev.surrealdolls.com/users/413?tab=revenue-analysis`) — Tài khoản `admin@admin.com` (Role: マスター)
- **Trạng thái trên Backlog trước khi verify:** `Need Verify (Dev)` *(không tự động đổi trạng thái trên Backlog)*

| Backlog Bug ID | Kết quả | Chi tiết xác thực thực tế (Live DEV) | Ảnh bằng chứng (Highlight 3px) | Đề xuất trạng thái |
| :--- | :---: | :--- | :--- | :---: |
| [SURREALDOLLS-15902](https://issoh.backlog.com/view/SURREALDOLLS-15902) | **PASS** | • Dropdown `サービス` hiển thị đủ **9 options** gồm `全サービス` (`全サービス`, `ウィスパー`, `ギフト`, `ギフトガチャ`, `2ショットチケット消費`, `宝箱`, `クラス参加`, `バックナンバー購入`, `エール`). Đã chọn `ギフト` → mở lại chọn trực tiếp `全サービス` → bấm `検索` hoạt động chuẩn.<br>• Dropdown `獲得種別` luôn hiển thị `全獲得種別` ở cả trạng thái mặc định (4 options: `全獲得種別`, `ポイント`, `ギフトポイント`, `ファミリア売上`) và trạng thái cascade khi chọn `ギフト` (3 options: `全獲得種別`, `ポイント`, `ギフトポイント`). Chọn `ポイント` → mở lại chọn trực tiếp `全獲得種別` thành công. | `evidence/AE800/evidence_AE800_SURREALDOLLS-15902_service_DEV_PASS_20261217.png`<br>`evidence/AE800/evidence_AE800_SURREALDOLLS-15902_type_DEV_PASS_20261217.png` | `Closed` / `Resolved` |
| [SURREALDOLLS-15903](https://issoh.backlog.com/view/SURREALDOLLS-15903) | **PASS** | • Link cột `利用者`: DOM có đủ `target="_blank" rel="noopener noreferrer"` (`href="/users/406"`). Click thực tế mở tab mới tại `/users/406` (`Surreal Dolls - 利用者詳細`), giữ nguyên tab AE800 gốc.<br>• Link cột `元ソース`: DOM có đủ `target="_blank" rel="noopener noreferrer"` (`href="/streams/archive-detail/33511"`). Click thực tế mở tab mới tại `/streams/archive-detail/33511` (`Surreal Dolls - 配信アーカイブ閲覧`), giữ nguyên tab AE800 gốc. | `evidence/AE800/evidence_AE800_SURREALDOLLS-15903_user_link_DEV_PASS_20261217.png`<br>`evidence/AE800/evidence_AE800_SURREALDOLLS-15903_source_link_DEV_PASS_20261217.png` | `Closed` / `Resolved` |
| [SURREALDOLLS-15904](https://issoh.backlog.com/view/SURREALDOLLS-15904) | **PASS** | • Giả lập ngắt kết nối mạng (DevTools Network → Offline) và bấm `検索`: hiển thị chính xác **1 banner** `role="alert"` chuẩn **CMMSG8**: `「ネットワークエラー。接続を確認してください。」` (không trùng banner). Khôi phục Online và bấm `検索` tải lại bình thường (0 alert, 10 rows). | `evidence/AE800/evidence_AE800_SURREALDOLLS-15904_offline_CMMSG8_DEV_PASS_20261217.png` | `Closed` / `Resolved` |
| [SURREALDOLLS-15905](https://issoh.backlog.com/view/SURREALDOLLS-15905) | **PASS** | • Giả lập API `GET /api/v1/user/413/revenue` trả về **HTTP 500** và bấm `検索`: hiển thị chính xác **1 banner** `role="alert"` chuẩn **CMMSG1**: `「予期しないサーバーエラーが発生しました。」` kèm nút `「再試行」`.<br>• Khôi phục API bình thường và bấm `再試行`: banner lỗi biến mất (0 alert) và dữ liệu bảng tải lại đầy đủ (10 rows). | `evidence/AE800/evidence_AE800_SURREALDOLLS-15905_http500_CMMSG1_DEV_PASS_20261217.png` | `Closed` / `Resolved` |
