# Q&A Làm Rõ Spec — Màn hình `K9064` & `K9066`

- **Màn hình:** `K9064` (`振込履歴`) & `K9066` (`支払履歴`)
- **File Testcase tham chiếu:** [K9064(Mobile)](https://docs.google.com/spreadsheets/d/1j1CtnETyAwex7lqzvuA9yzJhpDDNB2pHQ5sVRlztLNM/edit?gid=906473957#gid=906473957) · [K9066(Mobile)](https://docs.google.com/spreadsheets/d/1j1CtnETyAwex7lqzvuA9yzJhpDDNB2pHQ5sVRlztLNM/edit?gid=1450365670#gid=1450365670)
- **File Excel đính kèm:** [K9064_K9066_QA_for_BA.xlsx](K9064_K9066_QA_for_BA.xlsx)
- **Ngày tạo:** `2026-12-24`
- **Tổng số câu hỏi:** `15` (`K9064_QA`: 8 câu · `K9066_QA`: 7 câu)

## Sheet `K9064_QA` — Q&A Làm Rõ Spec — Màn hình K9064 (振込履歴)

| No. | Mục Spec / TC ID (K9064(Mobile)) | Vấn đề chưa rõ | Câu hỏi gửi BA | Xác nhận của BA |
| :---: | :--- | :--- | :--- | :--- |
| `QA-01` | [6.4] 受付番号 & [7] Chú thích<br>TC: [K9064-126], [K9064-136] | applyNo là mã chung cả lệnh GMO, mâu thuẫn câu [7] (「一意に識別」). | Giữ applyNo làm 受付番号 (sửa wording [7]) hay dùng mã riêng từng giao dịch? |  |
| `QA-02` | [3] Date Picker 期間<br>TC: [K9064-25], [K9064-30], [K9064-36] | Chưa rõ trường ngày dùng để lọc 期間 và giới hạn ngày tương lai / khoảng tối đa. | Lọc 期間 theo ngày hiển thị [6.2] hay ngày tạo? Có giới hạn ngày tương lai hoặc khoảng lọc tối đa không? |  |
| `QA-03` | [3] Validate 期間 & [6.2] Format EN<br>TC: [K9064-27], [K9064-29], [K9064-114] | Chưa rõ mã lỗi khi 終了日 < 開始日; format EN [6.2] đang thiếu JST ({yyyy}/{mm}/{dd}/{hh}:{mm}). | Khi 終了日 < 開始日 thì chặn chọn hay báo MSG nào? Format EN [6.2] có sửa thành {yyyy}/{mm}/{dd} {hh}:{mm} JST không? |  |
| `QA-04` | [Common] Phân trang & Refresh<br>TC: [K9064-12], [K9064-67]–[K9064-75] | Chưa quy định số dòng/trang, infinite scroll và pull-to-refresh. | K9064 có dùng infinite scroll (20 dòng/trang) và pull-to-refresh không, hay tải toàn bộ? |  |
| `QA-05` | [Empty State] 0 bản ghi<br>TC: [K9064-60]–[K9064-66] | Chưa ghi nguyên văn câu thông báo khi không có dữ liệu (JP & EN). | Khi 0 bản ghi hiển thị chính xác câu text nào (JP & EN)? |  |
| `QA-06` | [0] RBAC (事務所 / Layout 3)<br>TC: [K9064-1], [K9064-157] | Chưa rõ quyền vào K9064 với user thuộc 事務所 và user chưa eKYC (Layout 3). | User thuộc 事務所 có bị ẩn link 振込履歴 ở K601 không? User Layout 3 (chưa eKYC) có vào xem được không? |  |
| `QA-07` | [4. List API] Thiếu API Spec<br>TC: [K9064-49], [K9064-149] | Mục 4. List API trong Spec đang trống. | Xin bổ sung endpoint, query params và response schema chính thức của API K9064. |  |
| `QA-08` | [6.1–6.4] Loại rút tiền & Tap dòng<br>TC: [K9064-78]–[K9064-85] | Không có nhãn phân biệt 定期振込 / 早期出金 và hành vi khi tap dòng. | Mỗi dòng có cần hiện nhãn loại rút tiền không? Tap vào dòng không có hành động gì (read-only)? |  |

## Sheet `K9066_QA` — Q&A Làm Rõ Spec — Màn hình K9066 (支払履歴)

| No. | Mục Spec / TC ID (K9066(Mobile)) | Vấn đề chưa rõ | Câu hỏi gửi BA | Xác nhận của BA |
| :---: | :--- | :--- | :--- | :--- |
| `QA-01` | [2] Tiêu đề màn hình<br>TC: [K9066-24]–[K9066-26] | Tài liệu KH ghi 「支払明細」, Spec ghi 「支払履歴」. | Tiêu đề chính thức trên Header K9066 là 「支払履歴」 hay 「支払明細」? |  |
| `QA-02` | [3] Date Picker 期間<br>TC: [K9066-27]–[K9066-44] | Chưa rõ mặc định tháng hiện tại hay tháng trước, format ngày và validate to < from. | Kỳ mặc định là tháng hiện tại hay tháng trước? Format UI là yyyy/mm/dd hay {yyyy}年{m}月{d}日? Chặn to < from hay báo MSG nào? |  |
| `QA-03` | [5] 支払日 vs AS200 11.4.4<br>TC: [K9066-54]–[K9066-60], [K9066-86] | K9066 [5] lấy 支払日 = ngày 14.14 振込完了, nhưng AS200 11.4.4 vẫn ghi = 振込指定日. | Đã chốt thống nhất 支払日 trên cả K9066 và PDF AS200 lấy theo ngày 14.14 振込完了 chưa? |  |
| `QA-04` | [7] Tải PDF (Tên file, TTL, Toast)<br>TC: [K9066-74]–[K9066-81], [K9066-105] | Chưa rõ tên file PDF, TTL presigned URL, toast lỗi bản EN và disable nút khi tải. | Xác nhận: tên file PDF, TTL presigned URL, text toast lỗi bản EN và cơ chế disable nút chống double-tap. |  |
| `QA-05` | [0] & [7] Khoản chuyển 14.15 (組戻済)<br>TC: [K9066-10], [K9066-97]–[K9066-98] | Chưa rõ App có tự reload danh sách khi bấm tải PDF trên dòng vừa chuyển 14.15 không. | Khi bấm tải PDF trên dòng vừa chuyển 14.15, App chỉ hiện toast lỗi giữ nguyên danh sách hay tự reload để ẩn dòng đó? |  |
| `QA-06` | [Paging] Phân trang & RBAC (事務所)<br>TC: [K9066-1], [K9066-90]–[K9066-96] | Chưa chốt infinite scroll, pull-to-refresh và quyền của user thuộc 事務所. | K9066 có dùng infinite scroll (20 dòng/trang) & pull-to-refresh không? User thuộc 事務所 có bị ẩn link 支払履歴 ở K601 không? |  |
| `QA-07` | [4. List API] Thiếu API Spec<br>TC: [K9066-73], [K9066-82]–[K9066-85] | Mục 4. List API trong Spec đang trống (API 1 & API 2). | Xin bổ sung endpoint, params và response schema chính thức của API 1 (danh sách) và API 2 (tải PDF). |  |
