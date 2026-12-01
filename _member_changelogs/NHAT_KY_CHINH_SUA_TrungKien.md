# NHẬT KÝ CHỈNH SỬA ĐỒNG BỘ — TRUNG KIÊN

- **Phụ trách chính:** Dữ liệu & chống rò rỉ (`NB01`, `utils.py`, Causal STL một phía, đối chứng N3), Kiểm định thống kê Bảng 3 (`NB04`), Mục `2.1`, `2.2`, `3.2` & Biểu đồ `H9`.
- **Cập nhật lần cuối:** Đợt 1 (`01/12/2026`) — Trạng thái tái kiểm toán tự động: 🟢 **`ĐẠT 100% (0 lỗi)`**.

- 🟢 **`[THÔNG BÁO NHANH CHO KIÊN — CODE & KẾT QUẢ KIỂM ĐỊNH ĐÃ ĐẠT 100%]`** Toàn bộ hạ tầng đặc trưng chống rò rỉ (`utils.py`, 3 tệp Parquet `913.000 dòng × 66 cột` không có `NaN/Inf`, **Causal STL một phía** chuẩn xác toán học với sai số $\le 1,5 \times 10^{-5}$), thí nghiệm đối chứng N3 và toàn bộ tính toán kiểm định thống kê 7 cặp trên 500 chuỗi (`NB04`, `bang3_kiem_dinh_2111.csv` khớp 100% đến từng chữ số) của bạn đã **🟢 ĐẠT 100% — KHÔNG cần chạy lại mô hình hay sửa lại logic code từ đầu**. Nhóm chỉ vừa hỗ trợ chỉnh đồng bộ vài câu chữ diễn đạt (`28` cột `lag_1..lag_28`, bỏ cụm *"biến độ trễ đích"*), chuẩn hóa ký hiệu `p-value < 0,0001`, quy tắc viết hoa tiêu đề và vẽ lại Hình `H9` để đường `x = 0` không cắt ngang chữ trước khi ghép báo cáo và làm Slide.

---

## Mục 1 — Danh sách tệp trên Drive đã được cập nhật

Để bạn nắm rõ bản mới nhất (mới hơn bản bạn đã lưu trước đó), dưới đây là các tệp liên quan đến phần của bạn đã được cập nhật đồng bộ trong Đợt 1:

1. `docs/Tuần 3/Draft_Kien_Muc21_22_32.docx` — Sửa `"Lag 1..30"` thành `28` đặc trưng `lag_1..lag_28`, bổ sung tham số Causal STL & dẫn chứng `7,3235` vs `7,8255`, xóa cụm *"biến độ trễ đích"*, đổi `p = 0,0000` thành `< 0,0001` kèm ghi chú, thêm câu giải thích `s_Δ = 0,1900`, chuẩn hóa viết hoa toàn bài và thay ảnh nhúng `H9` mới nhất.
2. `notebooks/utils.py` — **Chỉ bổ sung dòng chú thích (`#`)** giải thích rõ sự khác biệt giữa 5 lag đại diện trong `add_features()` (cho `leak_test()`) và `28` cột `lag_1..lag_28` trong Parquet chính thức (**đã kiểm chứng bytecode thực thi giữ nguyên 100%**).
3. `figs/H9_stat_tests.png` — Vẽ lại bố cục 2 khung sắc nét `2850 × 1560 px` (300 DPI), tách hẳn cột thông số `Cohen's d / 95% CI` ra khỏi đường `x = 0`, bỏ tiền tố `"H9."`.
4. `docs/IS403_ThucNghiem.xlsx` — Trên Bảng 3 (`SoSanh_BaiBao`): bỏ dấu `=` thừa ở `G56`/`G58`, chỉnh `C58`/`E58` thành `1,445e-05`, đồng nhất định dạng `0.0000` vùng `C46:F58` và bổ sung ghi chú quy ước `< 0,0001` tại `A43`, `K45`, `K57`.
5. *(Toàn bộ `NB01`, `NB04`, 3 tệp Parquet và `runs/bang3_kiem_dinh_2111.csv` giữ nguyên 100%.)*

---

## ĐỢT 1 — Bảng đối chiếu chi tiết ĐÃ CHỈNH SỬA (01/12/2026)

| Mức độ (●) | Tệp & Vị trí | Bản cũ bạn làm | Đã chỉnh thành | Lý do dễ hiểu & Lưu ý khi làm Slide |
|:---:|---|---|---|---|
| 🔴 **Bắt buộc** | `Draft_Kien_Muc21_22_32.docx` (Mục 2.2.1 P10) & `notebooks/utils.py` (chú thích Mục 2) | Viết `"Tất cả các đặc trưng độ trễ (Lag 1..30)..."`, trong khi 3 tệp Parquet thực tế chỉ có `lag_1` đến `lag_28` (`28` cột, không có `lag_29, 30`). | Sửa thành **`"28 đặc trưng độ trễ trực tiếp (lag_1 đến lag_28)"`**, nêu rõ cửa sổ trượt `7, 14, 30` ngày và EWM (`span 7, 30`); thêm dòng chú thích đồng bộ trong `utils.py` (không đổi code chạy). | Nếu thầy kiểm tra cột trong Parquet thấy 28 cột mà báo cáo ghi 30 sẽ dễ bị bắt bẻ. **Lưu ý Slide:** ghi chính xác **`28 biến trễ (lag_1..lag_28)`** trong tổng số `66` cột Parquet. |
| 🟡 **Nên chỉnh** | `Draft_Kien_Muc21_22_32.docx` (Mục 2.2.2 P14–P15 & Mục 3.2.3 P34) | Chưa nêu tham số `period = 7`, `EWM(span = 14)` và đối chứng `7,3235` vs `7,8255`; dùng cụm từ `"bổ sung các biến độ trễ đích"` ở phần đa bước. | Bổ sung đầy đủ tham số `STL(period = 7, robust = True)` trên `date ≤ train_end`, `EWM(span = 14)` + `.shift(1)` cùng dẫn chứng đối chứng **`7,3235` → `7,8255`**; đổi cụm nhạy cảm thành **`"dịch lùi xa thêm h − 1 ngày đối với toàn bộ 39 biến lịch sử"`**. | Cụm *"biến độ trễ đích"* rất dễ bị giảng viên hiểu nhầm là rò rỉ ngày đích; còn con số đối chứng `7,3235` vs `7,8255` là điểm cộng học thuật cực đắt giá! **Lưu ý Slide:** nhấn mạnh 2 ý này trên slide Chống rò rỉ. |
| 🟡 **Nên chỉnh** | `Draft_Kien` (Bảng 3, P25 & chú thích) + `IS403_ThucNghiem.xlsx` (`C46:F58`, `G56`, `G58`, `A43`, `K45`, `K57`) | Bảng 3 Word ghi `0,0000` ở cột `p` thô (trộn 3 định dạng); chưa giải thích vì sao `p-value` cực nhỏ; Excel có dấu `=` thừa ở `G56/G58` và `C58/E58 = 1.4e-05`. | Word đổi toàn bộ `0,0000` thành **`< 0,0001`**, dòng `GRU vs LSTM` ghi **`1,45 × 10⁻⁵` / `4,75 × 10⁻⁹`** kèm chú thích quy ước và câu giải thích cơ chế ghép cặp 500 chuỗi (`s_Δ = 0,1900`); Excel bỏ `=` ở `G56/G58`, chuẩn hóa `1,445e-05` & format `0.0000`. | Chuẩn mực thống kê học thuật không bao giờ viết `p = 0,0000`. **Lưu ý Slide:** luôn ghi **`p < 0,0001`** trên bảng/slide tóm tắt Bảng 3. |
| 🟡 **Nên chỉnh** | `figs/H9_stat_tests.png` & ảnh nhúng `image1.png` trong `Draft_Kien` | Bản cũ (`3154 × 1770 px`) có vạch nét đứt `x = 0` cắt ngang trực tiếp chữ số của 5/7 dòng, trục ngang kéo dài thừa đến `+3`, còn tiền tố `"H9."`. | Vẽ lại **`2850 × 1560 px` (300 DPI)** dạng 2 khung tách biệt: Forest Plot `[-1,8; +1,55]` bên trái và cột `Cohen's d / 95% CI` căn thẳng lề phải (0 giao cắt), bỏ tiền tố `"H9."`, nhúng khớp MD5 100% vào Word. | Biểu đồ mới cân đối, sạch sẽ đúng chuẩn bài báo quốc tế. **Lưu ý Slide:** chèn trực tiếp từ `figs/H9_stat_tests.png`. |
| 🟡 **Nên chỉnh** | `Draft_Kien_Muc21_22_32.docx` (10 tiêu đề mục, P04–P06, P27, P29, tiêu đề Bảng 3 & 5) | Viết hoa chữ cái đầu mọi từ (*"Tập Huấn Luyện"*, *"Học Sâu"*, *"KHÔNG ĐỒNG NHẤT"*, *"Nhóm"*); gọi tập chia 80/20 là `"Tập Dừng Sớm (Validation 80%)"`. | Chuẩn hóa viết hoa theo văn phong học thuật tiếng Việt; đổi cụm gây hiểu nhầm thành **"Tập chia dừng sớm 80/20 (Learn 80% – Validation 20%)"**. | Tránh người đọc hiểu nhầm là lấy tới 80% dữ liệu làm Validation (thực chất là 80% Learn `669.000` dòng + 20% Validation `167.500` dòng). |

---

## Mục 3 — Các câu hỏi thầy dễ hỏi xoáy đúng phần của bạn (kèm gợi ý trả lời nhanh)

### Câu 1: *"Tại sao các em cắt tập dừng sớm của Học sâu đúng ngày `30/08/2016` mà không dùng `train_test_split` chia ngẫu nhiên 80/20?"*
- **Gợi ý trả lời (3–4 câu):**
  Dạ với dữ liệu chuỗi thời gian bán lẻ, chia ngẫu nhiên 80/20 sẽ khiến mô hình lấy doanh số năm 2017 đoán ngược lại năm 2014–2015, gây rò rỉ tương lai nghiêm trọng. Tập huấn luyện gốc (`01/01/2013–31/07/2017`) có đúng `1.673` ngày (`836.500` dòng), nên lấy 80% đầu theo đúng trục thời gian ($\lfloor 1.673 \times 0,8 \rfloor = 1.338$ ngày) sẽ dừng chính xác tại **`30/08/2016`** (`669.000` dòng học), dành `335` ngày kế tiếp (`167.500` dòng) làm tập kiểm định dừng sớm. Toàn bộ `StandardScaler` và 7 cột thống kê học từ dữ liệu trong `feat_val80_v2.parquet` cũng chỉ được tính đến hết `30/08/2016` để tập dừng sớm hoàn toàn sạch nhiễu.

### Câu 2: *"Phân rã Causal STL một phía trong `utils.py` khác gì STL truyền thống? Nếu dùng thẳng hàm STL có sẵn trên toàn chuỗi thì hậu quả ra sao?"*
- **Gợi ý trả lời (3–4 câu):**
  Dạ STL truyền thống dùng bộ lọc đối xứng hai phía nên khi tách xu hướng hôm nay nó đã "nhìn trộm" cả doanh số các ngày tương lai. Thực tế ở giai đoạn đầu (`NB02`), khi chạy thử STL hai phía, nhóm phát hiện RMSE của XGBoost bị kéo giảm giả tạo xuống tận **`7,3235`** (và LR xuống `7,7530`). Vì vậy em đã thiết kế lại **Causal STL một phía**: chỉ khớp mẫu mùa vụ tuần (`period = 7, robust = True`) trên tập Train (`date ≤ train_end`), ước lượng xu hướng bằng trung bình trượt mũ một phía `EWM(span = 14)` rồi dịch lùi `.shift(1)` sao cho tổng 3 thành phần (`stl_trend + stl_seasonal + stl_resid`) khớp đúng bằng `lag_1` (sai số $\le 1,5 \times 10^{-5}$), đưa RMSE về mức trung thực là **`7,8255`** (XGBoost).

### Câu 3: *"Thí nghiệm đối chứng N3 cho thấy rò rỉ cột `monthlyavg` chỉ làm RMSE giảm `-0,17%` (`7,8255` xuống `7,8119`). Lệch nhỏ vậy có đáng gọi là rò rỉ không?"*
- **Gợi ý trả lời (3–4 câu):**
  Dạ về nguyên tắc khoa học thì gộp 5 tháng Test cuối 2017 vào tính `monthlyavg` chắc chắn là rò rỉ dữ liệu, nên nhóm tách riêng `feat_leak_n3.parquet` (chỉ khác đúng 1 cột `monthlyavg` trên 66 cột) để đo định lượng thay vì suy đoán. Sở dĩ tác động chỉ **`-0,17%`** là vì mùa vụ theo tháng của bộ Store Item lặp lại rất ổn định qua 4,5 năm đầu và tín hiệu đã được `28` biến trễ trực tiếp (`lag_1..lag_28`) nắm bắt gần hết. Ngược lại, khi so với rò rỉ xu hướng ngắn hạn từ STL hai phía làm lệch hơn **`6%`** (`7,32` vs `7,83`), thí nghiệm N3 chứng minh nhóm kiểm soát định lượng được đúng nguồn rò rỉ nào mới thực sự nguy hiểm.

### Câu 4: *"Trong Bảng 3 và Hình H9, tại sao `Cohen's d` lúc âm lúc dương, `p-value` lại nhỏ tới `< 0,0001`, và dựa vào đâu kết luận bài báo gốc tính sai toán học (N17)?"*
- **Gợi ý trả lời (3–4 câu):**
  Dạ `Cohen's d` ghép cặp của nhóm tính theo hiệu `RMSE(Mô hình 1) − RMSE(Mô hình 2)` trên `500` chuỗi: 5 dòng đầu XGBoost đứng trước có sai số nhỏ hơn hẳn nên `d` mang dấu âm (`-1,06` đến `-1,50`), còn 2 dòng cuối GRU đứng trước có sai số lớn hơn nên `d` dương (`+1,06` và `+0,20`). Sở dĩ $p < 0,0001$ dù chênh RMSE trung bình giữa XGBoost và CNN chỉ `0,20` đơn vị là vì trên 500 chuỗi đồng dạng, XGBoost thắng đồng loạt nên độ lệch chuẩn hiệu số rất nhỏ ($s_\Delta = 0,1900$). Đặc biệt, ở **4/7 dòng Bảng 3 bài báo gốc**, `Cohen's d` lại nằm **văng hẳn ra ngoài khoảng tin cậy 95% của chính nó** (ví dụ `XGBoost vs LR` ghi `d = 0,42` nhưng `CI = [1,28; 1,48]`) do tác giả trộn nhầm công thức 2 mẫu độc lập với mẫu ghép cặp, trong khi ở nhóm cả **7/7 cặp đều có `d` nằm đúng tâm khoảng tin cậy 95%**.

---

## Mục 4 — Việc bạn cần làm tiếp theo

- **Đọc lướt bảng Đợt 1 để nắm các chi tiết đã đồng bộ** (đặc biệt nhớ **`28` cột `lag_1..lag_28`**, **`p < 0,0001`**, đối chứng **`7,3235` vs `7,8255`** và tuyệt đối không dùng cụm *"biến độ trễ đích"*) và **KHÔNG tải đè bản Word/`utils.py`/Excel cũ từ máy cá nhân lên Drive**.
- **Chuẩn bị nội dung ngắn gọn cho khâu làm Slide thuyết trình** xoay quanh sơ đồ chống rò rỉ Causal STL, Hình `figs/H9_stat_tests.png` mới và 4 câu hỏi phản biện sắc bén ở Mục 3.

*(Ghi chú cập nhật dần: Sau khi nhóm hợp nhất báo cáo 12–15 trang và hoàn thiện Slide, mọi điều chỉnh phát sinh liên quan đến phần của bạn sẽ được nối tiếp vào mục **`## ĐỢT 2`** ngay bên dưới.)*
