# KẾ HOẠCH PHÂN BỔ CÔNG VIỆC 8H/NGÀY - 08/12/2026
Theo quy chuẩn [08_task_estimation_rule.md](../Universal_Rules/08_task_estimation_rule.md) & [GEMINI.md](../GEMINI.md).

- **Assignee:** Mume_ガー（テスター） (`ngadtp@mumesoft.vn`)
- **Ngày thực hiện:** Thứ Ba, 08/12/2026
- **Thời điểm quét Backlog:** 08:28:25 - 08/12/2026
- **Mục tiêu quỹ thời gian chuẩn:** **8.00 giờ / ngày** (1 Man-Day = 480 phút)
- **Milestone trọng điểm:** **0912 (T4) - Release** (Release ngày mai Thứ Tư 09/12/2026)
- **Nguồn dữ liệu:** Backlog Project `SURREALDOLLS` (https://issoh.backlog.com/) | Snapshot: [backlog_snapshot_latest.json](backlog_snapshot_latest.json)

---

## 1. TỔNG QUAN PHẠM VI QUÉT 3 NHÓM TRẠNG THÁI (3-TIER SCAN SUMMARY)

> [!NOTE]
> **Tình hình cập nhật đầu ngày (08/12/2026):**
> - Toàn dự án hiện có **25** ticket `Need Verify` (**20** Dev / **5** STG; **0** unassigned).
> - Đang gán cho `Mume_ガー（テスター）`: **18** ticket chưa đóng (**2** `Need Verify (STG)`, **4** `Need Verify (Dev)`, **3** `In Progress`, **9** `Open`).
> - Sáng nay (`08:04:06`), Tester đã hoàn thành và chuyển `Resolved` cho `SURREALDOLLS-14938` (Report ClamAV tuần 07/12, **Actual: +0.25h** = 15 phút), và đã được PM `Mume_ウエン` chuyển `Closed` lúc `08:23:40`.

| Nhóm Trạng Thái | Số Lượng Ticket | Tổng Thời Gian (Giờ) | Quy Đổi Phút | Đánh Giá Tải & Mức Độ Ưu Tiên |
| :--- | :---: | :---: | :---: | :--- |
| **Đã hoàn thành sáng nay** | 1 task | **0.25 giờ** | 15 phút | `SURREALDOLLS-14938` (Report ClamAV tuần 07/12) -> Đã `Closed` |
| **Nhóm 1: Need Verify (STG & Dev)** | 6 tickets | **2.75 giờ** | 165 phút | **Ưu tiên 1 (Cao nhất):** 2 STG + 4 Dev (đều thuộc Milestone `0912` hoặc ưu tiên cao) |
| **Nhóm 2: In Progress (Đang chạy)** | 3 tasks | **6.00 giờ** | 360 phút | **Ưu tiên 2:** Verify & Test eKYC PROD+STG (`15674`, `15648`), Verify chống quay/chụp karaoke (`15477`) |
| **Nhóm 3: Open (Due hôm nay/ngày mai)** | 1 task | **2.00 giờ** | 120 phút | **Ưu tiên 3:** `SURREALDOLLS-15359` (Regression App Check STG, Due hôm nay 08/12) |
| **TỔNG KHỐI LƯỢNG 3-TIER** | **11 tickets** | **11.00 giờ** | **660 phút** | ⚠️ **QUÁ TẢI (+3.00 giờ so với định mức 8.00h/ngày)** |

> [!IMPORTANT]
> **Cảnh báo rủi ro bổ sung ngoài 3 Tier (Open chưa gán Due Date thuộc Milestone `0912`):**
> Trên Backlog còn **2** task `Open` mức **High** thuộc Milestone `0912 (T4) - Release` (release ngày mai 09/12) nhưng chưa có Due Date:
> - `SURREALDOLLS-15346`: `[I402][TEST] - [FBS-08] Test GĐ1 + GĐ2: whisper / tin 2shot chỉ người liên quan thấy (Firebase 15343 + app 15344)`
> - `SURREALDOLLS-15347`: `[I402][TEST] - [FBS-08] Test GĐ3: không ai ngoài người liên quan đọc được whisper / tin 2shot (kể cả dữ liệu cũ)`
> Cần xác nhận với PM về lịch test/release của 2 task này.

---

## 2. KẾ HOẠCH THỰC THI CHUẨN 8.00H TRONG NGÀY (08/12/2026)

> [!IMPORTANT]
> Toàn bộ thời gian dưới đây được phân bổ chuẩn xác đạt đúng **8.00 giờ (480 phút = 1 Man-Day)**:
> - **Đã hoàn thành sáng nay:** **0.25 giờ** (15 phút)
> - **Quỹ thời gian còn lại để thực thi trong ngày:** **7.75 giờ** (465 phút)

### 2.1. Chi Tiết Danh Sách Tác Vụ Phân Bổ Trong Ngày

| STT | Mã Ticket | Tiêu đề Task / Bug | Môi Trường | Trạng Thái | Loại | Độ Khó | Est Hôm Nay | Chi Tiết Phút | Lý Do Xếp Lịch & Hạn Chót |
| :---: | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **0** | **ĐÃ HOÀN THÀNH SÁNG NAY** | | | | | | **0.25h** | **15 phút** | **Đã log Actual +0.25h & Closed** |
| - | [`SURREALDOLLS-14938`](https://issoh.backlog.com/view/SURREALDOLLS-14938) | [GMO Sec-39/40][OPS] - Report ClamAV tuần 07/12 - Nga | Server / SecOps | Closed | Task | Ops | **0.25h** | 15 phút | Đã log 0.25h lúc 08:04, PM đã Closed lúc 08:23 |
| **I** | **KHỐI VERIFY STG & DEV (ƯU TIÊN 1)** | | | | | | **2.75h** | **165 phút** | **Ưu tiên cao nhất: Đóng vòng đời bug trước Release 0912** |
| 1 | [`SURREALDOLLS-15148`](https://issoh.backlog.com/view/SURREALDOLLS-15148) | [BUG] - [APP][PROD] - Gacha 提供割合 hiển thị tỉ lệ rarity không có item và tên placeholder, không khớp master admin | **STG** (App/BE) | Need Verify (STG) | BUG (High) | Logic/Data | **0.50h** | 30 phút | **Due 09/12**, Milestone 0912; verify App STG khớp master admin |
| 2 | [`SURREALDOLLS-14895`](https://issoh.backlog.com/view/SURREALDOLLS-14895) | [K205/K601][MB] - Cập nhật mapping trạng thái eKYC theo bộ mã auth_result / OCR_result mới của GMO | **STG** (MB/BE) | Need Verify (STG) | Task (High) | Logic/Sec | **0.50h** | 30 phút | **Due 10/12**, Milestone 0912; verify mapping mã auth_result/OCR_result trên STG |
| 3 | [`SURREALDOLLS-15226`](https://issoh.backlog.com/view/SURREALDOLLS-15226) | [BUG] [AL400 カラオケ楽曲リクエスト一覧] Tìm theo 作品コード luôn trả 0 kết quả | **DEV** (Web/BE) | Need Verify (Dev) | ClientFB-BUG | Validate/DB | **0.25h** | 15 phút | **Due 08/12 (Hôm nay)**, Milestone 0912; test filter 作品コード trên AL400 DEV |
| 4 | [`SURREALDOLLS-15525`](https://issoh.backlog.com/view/SURREALDOLLS-15525) | [BUG] - [BE Familia/Gift gacha] - 3 lỗi: (1) Gift gacha không chặn BAN; (2) Backnumber đếm member hết hạn; (3) Update class đổi giá backnumber | **DEV** (BE/App) | Need Verify (Dev) | BUG | Logic (3 cases) | **0.75h** | 45 phút | **Due 08/12 (Hôm nay)**, Milestone 0912; verify 3 luồng Logic BE ($\sim$15p/case) |
| 5 | [`SURREALDOLLS-15540`](https://issoh.backlog.com/view/SURREALDOLLS-15540) | [ClientFB][APP][配信準備_初期] - Popup xác nhận chỉ hiện 1 lần khi bấm 「完了」 cuối 背景の設定_初期 (バグチェック #41) | **DEV** (Mobile) | Need Verify (Dev) | ClientFB-BUG | UI/Flow | **0.25h** | 15 phút | **Due 08/12 (Hôm nay)**, Milestone 0912; test 3 bước Model→Coord→Background trên DEV |
| 6 | [`SURREALDOLLS-15541`](https://issoh.backlog.com/view/SURREALDOLLS-15541) | [ClientFB][APP][モデルの設定] - Đổi độ phân giải (解像度) thì avatar tự đổi sang avatar khác (バグチェック #44) | **DEV** (Mobile) | Need Verify (Dev) | ClientFB-BUG | Logic/State | **0.50h** | 30 phút | **Due 08/12 (Hôm nay)**, Milestone 0912; setup & verify đổi độ phân giải giữ nguyên avatar |
| **II** | **KHỐI IN PROGRESS (ƯU TIÊN 2)** | | | | | | **5.00h** | **300 phút** | **Hoàn thiện WIP có hạn 09/12** |
| 7 | [`SURREALDOLLS-15477`](https://issoh.backlog.com/view/SURREALDOLLS-15477) | [verify bug] - Chống quay/chụp màn hình (録画・スクショ防止) khi phát karaoke iOS/Android | Mobile App | In Progress | Verify Bug | Logic/Sec | **2.00h** | 120 phút | **Due 09/12**, Milestone 0912; test iOS/Android chặn quay/chụp khi phát karaoke |
| 8 | [`SURREALDOLLS-15674`](https://issoh.backlog.com/view/SURREALDOLLS-15674) | [Verify bug] - Ekyc (mobile và màn admin OCR) Trên product + stg | STG + PROD | In Progress | Verify Bug | Logic/E2E | **2.00h** | 120 phút | **Due 09/12**; còn lại 2.0h (Est 3.0h - Actual 1.0h) |
| 9 | [`SURREALDOLLS-15648`](https://issoh.backlog.com/view/SURREALDOLLS-15648) | Test Ekyc (mobile và màn admin OCR) Trên product + stg *(Phần 1/2)* | STG + PROD | In Progress | Task | Logic/E2E | **1.00h** | 60 phút | **Due 09/12**; thực hiện 1.0h trong hôm nay, 1.0h còn lại làm tiếp sáng mai 09/12 |
| 🎯 | **TỔNG CỘNG PHÂN BỔ HÔM NAY** | **10 tác vụ (1 hoàn thành + 9 thực thi)** | — | — | — | — | **8.00 giờ** | **480 phút** | **ĐẠT CHUẨN 100% 1 MAN-DAY** |

---

## 3. CẢNH BÁO QUÁ TẢI & ĐỀ XUẤT XIN PM LÙI PLAN (OVERLOAD ALERT)

> [!WARNING]
> **CẢNH BÁO QUÁ TẢI (OVERLOAD ALERT):**
> Tổng khối lượng công việc trong 3 nhóm ưu tiên hôm nay là **11.00 giờ** (Vượt mức **+3.00 giờ** / +180 phút so với định mức **8.00 giờ/ngày**).

### 3.1. Danh Sách Các Task Bị Vượt Tải / Đề Xuất Xin Lùi Lịch

1. [`SURREALDOLLS-15359`](https://issoh.backlog.com/view/SURREALDOLLS-15359): `[FSEC-31][TEST] - Regression STG sau khi bật App Check (Firestore/Storage/Functions) + cảnh báo SMS (con 12439)`
   - **Trạng thái:** Open | **Milestone:** `0912 (T4) - Release` | **Due Date:** `08/12/2026` | **Est dự kiến:** **2.00 giờ** (120 phút)
   - **Đề xuất:** Xin PM dời Due Date sang sáng mai **09/12/2026** (hoặc nhờ điều phối thêm nhân lực nếu cần chốt trước cuối ngày hôm nay).
2. [`SURREALDOLLS-15648`](https://issoh.backlog.com/view/SURREALDOLLS-15648): `Test Ekyc (mobile và màn admin OCR) Trên product + stg` *(Phần còn lại 1.00 giờ)*
   - **Trạng thái:** In Progress | **Due Date:** `09/12/2026` | **Est còn lại:** `2.00h` (Hôm nay làm `1.00h`, còn **`1.00h`**)
   - **Đề xuất:** Giữ đúng Due Date `09/12/2026`, hoàn thành nốt `1.00h` còn lại vào đầu giờ sáng mai `09/12`.
3. **Lưu ý thêm Milestone `0912` (chưa có Due Date):** `SURREALDOLLS-15346` & `SURREALDOLLS-15347` (`[I402][FBS-08]` Whisper/2shot, Priority: High, Open) — cần xin PM xác nhận ưu tiên và Due Date.

### 3.2. Mẫu Tin Nhắn Soạn Sẵn Gửi PM

```text
Chào PM,

Kế hoạch 8.00 giờ làm việc hôm nay (Thứ Ba, 08/12/2026) của em đã được lấp đầy để ưu tiên xử lý các task Verify cho Milestone 0912 (release ngày mai) và các task In Progress:
1. Đã hoàn thành sáng nay: [SURREALDOLLS-14938] (Report ClamAV tuần 07/12 - 0.25h actual).
2. Xử lý toàn bộ 6 ticket Need Verify (2.75h):
   - STG: [SURREALDOLLS-15148] (Gacha tỷ lệ rarity), [SURREALDOLLS-14895] (eKYC mapping GMO).
   - DEV: [SURREALDOLLS-15226] (AL400 tìm 作品コード), [SURREALDOLLS-15525] (BE Familia/Gift gacha 3 cases), [SURREALDOLLS-15540] (Popup 配信準備_初期), [SURREALDOLLS-15541] (Đổi độ phân giải avatar).
3. Thực thi khối In Progress có hạn 09/12 (5.00h): [SURREALDOLLS-15477] (Chống quay/chụp karaoke - 2.0h), [SURREALDOLLS-15674] (Verify bug eKYC PROD+STG - 2.0h), và triển khai 1.0h đầu của [SURREALDOLLS-15648] (Test eKYC PROD+STG).

Hiện tổng khối lượng 3 nhóm ưu tiên là 11.00h (vượt +3.00h so với quỹ 8.00h/ngày). Vì vậy em xin phép:
- Dời hạn chót task [SURREALDOLLS-15359] ([FSEC-31] Regression STG App Check - ~2.0h, đang Due 08/12) sang ngày mai 09/12/2026 (cùng với 1.0h còn lại của [SURREALDOLLS-15648]).
- Ngoài ra, có 2 task High priority thuộc Milestone 0912 là [SURREALDOLLS-15346] và [SURREALDOLLS-15347] hiện ở trạng thái Open và chưa có Due Date — nhờ PM xác nhận giúp em kế hoạch cho 2 task này và confirm việc dời lịch [SURREALDOLLS-15359] nhé!
```

---

## 4. BÁO CÁO TIẾN ĐỘ ACTUAL HOURS TRONG NGÀY (DAILY ACTUAL HOURS TRACKING)

- **Assignee:** Mume_ガー（テスター）
- **Thời điểm trích xuất:** 08:28:25 - 08/12/2026
- **Mục tiêu định mức:** 8.00 giờ / ngày (1 Man-Day)

### 4.1. Bảng Chi Tiết Actual Hours Từng Ticket Trong Ngày (08/12/2026)

| STT | Mã Ticket | Tiêu đề Task / Bug | Môi Trường | Giờ Trước Đó | Actual Sau Update | Actual Thực Tế Log Thêm (Delta) | Trạng Thái |
| :---: | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| 1 | [`SURREALDOLLS-14938`](https://issoh.backlog.com/view/SURREALDOLLS-14938) | [GMO Sec-39/40][OPS] - Report ClamAV tuần 07/12 - Nga | Server / SecOps | 0.00h | 0.25h | **+0.25h** *(15p)* | **Closed** |

### 4.2. Tổng Hợp Số Giờ & Tiến Độ Quỹ Thời Gian 8.00H

- 🔥 **Tổng thời gian thực tế Tester đã thực hiện & log trong ngày (Delta):**
  $$\mathbf{0.25\text{ giờ}} \quad (15\text{ phút})$$
- 📊 **Tổng Actual Hours lũy kế ghi nhận trên các ticket đã xử lý trong ngày:**
  $$\mathbf{0.25\text{ giờ}} \quad (15\text{ phút})$$
- 🎯 **Đánh giá tiến độ so với quỹ 8.00h:**
  - **Đã hoàn thành:** `0.25h / 8.00h` (Đạt **3.13%** kế hoạch ngày).
  - **Thời gian còn lại:** **7.75 giờ** (465 phút) để tiếp tục xử lý các task ưu tiên tiếp theo.
