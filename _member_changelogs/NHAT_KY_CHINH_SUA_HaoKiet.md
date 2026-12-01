# NHẬT KÝ CHỈNH SỬA ĐỒNG BỘ — HÀO KIỆT

- **Phụ trách chính:** Mô hình cổ điển LR & XGBoost (`NB02`), Mở rộng Rossmann (`NB06`), Mục `2.3.1`, `3.1a`, `3.4` & Biểu đồ `H1`, `H8`.
- **Cập nhật lần cuối:** Đợt 1 (`01/12/2026`) — Trạng thái tái kiểm toán tự động: 🟢 **`ĐẠT 100% (0 lỗi)`**.

- 🟢 **`[THÔNG BÁO NHANH CHO KIỆT — CODE & MÔ HÌNH ĐÃ ĐẠT 100%]`** Toàn bộ mã nguồn (`NB02_mo_hinh_co_dien.ipynb`, `NB06_rossmann_xgboost.ipynb`), kết quả chạy mô hình LR/XGBoost (Hạng 1 tuyệt đối `RMSE = 7,8255`), kiểm chứng lặp `XG1–XG5` và thực nghiệm mở rộng Rossmann (`RMSE = 840,16`) của bạn đã **🟢 ĐẠT 100% — KHÔNG cần chạy lại mô hình hay sửa lại code từ đầu**. Nhóm chỉ vừa hỗ trợ chỉnh đồng bộ vài chi tiết thời gian chạy Rossmann, câu giải trình số dò tham số cũ, lỗi chính tả nhỏ và thay lại ảnh `H8` chuẩn 300 DPI để khớp tuyệt đối với 4 thành viên còn lại trước khi ghép báo cáo và làm Slide.

---

## Mục 1 — Danh sách tệp trên Drive đã được cập nhật

Để bạn nắm rõ bản mới nhất (mới hơn bản bạn đã lưu trước đó), dưới đây là các tệp liên quan đến phần của bạn đã được cập nhật đồng bộ trong Đợt 1:

1. `docs/Tuần 3/Draft_Kiet_Muc231_31a_34.docx` — Cập nhật thời gian Rossmann (`0,3943` / `0,6530` phút), giải trình số `7,2382`, chuẩn hóa thuật ngữ `Validation`, sửa chính tả `"kếts quả"`, bổ sung chú thích dưới Hình H8 và thay ảnh nhúng `H8` chuẩn 300 DPI.
2. `docs/IS403_ThucNghiem.xlsx` — Cập nhật thời gian Rossmann tại `SoSanh_BaiBao!F185:F187` và `ThongTin_Chay!E13`, nhập đủ 4 chữ số gốc cho `C15` (`8,4899`) và `C18` (`7,8255`) (giữ hiển thị `0.00`).
3. `figs/H1_rmse_bar.png` *(phối hợp cùng Khánh Duy)* — Vẽ lại sắc nét `2490 × 1395 px` (300 DPI), bỏ tiền tố nội bộ `"H1 — "` và đồng nhất dấu phẩy `,` tiếng Việt.
4. *(Giữ nguyên 100% tệp gốc `figs/H8_rossmann_fi.png` chuẩn `2968 × 2068 px`, 300 DPI — chỉ nhúng lại đúng tệp gốc này vào Word cho khớp MD5 100%; hai notebook `NB02` và `NB06` giữ nguyên hoàn toàn.)*

---

## ĐỢT 1 — Bảng đối chiếu chi tiết ĐÃ CHỈNH SỬA (01/12/2026)

| Mức độ (●) | Tệp & Vị trí | Bản cũ bạn làm | Đã chỉnh thành | Lý do dễ hiểu & Lưu ý khi làm Slide |
|:---:|---|---|---|---|
| 🔴 **Bắt buộc** | `docs/IS403_ThucNghiem.xlsx` (`SoSanh_BaiBao!F185:F187`, `ThongTin_Chay!E13`) & `Draft_Kiet` (Mục 3.4 — Bảng 2 & Đoạn P28) | XGBoost thuần thời gian = `0,2662` phút; XGBoost + ngoại sinh = `0,5622` phút (câu nhận xét ghi `"khoảng 0,56 phút"`); tổng thời gian = `0,83` phút. | Khớp 100% `NB06` Cell 8–9: LR = `0,0042` (`0.0000`), XGBoost thuần thời gian = **`0,3943`** phút, XGBoost + ngoại sinh = **`0,6530`** phút (câu nhận xét sửa thành **`"khoảng 0,65 phút"`**), tổng = **`1,05`** phút. | Số cũ là từ lần chạy nháp trước đó; khi thầy mở `NB06` đối chiếu sẽ thấy ngay `0,3943` và `0,6530`. **Lưu ý Slide:** luôn ghi **`0,65 phút`** (so với `18,50 phút` bài báo gốc). |
| 🔴 **Bắt buộc** | `Draft_Kiet_Muc231_31a_34.docx` (Mục 2.3.1, Đoạn P08) | Nêu cấu hình 8 trong khảo sát 30 lượt đạt `RMSE trung bình 7,2382`, chưa giải thích bối cảnh chạy nên dễ mâu thuẫn với mốc `8,5474` Fold 3 ở Mục 3.1a. | Bổ sung 1 câu giải trình rõ: khảo sát 30 lượt (`7,2382`) thuộc giai đoạn tiền kiểm chứng **trước khi cập nhật Causal STL một phía**, còn lần chạy chính thức B02 trên `feat_full_v2` giữ nguyên cấu hình chuẩn Bảng A1 của bài báo. | Giúp chặn trước câu hỏi bắt bẻ vì sao dò tham số ra `7,2382` mà xuống Mục 3.1a Fold 3 lại là `8,5474`. **Lưu ý Slide:** không cần nhấn mạnh số `7,2382`, tập trung vào cấu hình chuẩn B02 (`RMSE = 7,83`). |
| 🔴 **Bắt buộc** | `Draft_Kiet_Muc231_31a_34.docx` (Mục 3.4 — Ảnh Hình H8 `word/media/image1.png`) | Ảnh nhúng trong Word bị nén giảm kích thước còn `2047 × 1426 px` và mất thông tin `DPI = None` (khác MD5 tệp gốc). | Thay trực tiếp bằng tệp gốc `figs/H8_rossmann_fi.png` (`2968 × 2068 px`, chuẩn **300 DPI**, khớp MD5 100%). | Đảm bảo khi in PDF báo cáo và phóng to chiếu Slide, chữ tên 20 đặc trưng Rossmann sắc nét tuyệt đối. **Lưu ý Slide:** chèn trực tiếp từ `figs/H8_rossmann_fi.png`. |
| 🟡 **Nên chỉnh** | `Draft_Kiet_Muc231_31a_34.docx` (Mục 3.4 — Đoạn P26, P30 & Chú thích H8 P32) | (1) Gọi 6 tuần cuối Rossmann là `"tập kiểm thử (Test)"`; (2) Sót lỗi gõ `"kếts quả"`; (3) Chưa giải thích tên biến mã hóa `PromoInterval_nan`, `StateHoliday_0` dưới Hình H8. | (1) Đổi thành **"tập kiểm định/đánh giá 6 tuần cuối (Validation)"** khớp `NB06` & bài báo gốc; (2) Sửa thành **`"kết quả"`**; (3) Thêm chú thích giải thích 2 biến mã hóa ngay dưới Hình H8. | Đồng nhất thuật ngữ giữa code và báo cáo, tránh thầy hỏi ý nghĩa ký hiệu `_nan` và `_0` từ hàm `get_dummies`. **Lưu ý Slide:** gọi nhất quán là tập đánh giá 6 tuần cuối (`40.282` dòng). |
| 🟡 **Nên chỉnh** | `docs/IS403_ThucNghiem.xlsx` (`SoSanh_BaiBao!C15, C18`) | Nhập giá trị làm tròn 2 số `8.49` (LR) và `7.83` (XGBoost), làm công thức Excel tính mức giảm RMSE ra `7,77%` thay vì `7,83%`. | Nhập đủ 4 chữ số gốc **`8.4899`** và **`7.8255`** (giữ nguyên hiển thị `0.00`). | Giúp tỷ lệ giảm RMSE của XGBoost so với LR (**`7,83%`**) và so với bài báo (**`-1,57%`**) khớp 100% giữa Excel và bản viết của bạn. |
| 🟡 **Nên chỉnh** | `figs/H1_rmse_bar.png` *(chung phần Bảng 1 với Khánh Duy)* | Bản cũ (`2489 × 1394 px`) có tiền tố `"H1 — "` ở tiêu đề hình và dùng dấu chấm thập phân `.`. | Vẽ lại `2490 × 1395 px` (**300 DPI**), bỏ tiền tố nội bộ `"H1 — "` và đồng nhất dấu phẩy `,` tiếng Việt (`8,49`; `7,83`…). | Đồng bộ phong cách sạch đẹp xuyên suốt 9 hình `H1–H9`. **Lưu ý Slide:** lấy trực tiếp `figs/H1_rmse_bar.png` để minh họa Bảng 1. |

---

## Mục 3 — Các câu hỏi thầy dễ hỏi xoáy đúng phần của bạn (kèm gợi ý trả lời nhanh)

### Câu 1: *"Sang bộ dữ liệu mở rộng Rossmann hơn 1 triệu dòng, tại sao nhóm lại tự ý xóa cột số lượng khách hàng `Customers` và bỏ hết các ngày đóng cửa? Giữ lại cột `Customers` chắc chắn `R²` sẽ cao hơn nhiều chứ?"*
- **Gợi ý trả lời (3–4 câu):**
  Dạ đúng là nếu giữ cột `Customers` thì `R²` sẽ vọt lên gần `0,98`, nhưng mô hình đó không dùng được ngoài thực tế vì khi cửa hàng lập kế hoạch đặt hàng cho tuần sau, họ không thể biết trước sẽ có bao nhiêu khách bước vào tiệm. Trong `NB06`, em đã đặt lệnh kiểm tra cứng loại bỏ `Customers` để chống rò rỉ biến đồng thời, đồng thời lọc bỏ các ngày đóng cửa (`Open = 0`, giữ lại `844.338` bản ghi mở cửa của `1.115` cửa hàng) vì ngày đóng cửa doanh số chắc chắn bằng 0, đưa vào chỉ làm loãng sai số giả tạo. Ngay cả trong điều kiện thực tế chặt chẽ đó, bổ sung các biến ngoại sinh hợp lệ biết trước như `Promo` và lịch nghỉ lễ (**Hình H8**) vẫn giúp XGBoost giảm **`33,44%`** RMSE so với mô hình tuyến tính (`1.262,17` xuống **`840,16`**, khớp `99,88%` mốc `841,20` của bài báo) chỉ trong **`0,65 phút`** (so với `18,50 phút` bài báo gốc).

### Câu 2: *"Người ta thường nghĩ Học sâu (Deep Learning) mạnh hơn học máy cổ điển. Tại sao trong bài của nhóm, XGBoost lại thắng sạch cả 4 mạng Học sâu mà thời gian chạy chỉ mất khoảng 1 phút?"*
- **Gợi ý trả lời (3–4 câu):**
  Dạ Học sâu mạnh nhất trên dữ liệu phi cấu trúc (ảnh, văn bản, âm thanh), còn trên dữ liệu kinh doanh dạng bảng khi nhóm đã xây dựng sẵn **`64` đặc trưng** giàu thông tin (28 biến trễ `lag_1..lag_28`, trung bình trượt, Causal STL và mã cửa hàng/mặt hàng), các cây quyết định của XGBoost chia cắt ngưỡng phi tuyến sắc bén hơn hẳn. Ngược lại, 4 mạng Học sâu phải học lại trên cửa sổ trượt 3D chuẩn hóa (`29 ngày × 62 chiều`) và chịu hiệu ứng làm mượt của hàm mất mát MSE/Dropout nên hay dự báo hụt ở các đỉnh cuối tuần. Kết quả **Bảng 1 (`H1`)** và kiểm định **Bảng 3 (`H9`)** xác nhận XGBoost đứng Hạng 1 tuyệt đối (`RMSE = 7,83`, `R² = 0,9332`, vượt hạng nhì CNN `8,04` với $p_{\text{Holm}} < 0,0001$) mà chỉ tốn **`1,05 phút`** trên CPU so với `14,6–24,9 phút` GPU của các mạng Học sâu.

### Câu 3: *"Nếu bây giờ thầy yêu cầu mở Google Colab chạy lại trực tiếp `NB02` hoặc `NB06` ngay tại lớp thì kết quả có ra y hệt báo cáo không?"*
- **Gợi ý trả lời (3–4 câu):**
  Dạ em hoàn toàn sẵn sàng chạy lại trực tiếp trên lớp ạ! Vì cả **Linear Regression (`B01`)**, **XGBoost (`B02`)** và **Rossmann (`NB06`)** đều chạy trên CPU với hạt giống cố định `SEED = 42`, thời gian chạy lại chỉ mất từ vài giây đến **`1,05 phút`** và cho ra con số **khớp 100% đến chữ số thập phân thứ 4**. Nhóm cũng đã chủ động chạy kiểm chứng lặp 5 lần liên tiếp (`XG1–XG5`) trên Fold 3 trong `NB02` và xác nhận độ lệch giữa các lần chạy bằng đúng `0,0`.

---

## Mục 4 — Việc bạn cần làm tiếp theo

- **Đọc lướt bảng Đợt 1 để nắm các con số đã đồng bộ** (đặc biệt nhớ mốc thời gian Rossmann mới là **`0,3943` / `0,6530` / tổng `1,05 phút`**) và **KHÔNG tải đè bản Word/Excel cũ từ máy cá nhân lên Drive** để tránh làm mất các bản đã đồng bộ sạch lỗi.
- **Chuẩn bị nội dung ngắn gọn cho khâu làm Slide thuyết trình** xoay quanh Hình `figs/H1_rmse_bar.png`, `figs/H8_rossmann_fi.png` và 3 câu hỏi phản biện ở Mục 3 (ưu tiên ít chữ, nổi bật con số `RMSE = 7,83`, giảm `33,44%` trên Rossmann trong `0,65 phút`).

*(Ghi chú cập nhật dần: Sau khi nhóm hợp nhất báo cáo 12–15 trang và hoàn thiện Slide, mọi điều chỉnh phát sinh liên quan đến phần của bạn sẽ được nối tiếp vào mục **`## ĐỢT 2`** ngay bên dưới.)*
