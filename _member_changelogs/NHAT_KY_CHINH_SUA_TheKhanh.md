# NHẬT KÝ CHỈNH SỬA ĐỒNG BỘ — THẾ KHÁNH

- **Phụ trách chính:** Mô hình LSTM & GRU (`NB03_lstm_gru.ipynb`), Mục `2.3.3`, `3.1c` & Biểu đồ `H4`, `H7`.
- **Cập nhật lần cuối:** Đợt 1 (`01/12/2026`) — Trạng thái tái kiểm toán tự động: 🟢 **`ĐẠT 100% (0 lỗi)`**.

- 🟢 **`[THÔNG BÁO NHANH CHO KHÁNH — CODE & MÔ HÌNH ĐÃ ĐẠT 100%]`** Toàn bộ mã nguồn (`NB03_lstm_gru.ipynb`), kết quả huấn luyện LSTM (`RMSE = 8,2998`) và GRU (`RMSE = 8,3301`), dự báo đa bước Bảng 5 (`W3_bang5_lstm_gru.csv`) cùng phát hiện độ ổn định theo tháng tốt nhất của LSTM đều đã **🟢 ĐẠT 100% — KHÔNG cần chạy lại mô hình hay sửa lại code từ đầu**. Nhóm chỉ vừa hỗ trợ đồng bộ lại duy nhất 1 bộ số `CV%` cho khớp Excel Bảng 6, vẽ lại khổ rộng 300 DPI cho hai hình `H4`, `H7` để hết đè chữ/vỡ nét và bổ sung 1 câu phân biệt `Peak GPU VRAM` với `RAM hệ thống` trước khi ghép báo cáo và làm Slide.

---

## Mục 1 — Danh sách tệp trên Drive đã được cập nhật

Để bạn nắm rõ bản mới nhất (mới hơn bản bạn đã lưu trước đó), dưới đây là các tệp liên quan đến phần của bạn đã được cập nhật đồng bộ trong Đợt 1:

1. `docs/Tuần 3/Draft_Khanh_Muc233_31c.docx` — Đồng bộ bộ số `CV%` ở đoạn `N14` sang chuẩn Bảng 6 (`2,12%`, `3,61%`, `3,83%`, `5,88%`, `6,75%`, `6,97%`), bổ sung câu phân biệt `Peak GPU VRAM` (`0,16 GB`) với `RAM hệ thống`, và thay 2 ảnh nhúng `H4`, `H7` bản mới 300 DPI khớp MD5 100%.
2. `runs/W3_h7_efficiency_stability.csv` — Cập nhật 5 giá trị `CV_pct` khớp tuyệt đối với công thức Bảng 6 trên `IS403_ThucNghiem.xlsx` (giữ nguyên hoàn toàn cột `Train_min` và `RMSE_Test`).
3. `figs/H4_actual_vs_pred.png` — Vẽ lại khổ rộng `3000 × 1320 px` (300 DPI), đưa chú thích ra ngoài phía trên để hết đè đường đồ thị.
4. `figs/H7_efficiency_stability.png` — Vẽ lại khổ rộng `2460 × 1440 px` (300 DPI) theo đúng bộ số `CV%` chuẩn Bảng 6, dùng hộp nền trắng tách offset nên 0 còn đè nét cam.
5. *(Notebook `NB03_lstm_gru.ipynb` và toàn bộ tệp dự báo `preds/B04, B05, V04, V05`, `runs/W3_*_preds.parquet` giữ nguyên 100%.)*

---

## ĐỢT 1 — Bảng đối chiếu chi tiết ĐÃ CHỈNH SỬA (01/12/2026)

| Mức độ (●) | Tệp & Vị trí | Bản cũ bạn làm | Đã chỉnh thành | Lý do dễ hiểu & Lưu ý khi làm Slide |
|:---:|---|---|---|---|
| 🔴 **Bắt buộc** | `runs/W3_h7_efficiency_stability.csv` & `Draft_Khanh` (Mục 3.1c — Đoạn N14 P11) | Dùng bộ số `CV%` từ JSON làm tròn sớm (`LSTM 2,17%`, `XGBoost 6,79%`, `GRU 5,89%`, `LR 3,89%`, `CNN-LSTM 3,70%`), lệch `0,01–0,09%` so với Excel Bảng 6 và bài của Kiên, Kiệt, Duy. | Chốt duy nhất bộ số chuẩn Bảng 6 (tính không làm tròn trung gian): **`LSTM = 2,12%`**, **`CNN-LSTM = 3,61%`**, **`LR = 3,83%`**, **`GRU = 5,88%`**, **`XGBoost = 6,75%`**, **`CNN = 6,97%`**. | Tránh thầy soi thấy cùng 1 báo cáo mà Bảng 6 ghi `2,12%` còn Mục 3.1c và Hình H7 lại ghi `2,17%`. **Lưu ý Slide:** luôn đọc bộ số chuẩn **`LSTM 2,12%`** (ổn định nhất) và **`XGBoost 6,75%`**. |
| 🔴 **Bắt buộc** | `figs/H7_efficiency_stability.png` & ảnh nhúng `image2.png` trong `Draft_Khanh` | Khổ ảnh hẹp (`936 × 831 px`), in sai 5/6 nhãn `CV%`, đường cam cắt ngang 4 nhãn số (`3.89%`, `2.17%`, `14.6`, `3.70%`), lẫn `"CV tháng (%)"` / `"CV 5 tháng (%)"`, còn tiền tố `"H7."`. | Vẽ lại khổ rộng **`2460 × 1440 px` (300 DPI)** từ CSV chuẩn Bảng 6, dấu phẩy `,`, đồng nhất `"CV 5 tháng (%)"`, bọc nền trắng tách offset (0 đè chữ), bỏ tiền tố `"H7."`, nhúng khớp MD5 100% vào Word. | H7 là biểu đồ cực đẹp để chứng minh đánh đổi tốc độ – độ ổn định trên Slide; sửa xong nhìn rất thoáng và khớp 100% Bảng 6. **Lưu ý Slide:** chèn trực tiếp từ `figs/H7_efficiency_stability.png`. |
| 🔴 **Bắt buộc** | `figs/H4_actual_vs_pred.png` & ảnh nhúng `image1.png` trong `Draft_Khanh` | Bản `figs/` cũ (`1024 × 827 px`) bị đỉnh doanh số đè lên chữ chú thích, mốc thừa `01/2018`, đơn vị `sp/ngày`; bản nhúng trong Word còn bị tụt xuống **`514 × 416 px` (150 DPI)** vỡ nét. | Vẽ lại khổ ngang rộng **`3000 × 1320 px` (300 DPI)**, đưa chú thích ra ngoài phía trên, bỏ mốc `01/2018`, đổi nhãn `Doanh số (sản phẩm/ngày)`, giảm độ dày nét Thực tế để thấy rõ 3 đường mô hình, nhúng khớp MD5 100% vào Word. | Hết hoàn toàn lỗi vỡ ảnh 150 DPI và đè chữ khi in A4 hay chiếu màn hình 16:9. **Lưu ý Slide:** chèn trực tiếp từ `figs/H4_actual_vs_pred.png`. |
| 🟡 **Nên chỉnh** | `Draft_Khanh_Muc233_31c.docx` (Mục 3.1c — Đoạn P10 về tài nguyên Bảng 6) | Chỉ nêu thời gian chạy `24,93 phút` (LSTM) và `14,60 phút` (GRU), chưa giải thích rõ sự khác biệt bản chất của mức bộ nhớ `0,16 GB` so với `1,26–2,40 GB` của 4 mô hình kia. | Thêm 1 câu nhấn mạnh rõ: mức **`0,16 GB`** của LSTM và GRU tại Bảng 6 là **Peak GPU VRAM đo bằng `nvidia-smi`**, khác bản chất với **RAM hệ thống (`1,26–2,40 GB`)** của 4 mô hình còn lại nên không so trực tiếp trên cùng một thang đo. | Chặn trước câu hỏi bẫy *"tại sao LSTM/GRU nhẹ hơn CNN tới 15 lần?"*. **Lưu ý Slide:** nếu đưa cột Bộ nhớ Bảng 6 lên Slide, nhớ ghi chú nhỏ `(*Peak GPU VRAM)` cho LSTM/GRU. |

---

## Mục 3 — Các câu hỏi thầy dễ hỏi xoáy đúng phần của bạn (kèm gợi ý trả lời nhanh)

### Câu 1: *"Thầy thấy `CV%` của LSTM có chỗ trong log JSON cũ ghi `2,17%` (XGBoost `6,79%`), còn trên Bảng 6 và Hình H7 mới lại ghi `2,12%` (XGBoost `6,75%`). Vì sao có độ lệch nhỏ này và nhóm chọn số nào làm chuẩn?"*
- **Gợi ý trả lời (3–4 câu):**
  Dạ độ chênh `0,01–0,09` điểm phần trăm này hoàn toàn do **thứ tự làm tròn số trung gian** chứ không phải do khác dự báo ạ. Trong hàm lưu JSON ban đầu, code đã làm tròn sớm độ lệch chuẩn (`0,1760 → 0,18`) và trung bình 5 tháng (`8,2977 → 8,30`) rồi mới chia nên ra `0,18 / 8,30 = 2,17%` (tương tự XGBoost ra `6,79%`). Ngược lại, công thức `STDEV.S / AVERAGE` trên **Bảng 6** giữ nguyên độ chính xác số thực trước khi làm tròn bước cuối nên cho **`2,12%`** cho LSTM và **`6,75%`** cho XGBoost — khớp sát kết quả tính thẳng từ tệp Parquet gốc (`2,1210%` và `6,7539%`). Tuân thủ nguyên tắc không làm tròn ở bước trung gian, nhóm đã chốt duy nhất bộ số **Bảng 6 (`LSTM 2,12%` ổn định nhất)** xuyên suốt báo cáo và Hình H7.

### Câu 2: *"Trong Bảng 6, tại sao CNN tốn `2,4 GB` bộ nhớ mà LSTM và GRU chỉ tốn `0,16 GB`? Và vì sao số tham số `LSTM = 12.193`, `GRU = 24.641` của nhóm khác bài báo gốc (`7.435` và `32.791`)?"*
- **Gợi ý trả lời (3–4 câu):**
  Dạ LSTM và GRU không hề nhẹ hơn 15 lần đâu ạ, mà do hai nhánh đo trên hai loại bộ nhớ khác nhau đã được ghi chú rõ ở **Bảng 6**: `1,26–2,40 GB` của LR, XGBoost, CNN, CNN-LSTM là **RAM hệ thống** của cả tiến trình Python, còn **`0,16 GB` (`~163 MiB`)** của LSTM và GRU là **đỉnh bộ nhớ riêng trên card đồ họa (`Peak GPU VRAM`)** đo bằng `nvidia-smi` khi nạp từng batch `64` mẫu. Về số lượng tham số, theo công thức chuẩn của `LSTM(32) → Dense(1)` là $4 \times 32 \times (d + 32 + 1) + 33 = 128(d + 33) + 33$: với đầu vào $d = 62$ của nhóm ta thu được đúng **`12.193`** tham số. Thử giải ngược con số `7.435` của bài báo gốc ra $d = (7.435 - 33)/128 - 33 = 24,83$ (lẻ thập phân, không phải số nguyên!), chứng minh bài báo gốc ghi nhầm kiến trúc hoặc số tham số.

### Câu 3: *"Các em đặt tối đa `100 epoch` nhưng GRU dừng tốt nhất ngay ở `best_epoch = 2`, LSTM ở `best_epoch = 10`. Mới học 2 vòng đã dừng thì có bị underfitting (chưa kịp học) không?"*
- **Gợi ý trả lời (3–4 câu):**
  Dạ tập học `Learn 80%` của nhóm rất lớn gồm `669.000` mẫu với `batch_size = 64`, tức là chỉ **1 epoch mạng đã thực hiện hơn `10.450` bước cập nhật trọng số** (tương đương hàng trăm epoch trên bộ dữ liệu nhỏ). Vì 500 chuỗi bán lẻ có quy luật chu kỳ tuần rất đồng nhất nên chỉ sau `2–10` epoch (tức `20.000–100.000` bước cập nhật) hàm mất mát trên tập kiểm định đã chạm đáy. Tuy nhiên, riêng **GRU** có `64 units` (`24.641` tham số, gấp đôi LSTM `32 units`) nên khớp rất nhanh vào mặt bằng doanh số thấp 2013–2016 ngay tại **`best_epoch = 2`**, khiến khi sang tập Test cuối 2017 có xu hướng tăng trưởng thì GRU có độ chệch âm lớn nhất (`Bias = −1,16`, `RMSE = 8,33`) và xếp thứ 5 (**Bảng 1**).

---

## Mục 4 — Việc bạn cần làm tiếp theo

- **Đọc lướt bảng Đợt 1 để nắm bộ số `CV%` chốt mới (`LSTM 2,12%`, `CNN-LSTM 3,61%`, `LR 3,83%`, `GRU 5,88%`, `XGBoost 6,75%`, `CNN 6,97%`)** và **KHÔNG tải đè bản Word/CSV/ảnh cũ từ máy cá nhân lên Drive** kẻo làm mất các bản đã đồng bộ sạch lỗi.
- **Chuẩn bị nội dung ngắn gọn cho khâu làm Slide thuyết trình** xoay quanh hai hình đã vẽ mới cực đẹp là `figs/H4_actual_vs_pred.png`, `figs/H7_efficiency_stability.png` và 3 câu hỏi phản biện ở Mục 3.

*(Ghi chú cập nhật dần: Sau khi nhóm hợp nhất báo cáo 12–15 trang và hoàn thiện Slide, mọi điều chỉnh phát sinh liên quan đến phần của bạn sẽ được nối tiếp vào mục **`## ĐỢT 2`** ngay bên dưới.)*
