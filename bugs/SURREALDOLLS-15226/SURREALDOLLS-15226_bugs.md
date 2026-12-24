# BÁO CÁO XÁC MINH LỖI TICKET SURREALDOLLS-15226
## [ClientFB-BUG] [AL400 カラオケ楽曲リクエスト一覧] Tìm theo 作品コード luôn trả 0 kết quả
### Áp dụng: Master Agent Policy (`GEMINI.md`) & Trụ cột 6 (`Universal_Rules/06_bug_reporting_rule.md`)

---

## 1. THÔNG TIN TỔNG QUAN

- **Ticket ID:** [SURREALDOLLS-15226](https://issoh.backlog.com/view/SURREALDOLLS-15226) *(Related: [SURREALDOLLS-15416](https://issoh.backlog.com/view/SURREALDOLLS-15416) - Closed)*
- **Màn hình / Phân hệ:** `AL400` — `カラオケ楽曲リクエスト一覧` (`Karaoke Manage - Karaoke Request List`)
- **Môi trường định tuyến:** **DEV** (`https://admin-dev.surrealdolls.com/karaoke/request-songs`)
- **Tài khoản kiểm thử:** Admin `admin@admin.com` (Role: `マスター`, HTTP Basic Auth: `suriaru` / `suriaru`)
- **Trạng thái Backlog tiếp nhận:** `Need Verify (Dev)` *(TUYỆT ĐỐI KHÔNG TỰ Ý ĐỔI TRẠNG THÁI TRÊN BACKLOG)*
- **Milestone / Due Date:** `0912 (T4) - Release` | Due: `08/12/2026`
- **Thời lượng ước tính (Est):** `0.25h` (15 phút — Validate/DB search filter theo Rule 08)
- **Thời lượng thực tế (Actual):** `0.20h` (12 phút — kiểm tra live trên DEV toàn bộ 51 bản ghi qua 6 trang, 8 truy vấn tìm kiếm + Reset, Console/Network & 7 ảnh highlight 3px)
- **Tester:** `NgaDTP` / `Antigravity QA`
- **Ngày kiểm tra:** `08/12/2026`
- **Kết luận:** **VERIFIED PASS TRÊN DEV (ĐỀ XUẤT CHUYỂN `Resolved`)**

---

## 2. STEPS TO REPRODUCE ĐÃ THỰC THI

| # | Hành động (Action) | Dữ liệu đầu vào (Input Data) | Trạng thái tiền điều kiện |
| :--- | :--- | :--- | :--- |
| 1 | Mở trình duyệt, truy cập URL Admin DEV | `https://admin-dev.surrealdolls.com/sign-in/` (Basic Auth: `suriaru` / `suriaru`) | Môi trường DEV đang hoạt động |
| 2 | Đăng nhập tài khoản Admin | `admin@admin.com` / `!Ch4ng3Th1sP4ssW0rd!1` | Role `マスター` |
| 3 | Điều hướng đến màn hình `AL400` | Menu: `カラオケ管理` → `カラオケ楽曲リクエスト一覧` (`/karaoke/request-songs`) | Màn hình load đầy đủ `51` bản ghi yêu cầu (6 trang) |
| 4 | Kiểm tra dữ liệu mẫu DEV & nhập `作品コード` vào ô tìm kiếm | `"11111111"`, `"1310200301"`, `"00001"`, `"3322203"` *(và kiểm tra `"11100000"`, `"33222"`)* | Các mã `11111111`, `1310200301`, `00001`, `3322203` có tồn tại trên DEV |
| 5 | Nhấn nút tìm kiếm | Click nút `検索` | — |
| 6 | Kiểm tra hồi quy (`楽曲名`, `歌手名`), Negative & Reset | `"Kaiju"`, `"Britney"`, `"NO_MATCH_99999999"`, click `クリア` | Kiểm tra Console & Network API (`GET /api/v1/karaoke-song/requests/`) |

---

## 3. KẾT QUẢ ĐỐI SOÁT CHI TIẾT TRÊN DEV (`AL400`)

| STT | Tiêu chí / Giá trị nhập (`q`) | Kết quả kỳ vọng (Expected) | Thực tế trên live DEV (Actual) | API Request & HTTP Status | Đánh giá |
| :-: | :--- | :--- | :--- | :--- | :---: |
| 1 | **`作品コード` — 8 chữ số (`11111111`)** | Trả về đúng bản ghi có `作品コード = 11111111` | Trả về `1` kết quả: `day by day` \| `big bang` \| `JASRAC` \| `11111111` (`全 1 件中 1〜1 件を表示`) | `GET .../karaoke-song/requests/?page=1&items_per_page=10&q=11111111` → `200`, `total_count: 1` | **PASS** |
| 2 | **`作品コード` — 10 chữ số (`1310200301`)** | Trả về đúng bản ghi có `作品コード = 1310200301` | Trả về `1` kết quả: `maihoangphuonganh@123455_` \| `MHPA` \| `JASRAC` \| `1310200301` | `GET ...&q=1310200301` → `200`, `total_count: 1` | **PASS** |
| 3 | **`作品コード` — Có số `0` đầu (`00001`)** | Không bị ép kiểu mất số `0` đầu, trả đúng bản ghi `00001` | Trả về `1` kết quả: `yyy` \| `ok` \| `JASRAC` \| `00001` | `GET ...&q=00001` → `200`, `total_count: 1` | **PASS** |
| 4 | **`作品コード` — 7 chữ số (`3322203`)** | Trả về đúng bản ghi có `作品コード = 3322203` | Trả về `1` kết quả: `xgtf` \| `ghbv` \| `JASRAC` \| `3322203` | `GET ...&q=3322203` → `200`, `total_count: 1` | **PASS** |
| 5 | **`楽曲名` — Tìm kiếm hồi quy (`Kaiju`)** | Tìm được theo `楽曲名` (partial match) | Trả về `1` kết quả: `Kaiju no Hanauta` \| `VAUNDY` | `GET ...&q=Kaiju` → `200`, `total_count: 1` | **PASS** |
| 6 | **`歌手名` — Tìm kiếm hồi quy (`Britney`)** | Tìm được theo `歌手名` (case-insensitive partial match) | Trả về `2` kết quả: `Britney spears` (`123`) & `britney` (`1235`) | `GET ...&q=Britney` → `200`, `total_count: 2` | **PASS** |
| 7 | **Negative — Giá trị không tồn tại (`NO_MATCH_99999999`)** | Hiển thị 0 kết quả sạch sẽ, không crash/500 | Hiển thị `一致する検索結果はありません。` (`全 0 件中 0 件を表示`) | `GET ...&q=NO_MATCH_99999999` → `200`, `total_count: 0` | **PASS** |
| 8 | **Reset (`クリア`)** | Xóa từ khóa, khôi phục toàn bộ danh sách | Trả về đầy đủ `51` bản ghi (`全 51 件中 1〜10 件を表示`) | `GET ...&q=` → `200`, `total_count: 51` | **PASS** |
| 9 | **Console & Network** | 0 JS Console errors, không có API 4xx/5xx | `0` `[error]` trên Console; toàn bộ API `api-admin-dev.surrealdolls.com` trả `[200]` | — | **PASS** |
| 10 | **Đối soát CSDL DEV (Rule 07)** | — | SSM Tunnel cổng `15432` không hoạt động (`ECONNREFUSED`); đã đối soát toàn vẹn qua API response live của 51/51 bản ghi | — | **N/A (Tunnel off)** |

---

## 4. GHI CHÚ KỸ THUẬT & QUAN SÁT QUAN TRỌNG

1. **Về bộ dữ liệu mẫu trong mô tả ticket (`11100000` / `oqij`, `2223`, `2147483647`):**
   - Đã rà soát toàn bộ `51` bản ghi (6 trang) trên DEV (`admin-dev.surrealdolls.com`): các giá trị `11100000`, `2223`, `2147483647` là dữ liệu từ môi trường Feedback của khách hàng (STG/PROD) và không tồn tại trong DB DEV nên truy vấn `q=11100000` trên DEV trả `0` kết quả là đúng dữ liệu.
   - Đã kiểm tra trên `4` mã `作品コード` thực tế đang có trên DEV (`11111111`, `1310200301`, `00001`, `3322203`) — tất cả đều tìm kiếm chính xác `100%`.
2. **Cơ chế khớp của `作品コード` (`Exact Match` vs `Partial Match`):**
   - Khi nhập chuỗi con `33222`, API trả `0` kết quả mặc dù DEV có `3322203` và `332228003`, trong khi nhập đầy đủ `3322203` trả về `1` kết quả. Như vậy BE đang xử lý `作品コード` (`song_number`) theo **khớp chính xác (Exact Match)**, còn `楽曲名` (`Kaiju`) và `歌手名` (`Britney`) hỗ trợ **khớp một phần (Partial Match)**. *(Lưu ý cho PM/BA nếu spec mong muốn tìm kiếm gần đúng cả `作品コード`, còn theo mô tả bug nhập đúng `作品コード` hiển thị trên list thì đã hoạt động đúng).*
3. **Về trường `選曲番号` nêu trong mô tả ticket:**
   - Bảng UI của `AL400` (`カラオケ楽曲リクエスト一覧`) hiện có 7 cột: `楽曲名`, `歌手名`, `所有会社`, `作品コード`, `ユーザー名`, `リクエスト日`, `ステータス` và payload JSON của `GET /api/v1/karaoke-song/requests/` chỉ trả về `song_number` (hiển thị tại cột `作品コード`), **không có trường/cột `選曲番号`** trên màn hình request list này (chỉ placeholder ô tìm kiếm ghi chung `"楽曲名・歌手名・選曲番号・作品コード"`).

### Mẫu JSON API đối soát thực tế (`GET /api/v1/karaoke-song/requests/?page=1&items_per_page=10&q=11111111`)
```json
{
  "data": [
    {
      "id": 8,
      "song_number": "11111111",
      "song_title": "day by day",
      "artist_name": "big bang",
      "status": 3,
      "owned_company": "JASRAC",
      "created_at": "2025-12-24T09:13:33.594814Z",
      "created_by": "Ha ID247"
    }
  ],
  "total_count": 1,
  "has_more": false,
  "page": 1,
  "items_per_page": 10
}
```

---

## 5. BẰNG CHỨNG KIỂM THỬ (ATOMIC EVIDENCE — VIỀN HIGHLIGHT 3PX)

1. `作品コード` `11111111` (8 chữ số): [evidence_AL400_SURREALDOLLS-15226_DEV_PASS_work_code_11111111.png](file:///home/nga/Documents/SurrealDoll/evidence/AL400/evidence_AL400_SURREALDOLLS-15226_DEV_PASS_work_code_11111111.png)
2. `作品コード` `1310200301` (10 chữ số): [evidence_AL400_SURREALDOLLS-15226_DEV_PASS_work_code_1310200301.png](file:///home/nga/Documents/SurrealDoll/evidence/AL400/evidence_AL400_SURREALDOLLS-15226_DEV_PASS_work_code_1310200301.png)
3. `作品コード` `00001` (có số `0` đầu): [evidence_AL400_SURREALDOLLS-15226_DEV_PASS_work_code_00001.png](file:///home/nga/Documents/SurrealDoll/evidence/AL400/evidence_AL400_SURREALDOLLS-15226_DEV_PASS_work_code_00001.png)
4. `作品コード` `3322203` (7 chữ số): [evidence_AL400_SURREALDOLLS-15226_DEV_PASS_work_code_3322203.png](file:///home/nga/Documents/SurrealDoll/evidence/AL400/evidence_AL400_SURREALDOLLS-15226_DEV_PASS_work_code_3322203.png)
5. `楽曲名` `Kaiju` (hồi quy): [evidence_AL400_SURREALDOLLS-15226_DEV_PASS_song_title.png](file:///home/nga/Documents/SurrealDoll/evidence/AL400/evidence_AL400_SURREALDOLLS-15226_DEV_PASS_song_title.png)
6. `歌手名` `Britney` (hồi quy): [evidence_AL400_SURREALDOLLS-15226_DEV_PASS_artist_name.png](file:///home/nga/Documents/SurrealDoll/evidence/AL400/evidence_AL400_SURREALDOLLS-15226_DEV_PASS_artist_name.png)
7. Negative `NO_MATCH_99999999` (0 kết quả): [evidence_AL400_SURREALDOLLS-15226_DEV_PASS_no_match.png](file:///home/nga/Documents/SurrealDoll/evidence/AL400/evidence_AL400_SURREALDOLLS-15226_DEV_PASS_no_match.png)

---

## 6. MẪU COMMENT ĐỀ XUẤT CHO BACKLOG

```markdown
Đã tiến hành xác minh lại lỗi trên môi trường **DEV** (`https://admin-dev.surrealdolls.com/karaoke/request-songs`):
- **Kết quả:** **PASS** — Tìm kiếm theo `作品コード` đã hoạt động bình thường trên DEV.
  + Rà soát toàn bộ `51` bản ghi trên DEV: các mã mẫu trong ticket (`11100000`, `2223`, `2147483647`) không tồn tại trong DB DEV nên test trực tiếp bằng các `作品コード` thực tế trên DEV gồm `11111111` (8 số), `1310200301` (10 số), `00001` (có số `0` đầu), `3322203` → đều trả về đúng bản ghi (`HTTP 200`, khớp chính xác).
  + Kiểm tra hồi quy: tìm theo `楽曲名` (`Kaiju`), `歌手名` (`Britney`), trường hợp không khớp (`NO_MATCH_99999999` → 0 kết quả sạch sẽ) và nút `クリア` (khôi phục đủ 51 bản ghi) đều PASS, 0 Console error.
  + Lưu ý nhỏ: `作品コード` hiện khớp theo **exact match** (nhập chuỗi con `33222` ra 0 kết quả, nhập đủ `3322203` ra 1 kết quả), và màn hình `AL400` (`karaoke-song/requests/`) chỉ có cột/trường `作品コード` (`song_number`), không có trường `選曲番号`.
- **Bằng chứng xác thực:** Đính kèm ảnh chụp màn hình DEV có viền highlight xanh (`evidence/AL400/evidence_AL400_SURREALDOLLS-15226_DEV_PASS_*.png`).
- **Trạng thái đề xuất:** **Resolved**
- **Actual Time:** `0.20h` (thêm vào Actual Hours ticket nếu cập nhật cùng lần).
```
