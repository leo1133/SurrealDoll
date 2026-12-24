# BÁO CÁO XÁC THỰC LỖI & RETEST (BUG VERIFICATION REPORT)
## Ticket: [SURREALDOLLS-16133](https://issoh.backlog.com/view/SURREALDOLLS-16133) - Màn hình: `BF200`
### Môi trường xác thực: `STG` (`Need Verify (STG)`) | Ngày kiểm tra: 21/12/2026
### Áp dụng: Quy chuẩn Trụ cột 6 (`Universal_Rules/06_bug_reporting_rule.md`) & Master Policy (`GEMINI.md`)

---

## 1. TỔNG QUAN TÌNH TRẠNG & KẾT LUẬN RETEST

- **Mã Ticket:** `[SURREALDOLLS-16133]`
- **Tiêu đề:** `[BUG][BF200][Firebase] - Firestore rules chặn tài khoản Agency (isAgency) đọc danh sách viewer phòng 2shot (code 7: Missing or insufficient permissions)`
- **Màn hình liên quan:** `BF200` (`/agencies/streams/detail/zqS9G3LqzNTb5Mtc1FyavOnAMpq2`)
- **Môi trường kiểm tra:** `STG` (`https://admin-stg.surrealdolls.com/sign-in/agency`) — đúng trạng thái Backlog `Need Verify (STG)`
- **Tài khoản / Dữ liệu kiểm tra:**
  - **Agency sở hữu Liver:** `agency123` (`agency1234` / `ngaphgg+agency123@gmail.com`)
  - **Agency khác (Step 5 - Cross-Agency):** `agency234` (`agency234` / `pgnga3656@gmail.com`, `id: 45`)
  - **Liver:** `Leo Leo` (ID `137`) — Stream ID `zqS9G3LqzNTb5Mtc1FyavOnAMpq2` (Title: `888`)
  - **Viewer đang 2shot:** `Nga Nga` (ID `134`)
- **Kết luận thẩm định:** <span style="color:green; font-weight:bold;">VERIFIED PASS 100% (FIXED ON STG)</span>
- **Đề xuất hành động:** Chuyển trạng thái ticket sang **`Resolved / Closed` (`処理済み`)** *(Tester cập nhật thủ công trên Backlog; Agent KHÔNG tự ý đổi trạng thái)*
- **Actual Time:** `0.33h` (20 phút retest live AC-1 & AC-2 trên STG, kiểm tra Console/Network Firestore & Cross-Agency)
- **Phạm vi đạt:**
  - **AC-1** (Agency sở hữu Liver xem danh sách viewer phòng 2shot trên BF200 & hết lỗi Firestore code 7): **PASS 100% trên STG live**.
  - **AC-2** (Chặn đọc chéo giữa các Agency trên STG live + 17/17 Firestore Emulator + 67/67 pytest ở PR [#583](https://github.com/mumesoft/surreal-firebase/pull/583)): **PASS 100%**.

---

## 2. KẾT QUẢ ĐỐI SOÁT CHI TIẾT TRÊN MÔI TRƯỜNG STG

| STT | Tiêu chí kiểm thử / Bước tái hiện | Kết quả kỳ vọng (Expected) | Kết quả thực tế trên live STG (Actual) | Đánh giá | Bằng chứng (Evidence) |
| :-: | :--- | :--- | :--- | :-: | :--- |
| **1** | **Header BF200 khi live đang 2shot**<br>Đăng nhập Agency `agency123` → mở `/agencies/streams/detail/zqS9G3LqzNTb5Mtc1FyavOnAMpq2` khi `Leo Leo` đang 2shot với `Nga Nga` | Header hiển thị badge `2ショット` và số lượng `ユーザー一覧：1 人（視聴：1 スタンバイ：0）` | Header hiển thị đúng badge hồng `2ショット` (`bg-[#FBEAF0] text-[#72243E]`) và `ユーザー一覧： 1 人（視聴：1 スタンバイ： 0）`, `ポイント： 3,000` | **PASS** | [evidence_BF200_SURREALDOLLS-16133_STG_PASS_20261221.png](../../evidence/BF200/evidence_BF200_SURREALDOLLS-16133_STG_PASS_20261221.png) |
| **2** | **Tab `視聴者` hiển thị viewer đang 2shot (AC-1 / Spec BF200!I16 #9)** | Tab `視聴者` hiển thị đúng 1 dòng viewer đang 2shot với nhãn `2S中` (màu hồng) | Tab `視聴者` hiển thị đầy đủ 1 dòng: badge hồng `2S中` (`bg-[#FBEAF0] text-[#72243E]`), tên `Nga Nga` (`/agencies/liver/detail/134`), `ポイント： 3,000`, `残り時間：28:15` (đếm ngược realtime) | **PASS** | [evidence_BF200_SURREALDOLLS-16133_STG_PASS_20261221.png](../../evidence/BF200/evidence_BF200_SURREALDOLLS-16133_STG_PASS_20261221.png) |
| **3** | **Console & Network Firestore Listener** | Không phát sinh lỗi Firestore `code 7 (Missing or insufficient permissions)` / `PERMISSION_DENIED` | **0 lỗi Console**; toàn bộ 19/19 request `firestore.googleapis.com/google.firestore.v1.Firestore/Listen/channel` trả **HTTP 200** (0 lỗi 4xx/5xx, 0 lỗi `code 7`) | **PASS** | Log Network & Console bên dưới |
| **4** | **Step 5 — Chặn đọc chéo giữa các Agency (AC-2)**<br>Đăng nhập Agency khác (`agency234`, `id: 45`) → mở trực tiếp URL `BF200` của `Leo Leo` (`/agencies/streams/detail/zqS9G3LqzNTb5Mtc1FyavOnAMpq2`) khi đang 2shot | Không đọc được danh sách viewer 2shot (bị chặn quyền hoặc không vào được màn) — không lộ dữ liệu chéo giữa các Agency | Bị chặn ngay lập tức: redirect về `/agencies/streams`, hiện toast `! この配信を閲覧する権限がありません。`, màn hình hiển thị `配信中： 0 人` (`一致する検索結果はありません。`), **0** request Firestore được mở, **0** dữ liệu viewer/stream bị rò rỉ | **PASS** | [evidence_BF200_SURREALDOLLS-16133_STG_STEP5_CROSS_AGENCY_PASS_20261221.png](../../evidence/BF200/evidence_BF200_SURREALDOLLS-16133_STG_STEP5_CROSS_AGENCY_PASS_20261221.png) |

---

## 3. PHÂN TÍCH NGUYÊN NHÂN & DỮ LIỆU ĐỐI SOÁT KỸ THUẬT

### 3.1. Nguyên nhân gốc (Root Cause) & Bản sửa lỗi
> `surreal-firebase/firestore.rules` (PR [#583](https://github.com/mumesoft/surreal-firebase/pull/583), đã deploy lên STG qua `staging@4fc1574ab`): Trước đây rule `match /streams/{streamId}/stream_live_2_shot/{privateStreamId}/viewers/{viewerId}` chỉ cho phép `isUserAdmin()`, `viewerId`, hoặc `user_id` (liver) đọc, thiếu quyền cho `isAgency()`. Bản fix đã bổ sung helper `isAgencyOwnerOfTwoShotStream(streamId, privateStreamId)` kiểm tra `agency_id` fail-closed và cấp quyền `allow read` cho Agency sở hữu liver.

### 3.2. Bằng chứng DOM HTML & Network/Console
```html
<!-- Badge 2S中 trong tab 視聴者 -->
<span class="min-w-[58px] shrink-0 rounded-md px-2.5 py-1.25 text-center text-xs font-medium bg-[#FBEAF0] text-[#72243E]">2S中</span>
<a class="text-text-secondary min-w-0 flex-1 truncate text-sm hover:underline" href="/agencies/liver/detail/134">Nga Nga</a>
```

```text
[Console Errors] 0 errors
[Firestore Network] 19/19 requests to firestore.googleapis.com/google.firestore.v1.Firestore/Listen/channel -> HTTP 200
[Permission Errors] 0 (No code 7 / Missing or insufficient permissions / PERMISSION_DENIED)
```

### 3.3. Ảnh bằng chứng với Viền Highlight 3px
- **AC-1 (`agency123` xem phòng 2shot trên BF200):**
  ![evidence_BF200_SURREALDOLLS-16133_STG_PASS_20261221.png](../../evidence/BF200/evidence_BF200_SURREALDOLLS-16133_STG_PASS_20261221.png)
- **AC-2 / Step 5 (`agency234` bị chặn đọc chéo BF200):**
  ![evidence_BF200_SURREALDOLLS-16133_STG_STEP5_CROSS_AGENCY_PASS_20261221.png](../../evidence/BF200/evidence_BF200_SURREALDOLLS-16133_STG_STEP5_CROSS_AGENCY_PASS_20261221.png)

---

## 4. MẪU COMMENT CHUẨN SẴN SÀNG CHO BACKLOG

```markdown
【Retest Result】: PASS 100% (STG)
• Môi trường: STG (https://admin-stg.surrealdolls.com/agencies/streams/detail/zqS9G3LqzNTb5Mtc1FyavOnAMpq2)
• Tài khoản test:
  - Agency sở hữu Liver: `agency123` (Liver `Leo Leo` đang 2shot với Viewer `Nga Nga`)
  - Agency khác (test chặn đọc chéo): `agency234`
• Kết quả kiểm tra:
  1. [PASS] Header BF200 (`agency123`) hiển thị đúng badge `2ショット` và `ユーザー一覧： 1 人（視聴：1 スタンバイ： 0）`.
  2. [PASS] Tab `視聴者` (`agency123`) hiển thị đúng 1 dòng viewer `Nga Nga` kèm nhãn hồng `2S中`, `ポイント： 3,000`, `残り時間` đếm ngược realtime.
  3. [PASS] Console & Network Firestore: 0 lỗi Console, 19/19 request `Firestore/Listen/channel` trả HTTP 200, không còn lỗi `code 7 (Missing or insufficient permissions)`.
  4. [PASS] Step 5 — Cross-Agency (`agency234` truy cập trực tiếp URL BF200 của `Leo Leo` khi đang 2shot): bị chặn & redirect về `/agencies/streams` kèm toast `この配信を閲覧する権限がありません。`, 0 request Firestore mở, không rò rỉ dữ liệu viewer/stream.
• Trạng thái đề xuất: 処理済み (Resolved)
• Bằng chứng xác thực:
  - `evidence_BF200_SURREALDOLLS-16133_STG_PASS_20261221.png`
  - `evidence_BF200_SURREALDOLLS-16133_STG_STEP5_CROSS_AGENCY_PASS_20261221.png`
```

> ⚠️ **LƯU Ý BẢO MẬT:** Agent TUYỆT ĐỐI không tự ý đổi trạng thái trên Backlog. Người dùng vui lòng copy mẫu comment trên và cập nhật trạng thái trực tiếp trên Backlog.
