# KẾ HOẠCH PHÂN BỔ CÔNG VIỆC 8H/NGÀY - 30/11/2026
Theo quy chuẩn [08_task_estimation_rule.md](../Universal_Rules/08_task_estimation_rule.md) & [GEMINI.md](../GEMINI.md).

- **Assignee:** Mume_ガー（テスター） (`ngadtp@mumesoft.vn`)
- **Ngày thực hiện:** Thứ Hai, 30/11/2026
- **Mục tiêu quỹ thời gian chuẩn:** **8.0 giờ / ngày** (1 Man-Day = 480 phút)
- **Milestone trọng điểm:** **0212 (T4) - Release** (Release thứ Tư tuần này 02/12/2026)
- **Nguồn dữ liệu:** Backlog Project `SURREALDOLLS` (https://issoh.backlog.com/)

---

## 1. TỔNG QUAN PHẠM VI QUÉT 3 NHÓM TRẠNG THÁI (3-TIER SCAN SUMMARY)

> [!NOTE]
> **Tình hình cập nhật đầu ngày (Nov 30, 2026):**
> - Tester đã hoàn thành nghiệm thu và đóng task `SURREALDOLLS-15114` ([K2022][TEST] - Close Account ADMIN - Tạo testcase), ghi nhận **Actual Hours: 2.5h**.
> - Đã chuyển giao `SURREALDOLLS-14579` sang cho tester Mume_Yen.
> - Kích hoạt `In Progress` cho cụm task trọng điểm chống quay/chụp màn hình Livestream (`SURREALDOLLS-14804` & `SURREALDOLLS-14805`).

| Nhóm Trạng Thái | Số Lượng Ticket | Tổng Thời Gian (Giờ) | Quy Đổi Phút | Đánh Giá Tải & Mức Độ Ưu Tiên |
| :--- | :---: | :---: | :---: | :--- |
| **Đã hoàn thành sáng nay** | 1 task | **2.50 giờ** | 150 phút | `SURREALDOLLS-15114` (Close Account ADMIN TC) -> Đã đóng Resolved |
| **Nhóm 1: Need Verify (Dev & STG)** | 10 tickets | **3.36 giờ** | 201 phút | **Ưu tiên 1 (Cao nhất):** Nghiệm thu dứt điểm cho Milestone 0212 |
| **Nhóm 2: In Progress (Đang chạy)** | 4 parent tasks | **7.50 giờ** | 450 phút | **Ưu tiên 2:** Chống quay/chụp màn hình (14804, 14805), Emote (15123), Smoke (15033) |
| **Nhóm 3: Open (Due hôm nay 30/11)** | 1 task | **0.25 giờ** | 15 phút | **Ưu tiên 3:** Report ClamAV tuần 30/11 (`SURREALDOLLS-14925`) |
| **TỔNG KHỐI LƯỢNG ĐẦU NGÀY** | **16 tickets** | **~13.61 giờ** | 816 phút | ⚠️ **QUÁ TẢI (+5.61h so với định mức 8.0h/ngày)** |

---

## 2. KẾ HOẠCH THỰC THI CHUẨN 8.0H TRONG NGÀY (30/11/2026)

> [!IMPORTANT]
> Toàn bộ thời gian ước lượng dưới đây được phân bổ chuẩn xác để đạt đúng **8.00 giờ (480 phút = 1 Man-Day)**.
> - **Đã thực hiện sáng nay:** **2.50 giờ**
> - **Kế hoạch thực thi 5.50 giờ còn lại:** Tập trung vào các task Verify khẩn cấp cho Milestone 0212 và cụm task Chống quay/chụp màn hình có hạn chót hôm nay.

### 2.1. Chi Tiết Danh Sách Tác Vụ Trong Ngày

| STT | Mã Ticket | Tiêu đề Task / Bug | Môi Trường | Trạng Thái | Loại | Độ Khó | Est (Giờ) | Chi Tiết Phút | Lý Do Xếp Lịch & Hạn Chót |
| :---: | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **0** | **CÔNG VIỆC ĐÃ HOÀN THÀNH SÁNG NAY** | | | | | | **2.50h** | **150 phút** | **Đã hoàn tất & log Actual trên Backlog** |
| - | `SURREALDOLLS-15114` | **[K2022][TEST] - Close Account ADMIN - Tạo testcase** | Web Admin | Resolved | Task | Logic/Spec | **2.50h** | 150 phút | Nghiệm thu 100% testcase xóa tài khoản Admin, đã log 2.5h actual |
| **I** | **KHỐI VERIFY DEV & STG (ƯU TIÊN 1)** | | | | | | **2.40h** | **144 phút** | **Ưu tiên cao nhất: Đóng vòng đời bug cho Milestone 0212** |
| 1 | `SURREALDOLLS-14895` | **[K205/K601][MB] Cập nhật mapping trạng thái eKYC theo mã auth_result / OCR_result GMO** | **DEV** (App/MB) | Need Verify (Dev) | Task | Logic/Sec | **0.50h** | 30 phút | **Hạn 30/11 (Hôm nay)**, Milestone 0212, đối soát mã kết quả OCR/Auth |
| 2 | `SURREALDOLLS-14789` | **[BUG][IOS] Liên kết tài khoản Line không thành công** | **STG** (iOS) | Need Verify (STG) | HOTFIX | Logic/Auth | **0.37h** | 22 phút | **Hạn 30/11 (Hôm nay)**, Hotfix xác thực login LINE phía iOS |
| 3 | `SURREALDOLLS-12330` | **[Draft][FE][FSEC-01] Route callback eKYC chuyển nguyên form cho BE (chặn tự gửi kết quả đạt)** | **STG** (Web FE) | Need Verify (STG) | Task | Logic/Sec | **0.37h** | 22 phút | **Hạn 30/11 (Hôm nay)**, đối soát bảo mật route callback eKYC |
| 4 | `SURREALDOLLS-13342` | **[GMO Sec-42][BE] Token 2shot: bỏ buffer +10s, kick_user khi hết giờ** | **DEV** (Backend) | Need Verify (Dev) | Task | Logic/API | **0.37h** | 22 phút | **Hạn 30/11 (Hôm nay)**, kiểm tra kick user server-side khi hết giờ 2shot |
| 5 | `SURREALDOLLS-14103` | **[BUG][M1014 / M20518] Đã chọn Mono lúc live, app tự chuyển lại Stereo khi stream update** | **DEV** (App) | Need Verify (Dev) | BUG | Validate/UI | **0.25h** | 15 phút | **Hạn 30/11 (Hôm nay)**, test audio channel giữ nguyên Mono |
| 6 | `SURREALDOLLS-14582` | **[QA][BA confirm] Native iOS câu 162 – M205: đổi Familia / karaoke / broadcast lỗi không báo** | **DEV** (iOS) | Need Verify (Dev) | Task | Validate | **0.25h** | 15 phút | **Hạn 30/11 (Hôm nay)**, verify thông báo lỗi khi switch chế độ |
| 7 | `SURREALDOLLS-14777` | **[QA][Máy thật] Android: Broadcast khi app ở nền / khoá màn hình — viewer nghe mic không** | **DEV** (Android) | Need Verify (Dev) | Task | Logic/Audio | **0.30h** | 18 phút | **Hạn 30/11 (Hôm nay)**, test background audio trên thiết bị thật |
| **II** | **KHỐI IN PROGRESS & OPEN HÔM NAY (ƯU TIÊN 2 & 3)** | | | | | | **3.10h** | **186 phút** | **Trọng tâm bảo mật Livestream & Báo cáo định kỳ** |
| 8 | `SURREALDOLLS-14804` | **[Livestream][TEST] Triển khai chống quay/chụp màn hình (録画・スクショ防止) viewer iOS/Android** | Mobile App | In Progress | Task | Logic/Sec | **1.50h** | 90 phút | **Hạn 30/11 (Hôm nay)**, Milestone 0212, test FLAG_SECURE / screen capture prevention phía viewer |
| 9 | `SURREALDOLLS-14805` | **[Livestream][Test] Chống quay/chụp màn hình (録画・スクショ防止) streamer khi phát karaoke** | Mobile App | In Progress | Task | Logic/Sec | **1.35h** | 81 phút | **Hạn 30/11 (Hôm nay)**, Milestone 0212, test màn hình streamer lúc live karaoke |
| 10 | `SURREALDOLLS-14925` | **[GMO Sec-39/40][OPS] - Report ClamAV tuần 30/11 - Nga** | Sec Ops | Open | Task | Ops | **0.25h** | 15 phút | **Hạn 30/11 (Hôm nay)**, định kỳ thứ Hai hàng tuần gửi report ClamAV |
| 🎯 | **TỔNG CỘNG THỰC THI** | **11 tác vụ (1 đã hoàn thành + 10 thực thi)** | — | — | — | — | **8.00 giờ** | **480 phút** | **ĐẠT CHUẨN 100% 1 MAN-DAY** |

---

## 3. CẢNH BÁO QUÁ TẢI & ĐỀ XUẤT ĐIỀU CHỈNH KẾ HOẠCH (OVERLOAD ALERT)

> [!WARNING]
> **CẢNH BÁO QUÁ TẢI CÔNG VIỆC (OVERLOAD ALERT):**
> Tổng khối lượng công việc mở trên Backlog hiện tại là **~13.61 giờ** (Vượt mức **+5.61 giờ** so với định mức 8.0h/ngày).

### 3.1. Danh Sách Các Task Đề Xuất Dời Lịch Sang Ngày Mai (01/12):

1. `SURREALDOLLS-14044`: `[BUG] [Viewer 2shot] Đang 2shot thì streamer kết thúc giữa chừng nhưng ko hoàn vé cho viewer`
   - **Trạng thái:** Need Verify (STG) | **Due Date trên Backlog:** 01/12/2026 | **Est:** 0.35h (20p)
   - **Lý do:** Đúng hạn chót là ngày mai (01/12), giữ đúng lịch sang 01/12.
2. `SURREALDOLLS-12387`: `[Draft] [MB] [MSEC-33] IAP không gắn giao dịch với tài khoản; iOS chỉ gửi transactionId`
   - **Trạng thái:** Need Verify (STG) | **Due Date trên Backlog:** 01/12/2026 | **Est:** 0.35h (20p)
   - **Lý do:** Hạn chót 01/12, chuyển sang xử lý trong ngày mai.
3. `SURREALDOLLS-12468`: `[Draft] [FE] [FSEC-53] Màn hình kết quả eKYC lấy trạng thái từ query`
   - **Trạng thái:** Need Verify (STG) | **Est:** 0.25h (15p)
   - **Lý do:** Task phụ thuộc kết quả xử lý của BE `12330`, dời sang 01/12.
4. `SURREALDOLLS-15051`: `[Verify][K202] Login LINE - dòng Line hiển thị "line.com"`
   - **Trạng thái:** In Progress | **Due Date:** 02/12/2026 | **Est:** 0.50h (30p)
   - **Lý do:** Hạn 02/12, chuyển sang ngày mai 01/12.
5. `SURREALDOLLS-15123`: `[Verify bug] - z[M2061] - Emote: modal chọn 5 emote`
   - **Trạng thái:** In Progress | **Due Date:** 02/12/2026 | **Est:** 2.00h
   - **Lý do:** Cụm Emote chuyển sang ngày 01/12 trước ngày Release 02/12.
6. `SURREALDOLLS-15033`: `[Verify Bug] Smoke test PROD - Admin`
   - **Trạng thái:** In Progress | **Est:** 2.00h
   - **Lý do:** Chờ đợt release PROD chính thức.

### 3.2. Mẫu Tin Nhắn Soạn Sẵn Gửi PM / Lead:

```text
Chào anh/chị PM,

Kế hoạch làm việc hôm nay (Thứ Hai, 30/11/2026) của em đã được phân bổ trọn vẹn 8.00 giờ công (1 Man-Day) để tập trung giải quyết các mục tiêu trọng điểm cho Milestone 0212 (T4) - Release:
1. Sáng nay em đã hoàn thành và Resolved task [SURREALDOLLS-15114] (Testcase Close Account ADMIN - 2.5h actual).
2. Xử lý dứt điểm 7 task Verify khẩn cấp có hạn hôm nay 30/11:
   - DEV: [SURREALDOLLS-14895] (eKYC mapping GMO), [SURREALDOLLS-13342] (kick user 2shot), [SURREALDOLLS-14103], [SURREALDOLLS-14582], [SURREALDOLLS-14777].
   - STG: [SURREALDOLLS-14789] (Hotfix login LINE iOS), [SURREALDOLLS-12330] (Callback eKYC).
3. Thực thi 2 task In Progress trọng điểm về bảo mật Livestream có hạn hôm nay 30/11: [SURREALDOLLS-14804] & [SURREALDOLLS-14805] (Chống quay/chụp màn hình viewer & streamer) và hoàn thành report ClamAV tuần [SURREALDOLLS-14925].

Do quỹ thời gian 8.0h hôm nay đã lấp đầy, các task [SURREALDOLLS-14044], [SURREALDOLLS-12387], [SURREALDOLLS-15051], [SURREALDOLLS-15123] có hạn chót 01/12 và 02/12 em xin phép triển khai kiểm thử vào ngày mai (01/12) để đảm bảo chất lượng kiểm thử tốt nhất trước giờ Release ạ.
Nhờ PM xem qua và confirm giúp em nhé!
```

---

## 4. BÁO CÁO TIẾN ĐỘ ACTUAL HOURS TRONG NGÀY (DAILY ACTUAL HOURS TRACKING)

- **Assignee:** Mume_ガー（テスター）
- **Thời điểm trích xuất:** 08:30:00 - 30/11/2026
- **Mục tiêu định mức:** 8.00 giờ / ngày (1 Man-Day)

### 4.1. Bảng Đối Soát Actual Hours Từng Ticket Đã Log Hôm Nay

| STT | Mã Ticket | Tiêu đề Task / Bug | Môi Trường | Giờ Trước Đó | Actual Sau Update | Delta Log Thêm Hôm Nay ($\Delta$) | Trạng Thái |
| :---: | :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| 1 | `SURREALDOLLS-15114` | [K2022][TEST] - Close Account ADMIN - Tạo testcase | Web Admin | 0.00h | 2.50h | **+2.50h** *(150p)* | **Resolved** |
| 🎯 | **TỔNG DAILY ACTUAL** | **1 task hoàn thành** | — | — | — | **2.50 giờ (150 phút)** | — |

- **Tiến độ hoàn thành kế hoạch ngày:** $\frac{2.50\text{h}}{8.00\text{h}} \times 100\% = \mathbf{31.25\%}$
- **Quỹ thời gian còn lại cần hoàn thành:** $8.00\text{h} - 2.50\text{h} = \mathbf{5.50\text{ giờ}}$ (330 phút)
