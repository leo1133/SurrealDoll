# BÁO CÁO XÁC THỰC LỖI & RETEST (BUG VERIFICATION REPORT)
## Ticket: [SURREALDOLLS-15235](https://issoh.backlog.com/view/SURREALDOLLS-15235) - Màn hình: `AM101` ({user_name}の投稿一覧)
### Môi trường xác thực: `DEV` (`admin-dev.surrealdolls.com`) | Ngày kiểm tra: 27/11/2026
### Áp dụng: Quy chuẩn Trụ cột 6 (`Universal_Rules/06_bug_reporting_rule.md`) & Master Policy (`GEMINI.md`)

---

## 1. TỔNG QUAN TÌNH TRẠNG & KẾT LUẬN RETEST

- **Mã Ticket:** `[SURREALDOLLS-15235]`
- **Tiêu đề Bug:** `[BUG] [AM101 {user_name}の投稿一覧] Thiếu nút 「戻る」 (spec item 4)`
- **Màn hình liên quan:** `AM101` ({user_name}'s Post List) & `AM200` (Post Detail)
- **Môi trường kiểm tra:** `DEV` (Theo đúng định tuyến bắt buộc `Need Verify (Dev)`)
- **Tài khoản test:** `admin@admin.com` | `!Ch4ng3Th1sP4ssW0rd!1`
- **Kết luận thẩm định:** <span style="color:green; font-weight:bold;">VERIFIED PASS (ĐÃ KHẮC PHỤC HOÀN TOÀN)</span>
- **Đề xuất trạng thái trên Backlog:** **`Resolved` / `Closed` (完了)** *(Người dùng/Tester cập nhật chính thức trên Backlog theo Red Line Rule 10)*.
- **Thời gian thực tế (Actual Time):** `0.15h` (~9 phút thao tác kiểm tra trực tiếp trên trình duyệt live và trích xuất bằng chứng).

---

## 2. BẢNG CÁC BƯỚC TÁI HIỆN (STEPS TO REPRODUCE) - SECTION 5.0

| # | Hành động (Action) | Dữ liệu đầu vào (Input Data) | Trạng thái tiền điều kiện |
| :--- | :--- | :--- | :--- |
| **1** | Mở trình duyệt, truy cập URL đăng nhập | `https://admin-dev.surrealdolls.com/sign-in` | Basic Auth: `suriaru:suriaru` |
| **2** | Đăng nhập tài khoản Master Admin | `admin@admin.com` / `!Ch4ng3Th1sP4ssW0rd!1` | Đăng nhập thành công vào Dashboard |
| **3** | Điều hướng đến màn hình Quản lý bài đăng (AM100) | Menu bên trái: `投稿管理` $\rightarrow$ `投稿一覧` (URL: `/posts`) | Danh sách bài đăng hiển thị đầy đủ |
| **4** | Mở chi tiết 1 bài đăng bất kỳ (AM200) | Nhấp vào card bài đăng: `posts/detail/1076` | Màn hình `投稿詳細` hiển thị đầy đủ |
| **5** | Mở danh sách bài đăng của tác giả (AM101) | Nhấp vào liên kết: `Đặng Minh Phượng 123の投稿一覧` (`/posts?userId=409`) | Chuyển sang màn hình `AM101` |
| **6** | Quan sát khu vực thanh công cụ bộ lọc (bên phải nút 検索・クリア) | Khu vực các nút bấm lọc: `[いいね数順] [すべて] [検索] [クリア]` | Kiểm tra sự hiện diện của nút `戻る` |
| **7** | Thao tác nhấp vào nút `戻る` | Click nút `戻る` | Kiểm tra luồng điều hướng quay lại màn hình trước |

- **Kết quả kỳ vọng (Expected Result theo Spec AM101 Item 4):**
  - Có nút 「戻る」 hiển thị bên phải nút 「クリア」.
  - Khi nhấp vào nút 「戻る」, hệ thống điều hướng quay trở lại màn hình trước đó (màn hình `投稿詳細` `/posts/detail/1076`).
- **Kết quả thực tế cũ (Actual Result trước khi fix):**
  - Không có nút 「戻る」; bên phải nút 「クリア」 để trống.
  - Người dùng chỉ có thể quay lại bằng nút Back của trình duyệt.
- **Kết quả thực tế sau khi retest (Actual Result hiện tại):**
  - Nút 「戻る」 đã xuất hiện với icon mũi tên quay lại (`lucide-arrow-left`), viền chuẩn, phong cách đồng bộ UI.
  - Khi nhấp vào nút 「戻る」, trang quay về chính xác màn hình `投稿詳細` (`/posts/detail/1076`).

---

## 3. BẢNG ĐỐI SOÁT TIÊU CHÍ KỸ THUẬT CHI TIẾT

| STT | Tiêu chí kiểm thử | Kết quả kỳ vọng (Expected) | Kết quả thực tế trên DEV (Actual) | Đánh giá | Trạng thái kỹ thuật |
| :-: | :--- | :--- | :--- | :-: | :--- |
| **1** | **Hiển thị nút 「戻る」 trên màn AM101** | Có nút `戻る` nằm ở khu vực lọc tìm kiếm, ngay bên phải nút `クリア` | Nút `戻る` hiển thị rõ ràng, kích thước `84x40px`, cùng hàng với `検索` và `クリア` | **PASS** | UI đạt chuẩn |
| **2** | **Cấu trúc & Icon của nút 「戻る」** | Nút có nhãn `戻る`, icon mũi tên quay lại, CSS đồng bộ button phụ | DOM: `<button ...><svg class="lucide-arrow-left"...></svg>戻る</button>` | **PASS** | Design đạt chuẩn |
| **3** | **Luồng điều hướng khi click 「戻る」** | Quay lại đúng màn hình trước (màn `投稿詳細` `/posts/detail/1076`) | `window.location.href` chuyển từ `/posts?userId=409` $\rightarrow$ `/posts/detail/1076` | **PASS** | Luồng đạt 100% |
| **4** | **Tính ổn định không phát sinh lỗi Console** | Không phát sinh lỗi JavaScript console khi điều hướng | Console sạch, không có unhandled error hay crash | **PASS** | Zero side-effects |

---

## 4. BẰNG CHỨNG XÁC THỰC TRỰC QUAN (VISUAL EVIDENCE & DOM LOG)

### 4.1. File Ảnh Chụp Bằng Chứng (Atomic Screenshots với Highlight 3px):
1. **Ảnh 1 - Nút 「戻る」 hiển thị bên phải 「クリア」:**
   - Đường dẫn: [evidence_AM101_SURREALDOLLS-15235_DEV_PASS_20261127.png](file:///home/nga/Documents/SurrealDoll/evidence/AM101/evidence_AM101_SURREALDOLLS-15235_DEV_PASS_20261127.png)
   - Đặc điểm: Viền xanh `#16a34a` (3px) bao quanh nút `戻る` + Badge nhãn `PASS: Nút 戻る (SURREALDOLLS-15235)`.
2. **Ảnh 2 - Điều hướng thành công quay lại màn 投稿詳細:**
   - Đường dẫn: [evidence_AM101_SURREALDOLLS-15235_DEV_PASS_20261127_navigated_back.png](file:///home/nga/Documents/SurrealDoll/evidence/AM101/evidence_AM101_SURREALDOLLS-15235_DEV_PASS_20261127_navigated_back.png)
   - Đặc điểm: Viền xanh `#16a34a` (3px) bao quanh tiêu đề `投稿詳細` kèm badge xác nhận quay lại màn hình chi tiết bài đăng ban đầu.

### 4.2. Trích Xuất DOM Thực Tế:
```html
<!-- Cụm nút tìm kiếm & điều hướng trên AM101 (posts?userId=409) -->
<button data-slot="button" class="... border-primary bg-primary text-primary-foreground ...">
  検索
</button>
<button data-slot="button" class="... border-border-strong bg-secondary text-secondary-foreground ...">
  クリア
</button>
<button data-slot="button" class="inline-flex shrink-0 cursor-pointer items-center justify-center gap-1.5 whitespace-nowrap rounded-lg border-[0.5px] text-sm text-text-primary transition-colors outline-none ... border-border-strong bg-card hover:bg-surface-muted h-10 px-4 py-2 font-semibold" type="button">
  <svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-arrow-left" aria-hidden="true">
    <path d="m12 19-7-7 7-7"></path>
    <path d="M19 12H5"></path>
  </svg>
  戻る
</button>
```

---

## 5. MẪU COMMENT CHUẨN SẴN SÀNG CHO BACKLOG

```markdown
【Verify Dev - SURREALDOLLS-15235】: PASS
- Môi trường kiểm tra: DEV (https://admin-dev.surrealdolls.com)
- Nội dung kiểm tra:
  + Màn hình AM101 ({user_name}の投稿一覧) đã có nút 「戻る」 hiển thị bên phải nút 「クリア」 đúng theo Spec Item 4.
  + Nhấp vào nút 「戻る」: Điều hướng quay trở lại chính xác màn hình trước đó (投稿詳細 /posts/detail/{id}).
  + Giao diện đồng bộ, không phát sinh lỗi console.
- Bằng chứng kiểm tra:
  + Ảnh hiển thị nút 戻る (có highlight): evidence/AM101/evidence_AM101_SURREALDOLLS-15235_DEV_PASS_20261127.png
  + Ảnh sau khi nhấn 戻る quay về 投稿詳細: evidence/AM101/evidence_AM101_SURREALDOLLS-15235_DEV_PASS_20261127_navigated_back.png
- Đề xuất trạng thái: Resolved / Closed.
```
