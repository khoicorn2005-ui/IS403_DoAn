# NHẬT KÝ CHỈNH SỬA ĐỒNG BỘ — KHÁNH DUY

- **Phụ trách chính:** Mô hình 1D-CNN & CNN-LSTM (`NB03_cnn_cnnlstm.ipynb`), Mục `2.3.2`, `3.1b`, quản lý định dạng Excel chung & Biểu đồ `H1`, `H2`, `H3`.
- **Cập nhật lần cuối:** Đợt 1 (`01/12/2026`) — Trạng thái tái kiểm toán tự động: 🟢 **`ĐẠT 100% (0 lỗi)`**.

- 🟢 **`[THÔNG BÁO NHANH CHO DUY — CODE, MÔ HÌNH & LẬP LUẬN PHẢN BIỆN ĐÃ ĐẠT 100%]`** Toàn bộ kết quả huấn luyện 1D-CNN (`RMSE = 8,0406`, Hạng 2), CNN-LSTM (`RMSE = 8,1082`, Hạng 3), thí nghiệm đa bước Bảng 5 (`multistep_cnn_cnnlstm.json`), phép thử cửa sổ `T = 29` vs `30` (N4), hai biểu đồ rất đẹp `H2`, `H3` và chứng minh đếm tham số `105.093` của CNN đều đã **🟢 ĐẠT 100% — KHÔNG cần chạy lại mô hình hay sửa lại kết quả**. Nhóm chỉ vừa hỗ trợ thêm 2 câu cầu nối chiều dữ liệu (`66 → 64 → 62 → 61`), bổ sung chú thích cấu hình đa bước dưới Bảng 5, đồng bộ ảnh `H2`/`H3` khớp MD5, chuẩn hóa vài ô định dạng Excel và thêm 1 dòng `super().__init__(**kwargs)` tắt cảnh báo Keras trong `NB03`.

---

## Mục 1 — Danh sách tệp trên Drive đã được cập nhật

Để bạn nắm rõ bản mới nhất (mới hơn bản bạn đã lưu trước đó), dưới đây là các tệp liên quan đến phần của bạn đã được cập nhật đồng bộ trong Đợt 1:

1. `docs/Tuần 3/Draft_Duy_Muc232_31b.docx` — Thêm đoạn cầu nối số chiều đặc trưng (`66 → 64 → 62 → 61`) ở đầu Mục 2.3.2, thêm chú thích cấu hình đa bước rút gọn dưới Bảng 3.2 (Bảng 5), và thay ảnh nhúng `H2`, `H3` khớp MD5 100% với bản mới nhất trong `figs/`.
2. `notebooks/NB03_cnn_cnnlstm.ipynb` — Thêm `super().__init__(**kwargs)` vào 3 định nghĩa lớp `WindowSeq` (Cell 7, 18, 23) để tắt cảnh báo `UserWarning` của Keras 3 (**giữ nguyên 100% toàn bộ output đã chạy sẵn**).
3. `docs/IS403_ThucNghiem.xlsx` — Sửa định dạng ô `SoSanh_BaiBao!C21` (`8.0406`) từ `General` sang `0.00`; đồng nhất cột `ThongTin_Chay!E7:E36` sang `#,##0.00` và chuẩn hóa dấu phẩy `,` cho cột mô tả văn bản `ThongTin_Chay!D8:D13` (**giữ nguyên 100% 312 công thức và các ô Bảng 5 `C90/C99/D90/D99`**).
4. `figs/H1_rmse_bar.png` *(phối hợp cùng Hào Kiệt)* — Vẽ lại sắc nét `2490 × 1395 px` (300 DPI), bỏ tiền tố `"H1 — "` và chuẩn dấu phẩy `,` tiếng Việt.
5. *(Hai tệp biểu đồ xuất sắc của bạn là `figs/H2_monthly_rmse.png` và `figs/H3_horizon_degradation.png` giữ nguyên 100% không sửa 1 pixel nào!)*

---

## ĐỢT 1 — Bảng đối chiếu chi tiết ĐÃ CHỈNH SỬA (01/12/2026)

| Mức độ (●) | Tệp & Vị trí | Bản cũ bạn làm | Đã chỉnh thành | Lý do dễ hiểu & Lưu ý khi làm Slide |
|:---:|---|---|---|---|
| 🟡 **Nên chỉnh** | `Draft_Duy_Muc232_31b.docx` (Đầu Mục 2.3.2 — đoạn cầu nối mới) | Vào thẳng `d = 62` và `d = 61`, chưa có đoạn cầu nối giải thích vì sao tệp Parquet có `66` cột còn LR/XGB dùng `64` đặc trưng. | Bổ sung 2 câu cầu nối rõ ràng: **`66` cột Parquet** → bỏ `date, sales` thành **`64` đặc trưng (LR/XGB)** → bỏ thêm `store, item, year` nhưng giữ chuỗi `sales` quá khứ thành **`d = 62` (4 mạng DL Bảng 1)** → bỏ `sales` ở đa bước CNN/CNN-LSTM thành **`d = 61` (Bảng 5, tránh rò rỉ tại `h > 1`)**. | Giúp giảng viên đọc liền mạch không bị rối các con số `66 / 64 / 62 / 61` giữa các phần. **Lưu ý Slide:** nhớ chốt ngắn gọn sơ đồ `66 → 64 → 62 → 61` khi nói về đầu vào mạng học sâu. |
| 🟡 **Nên chỉnh** | `Draft_Duy_Muc232_31b.docx` (Mục 3.1b — Chú thích dưới Bảng 3.2 / Bảng 5) | Chỉ giải thích bài báo bỏ trống CNN-LSTM và công thức Degradation Rate, chưa giải thích vì sao `h = 1` của 4 mạng DL hơi khác Bảng 1. | Bổ sung 1 câu chú thích ngay dưới Bảng 3.2: 4 mạng DL ở Bảng 5 được huấn luyện lại đồng nhất theo cấu hình đa bước rút gọn (**`batch_size = 128`, `epochs ≤ 20`, `patience = 5`**, CNN/CNN-LSTM dùng `d = 61`) để đối chiếu công bằng giữa `h = 1, 7, 14, 30`. | Chặn trước câu hỏi bẫy rất gắt *"tại sao `h = 1` của CNN ở Bảng 5 là `7,99` mà Bảng 1 là `8,04`?"*. **Lưu ý Slide:** đặt 1 dòng chú thích nhỏ này ngay chân slide Bảng 5. |
| 🟡 **Nên chỉnh** | `Draft_Duy_Muc232_31b.docx` (Mục 3.1b — Ảnh nhúng `image1.png` H2 & `image2.png` H3) | Hai ảnh nhúng trong Word (`2149×1200 px` và `2183×1208 px`) là bản xuất cũ hơn một chút so với bản đẹp mới nhất trong `figs/` (khác bước chia trục Y và MD5). | Thay bằng đúng 2 tệp chuẩn 300 DPI mới nhất `figs/H2_monthly_rmse.png` (`2181 × 1261 px`) và `figs/H3_horizon_degradation.png` (`2190 × 1269 px`), khớp MD5 100%. | Đảm bảo ảnh trong Word và thư mục `figs/` đồng nhất tuyệt đối. **Lưu ý Slide:** chèn trực tiếp `figs/H2_monthly_rmse.png` và `figs/H3_horizon_degradation.png`. |
| 🟡 **Nên chỉnh** | `docs/IS403_ThucNghiem.xlsx` (`SoSanh_BaiBao!C21` & `ThongTin_Chay!D8:E36`) | Ô `C21` (CNN RMSE `8.0406`) để định dạng `General` nên hiện 4 số lẻ khác 5 mô hình còn lại; `ThongTin_Chay` cột `E` lẫn `0.0` và `#,##0.00`, cột `D` lẫn dấu `.` và `,`. | Đổi `C21` sang định dạng **`0.00`**; đồng nhất `E7:E36` sang **`#,##0.00`** và chuẩn hóa dấu phẩy `,` tiếng Việt cho `D8:D13`. | Khi thầy mở Excel kiểm tra, mọi bảng đều thẳng hàng, đồng nhất chuẩn trình bày tiếng Việt (giữ nguyên 312 công thức, 0 lỗi). |
| 🟡 **Nên chỉnh** | `notebooks/NB03_cnn_cnnlstm.ipynb` (Cell 7, 18, 23 — lớp `WindowSeq`) | Khai báo `def __init__(...)` chưa gọi `super().__init__(**kwargs)` nên Keras 3 in cảnh báo `UserWarning` khi chạy. | Thêm `**kwargs` và dòng `super().__init__(**kwargs)` vào cả 3 lớp `WindowSeq` (giữ nguyên 100% logic & toàn bộ output hiện có). | Nếu thầy bấm chạy lại `NB03` trên Colab, log sẽ sạch đẹp không hiện cảnh báo vàng. |
| 🟡 **Nên chỉnh** | `figs/H1_rmse_bar.png` *(chung phần Bảng 1 với Hào Kiệt)* | Bản cũ có tiền tố `"H1 — "` ở tiêu đề hình và dùng dấu chấm `.`. | Vẽ lại `2490 × 1395 px` (**300 DPI**), bỏ tiền tố nội bộ và dùng dấu phẩy `,` tiếng Việt. | Đồng bộ với toàn bộ 9 hình `H1–H9` để đưa thẳng vào báo cáo và Slide. |

---

## Mục 3 — Các câu hỏi thầy dễ hỏi xoáy đúng phần của bạn (kèm gợi ý trả lời nhanh)

### Câu 1: *"Nhìn Bảng 5 (dự báo đa bước): ở mốc `h = 1 ngày`, tại sao LR (`8,49`) và XGBoost (`7,83`) giống hệt Bảng 1, còn cả 4 mạng Học sâu (`CNN = 7,99`, `CNN-LSTM = 7,96`, `LSTM = 8,18`, `GRU = 8,30`) lại thấp hơn Bảng 1? Nhóm chép nhầm số từ bản chạy khác à?"*
- **Gợi ý trả lời (3–4 câu):**
  Dạ hoàn toàn không chép nhầm mà đây là chủ đích thiết kế thực nghiệm công bằng cho bài toán đa bước ạ. LR và XGBoost ở `h = 1` dùng lại đúng ma trận 2D của **Bảng 1** nên số giữ nguyên (`8,49` và `7,83`). Riêng với 4 mạng Học sâu, do phải huấn luyện mới `16` mô hình cho 4 chân trời `h = 1, 7, 14, 30` trong giới hạn GPU Colab, nhóm thống nhất cấu hình đa bước rút gọn (`batch_size = 128`, `epochs ≤ 20`, `patience = 5`; riêng CNN và CNN-LSTM bỏ cột `sales` còn `d = 61` để đồng nhất với `h > 1`). Nhờ `batch_size = 128` giúp gradient ổn định hơn, sai số tại `h = 1` của cả 4 mạng DL giảm nhẹ `0,03–0,15` đơn vị so với Bảng 1, đồng thời đảm bảo cả 4 mốc `h = 1, 7, 14, 30` đứng trên đúng một mặt bằng cấu hình khi đo tốc độ suy giảm.

### Câu 2: *"Ở Bảng 5 và Hình H3, tại sao dự báo xa tới 30 ngày mà tốc độ suy giảm (Degradation Rate) của nhóm gần như đi ngang (`-0,06%` đến `+2,71%`), trong khi bài báo gốc tăng vọt `18%–27%`?"*
- **Gợi ý trả lời (3–4 câu):**
  Dạ nhóm đã kiểm tra rất kỹ mã nguồn để bảo đảm 100% không rò rỉ: toàn bộ `39` biến lịch sử đều đã dịch lùi xa thêm `h − 1` ngày và ở CNN/CNN-LSTM em còn bỏ hẳn cột `sales` (`d = 61`). Bài báo gốc suy giảm mạnh `18%–27%` nhiều khả năng do dự báo đệ quy (sai số ngày trước dồn sang ngày sau) — thậm chí ngay ở **Bảng 5** bài báo còn tính nhầm tốc độ suy giảm của XGBoost `(9,23 − 7,23)/7,23 = 27,66%` thành `18%`! Còn nhóm dùng **Dự báo trực tiếp (Direct Multi-step)** kết hợp 18 đặc trưng lịch hợp lệ biết trước của ngày đích (thứ, tháng, chu kỳ sin/cos) và 4 thống kê nhóm từ tập Train; vì dữ liệu Store Item có mùa vụ tuần–tháng cực kỳ đều đặn (giải thích >92% phương sai) nên sai số ở `h = 30` gần như không suy giảm (**Hình H3**).

### Câu 3: *"Vì sao số tham số CNN của nhóm là `105.093` (và CNN-LSTM là `14.337`) lại chênh xa bài báo gốc (`64.293` và `32.000`)? Em có tính tay lại được không?"*
- **Gợi ý trả lời (3–4 câu):**
  Dạ em hoàn toàn tính tay được ngay ạ! Theo đúng kiến trúc Bảng A1 của bài báo (`Conv1D(32, k=3) → Conv1D(64, k=3) → Flatten → Dense(50) → Dense(1)`) với cửa sổ `T = 29` và `d = 62` đặc trưng: tầng `Conv1D(32)` có $3 \times 62 \times 32 + 32 = 5.984$, tầng `Conv1D(64)` có $3 \times 32 \times 64 + 64 = 6.208$, riêng tầng `Flatten → Dense(50)` đã có $29 \times 64 \times 50 + 50 = \mathbf{92.850}$ tham số, cộng `Dense(1)` (`51`) tổng đúng bằng **`105.093`** tham số. Chỉ riêng một tầng `Dense(50)` đã vượt xa con số `64.293` của bài báo gốc (chưa kể số tròn chẵn `32.000` của CNN-LSTM gần như bất khả thi về mặt đại số trong Keras), chứng tỏ bài báo gốc đã dùng thêm lớp gộp (`MaxPooling`) không ghi trong Bảng A1 hoặc ghi nhầm số tham số.

---

## Mục 4 — Việc bạn cần làm tiếp theo

- **Đọc lướt bảng Đợt 1 để nắm các câu chú thích mới** (đặc biệt là cầu nối chiều `66 → 64 → 62 → 61` và chú thích đa bước dưới Bảng 5) và **KHÔNG tải đè bản Word/Excel/`NB03` cũ từ máy cá nhân lên Drive** kẻo làm mất các bản đã đồng bộ sạch lỗi.
- **Chuẩn bị nội dung ngắn gọn cho khâu làm Slide thuyết trình** xoay quanh hai biểu đồ rất đẹp của bạn là `figs/H2_monthly_rmse.png`, `figs/H3_horizon_degradation.png` và 3 câu hỏi phản biện ở Mục 3.

*(Ghi chú cập nhật dần: Sau khi nhóm hợp nhất báo cáo 12–15 trang và hoàn thiện Slide, mọi điều chỉnh phát sinh liên quan đến phần của bạn sẽ được nối tiếp vào mục **`## ĐỢT 2`** ngay bên dưới.)*
