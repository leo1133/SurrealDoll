# BÁO CÁO KỊCH BẢN XÁC THỰC LỖI (BUG VERIFICATION SPEC)
## Ticket: [SURREALDOLLS-12468](https://issoh.backlog.com/view/SURREALDOLLS-12468) - Màn hình: `K205` & GMO eKYC Result
### Môi trường xác thực: `STG` (App STG Build 190 + Web eKYC STG + Admin-STG) | Ngày lập: 27/11/2026
### Áp dụng: Quy chuẩn Trụ cột 6 (`Universal_Rules/06_bug_reporting_rule.md`) & Master Policy (`GEMINI.md`)

---

## 1. TỔNG QUAN TÌNH TRẠNG & ĐẶC TẢ XÁC THỰC

- **Mã Ticket:** `[SURREALDOLLS-12468]`
- **Tiêu đề:** `[Draft] [FE] [FSEC-53] Màn hình kết quả eKYC lấy trạng thái từ query (chỉ ảnh hưởng hiển thị) (cần BE plan: 12330) (1h)`
- **Màn hình liên quan:** Màn hình kết quả GMO eKYC Webview/Web, `K205` (App My Page - eKYC), `AE700` (Admin User Details - eKYC & OCR)
- **Nền tảng & Phiên bản:** 
  - **App Mobile:** App STG phiên bản **Build 190**
  - **Web eKYC STG:** `https://stg.surrealdolls.com/ekyc/gmo/result`
  - **Admin STG:** `https://admin-stg.surrealdolls.com`
- **Nhà cung cấp eKYC:** **GMO eKYC**
- **Người bàn giao / Phụ trách xử lý:** Anh Đức
- **Hiện trạng dữ liệu:** <span style="color:orange; font-weight:bold;">PENDING DATA SEEDING (Đang chờ Khách hàng tạo data eKYC STG; có data mới tiến hành test thực tế)</span>
- **Tài khoản kiểm thử:** Sử dụng chung bộ tài khoản của `SURREALDOLLS-12330`:
  - **Tài khoản Case 1:** Luồng eKYC thành công (Valid data)
  - **Tài khoản Case 2:** Luồng eKYC thất bại (Invalid/Rejected data)

---

## 2. BẢNG CÁC BƯỚC XÁC THỰC CHI TIẾT (STEPS TO REPRODUCE) - SECTION 5.0

| # | Hành động (Action) | Dữ liệu đầu vào (Input Data) | Trạng thái tiền điều kiện | Kết quả kỳ vọng (Expected Result) |
| :---: | :--- | :--- | :--- | :--- |
| **BƯỚC 1** | Thực hiện luồng eKYC Case 1 (Thành công) của `12330` | Tài khoản Case 1 (Dữ liệu hợp lệ do KH cấp) trên App STG 190 | Đã có data eKYC thành công từ KH | Khi quay về màn hình kết quả eKYC $\rightarrow$ **Hiển thị "Thành công"**. Trạng thái đồng bộ khớp 100% với màn `K205` trên App và `AE700` trên Admin-STG. |
| **BƯỚC 2** | Thực hiện luồng eKYC Case 2 (Thất bại) của `12330` | Tài khoản Case 2 (Dữ liệu bị từ chối/không đạt) trên App STG 190 | Đã có data eKYC thất bại từ KH | Khi quay về màn hình kết quả eKYC $\rightarrow$ **Hiển thị "Thất bại"**. Trạng thái đồng bộ khớp 100% với màn `K205` trên App và `AE700` trên Admin-STG. |
| **BƯỚC 3** | Mở trực tiếp link kết quả kèm query thành công giả mạo | Mở trình duyệt điện thoại (đang đăng nhập **TK Case 2**), truy cập:<br>`https://stg.surrealdolls.com/ekyc/gmo/result?state=success&verified=true` | Trình duyệt đã đăng nhập phiên của Tài khoản Case 2 | **TUYỆT ĐỐI KHÔNG HIỂN THỊ "Thành công"**.<br>Hệ thống phải hiển thị: Báo lỗi / Hết hạn phiên / hoặc hiển thị đúng trạng thái thật ("Thất bại").<br>Kiểm tra lại trên `K205` và Admin-STG vẫn giữ nguyên trạng thái "Thất bại". |

---

## 3. CHECKLIST ẢNH BẰNG CHỨNG BẮT BUỘC (EVIDENCE CHECKLIST)

Khi thực thi kiểm tra, bắt buộc lưu đủ **5 file ảnh bằng chứng** độc lập có highlight viền 3px:

1. 📸 `evidence/SURREALDOLLS-12468/evidence_12468_step1_result_success.png`: Ảnh màn hình kết quả eKYC hiển thị "Thành công" (Bước 1).
2. 📸 `evidence/SURREALDOLLS-12468/evidence_12468_step2_result_failed.png`: Ảnh màn hình kết quả eKYC hiển thị "Thất bại" (Bước 2).
3. 📸 `evidence/SURREALDOLLS-12468/evidence_12468_step3_url_query_spoof_blocked.png`: Ảnh màn hình trình duyệt điện thoại mở link `.../ekyc/gmo/result?state=success&verified=true` KHÔNG hiện thành công (Bước 3).
4. 📸 `evidence/SURREALDOLLS-12468/evidence_12468_step3_K205_still_failed.png`: Ảnh màn hình `K205` trên App vẫn giữ trạng thái thất bại sau Bước 3.
5. 📸 `evidence/SURREALDOLLS-12468/evidence_12468_step3_admin_still_failed.png`: Ảnh màn hình Admin-STG (`AE700`) của TK Case 2 vẫn là thất bại sau Bước 3.

---

## 4. QUY TẮC NGHIỆM THU & MẪU COMMENT BACKLOG (READY-TO-USE)

Sau khi kiểm tra, tiến hành đánh giá và sử dụng mẫu comment tương ứng:

### 🟢 TRƯỜNG HỢP OK (TẤT CẢ CÁC BƯỚC ĐẠT CHUẨN)
- **Hành động:** Chuyển trạng thái sang **`完了` (Closed / Resolved)**, gán ticket cho **anh Đức**.
- **Mẫu comment Backlog:**
```markdown
【Verify STG - SURREALDOLLS-12468】: PASS (OK)
■ Môi trường:
- App STG Build 190
- Web GMO eKYC STG: https://stg.surrealdolls.com
- Admin STG: https://admin-stg.surrealdolls.com

■ Kết quả xác thực:
1. Case 1 (TK Thành công): Màn hình kết quả hiển thị "Thành công", đồng bộ đúng trạng thái trên App K205 và Admin STG.
2. Case 2 (TK Thất bại): Màn hình kết quả hiển thị "Thất bại", đồng bộ đúng trạng thái trên App K205 và Admin STG.
3. Kiểm tra bảo mật URL Query (Case 2): Mở trực tiếp link https://stg.surrealdolls.com/ekyc/gmo/result?state=success&verified=true trên trình duyệt điện thoại -> Hệ thống KHÔNG hiển thị thành công (hiển thị đúng trạng thái thật/hết hạn), K205 và Admin STG vẫn giữ nguyên trạng thái thất bại.

■ Evidence đính kèm:
- Ảnh kết quả Bước 1, Bước 2, Bước 3
- Ảnh màn hình K205 và Admin STG sau Bước 3

@Đức Em gửi anh kết quả verify OK nhé ạ!
```

---

### 🔴 TRƯỜNG HỢP NG (CÓ BƯỚC KHÔNG ĐẠT)
- **Hành động:** Chuyển trạng thái sang **`REOPEN`**, gán ticket cho **anh Đức**, đính kèm ảnh và URL đã mở.
- **Mẫu comment Backlog:**
```markdown
【Verify STG - SURREALDOLLS-12468】: FAIL (NG) - REOPEN
■ Môi trường:
- App STG Build 190 + Web eKYC STG

■ Vấn đề phát hiện:
- Khi dùng tài khoản Case 2 (thất bại) mở trực tiếp link:
  https://stg.surrealdolls.com/ekyc/gmo/result?state=success&verified=true
- Kết quả thực tế: Màn hình vẫn đọc query param và hiển thị giao diện "Thành công" (chưa chặn hiển thị theo query URL).

■ Evidence lỗi đính kèm:
- [Đính kèm ảnh chụp màn hình hiển thị sai tại Bước 3]
- URL đã mở: https://stg.surrealdolls.com/ekyc/gmo/result?state=success&verified=true

@Đức Em gửi lại anh case này bị lỗi hiển thị theo query param, nhờ anh kiểm tra lại giúp em nhé ạ!
```
