# BÁO CÁO KIỂM TOÁN KỸ THUẬT ĐỘC LẬP — ĐỒ ÁN MÔN HỌC IS403

- **Dự án kiểm toán:** Tái hiện, phản biện bài báo dự báo nhu cầu bán lẻ (Store Item Demand) & mở rộng trên tập dữ liệu Rossmann (`D:\IS403_DoAn`).
- **Phạm vi toàn diện (Chặng 1 – Chặng 4):** Kiểm toán độc lập 100% cấu trúc dự án, mã nguồn (`notebooks/utils.py` & 10 file `.ipynb`), dữ liệu đặc trưng & dự báo (`.parquet`), nhật ký `runs/`, bảng tính `docs/IS403_ThucNghiem.xlsx`, bài báo gốc *Alsaif (2026)*, quy định `Note buổi 1.docx`, toàn bộ các bản thảo Word, bộ 9 biểu đồ `figs/H1–H9` (300 DPI), danh mục dọn file nộp và bộ câu hỏi phản biện bảo vệ đồ án.
- **Quy ước phân loại mức độ:**
  - 🔴 **`[LỖI NGHIÊM TRỌNG - BẮT BUỘC SỬA]`**: Sai lệch số liệu thực tế giữa các nguồn, lỗi trực quan biểu đồ, thiếu mục báo cáo/slide hoặc rò rỉ dữ liệu có thể bị trừ điểm trực tiếp khi chấm đồ án.
  - 🟡 **`[CẢNH BÁO NHỎ - NÊN CHỈNH]`**: Lệch do làm tròn trung gian, thiếu đồng nhất định dạng hiển thị, lộ ký hiệu nội bộ, hoặc điểm cần chú thích rõ hơn để tránh gây hiểu nhầm cho giảng viên.
  - 🟢 **`[ĐẠT 100%]`**: Đã kiểm chứng độc lập bằng mã Python và khớp hoàn toàn với chuẩn mực khoa học.

---

## PHẦN 0: TÓM TẮT ĐIỀU HÀNH & CHECKLIST SỬA LỖI NHANH

### 0.1. Điểm sức khỏe tổng thể của đồ án (Cập nhật sau Chặng A–B & Tái kiểm toán Đợt 1)

- **Đánh giá tổng quát:** **9,6 / 10 — Toàn bộ dữ liệu, mã nguồn, Excel, bộ 9 biểu đồ 300 DPI và 5 bản thảo Word đã đồng bộ sạch lỗi (`10/10`, 0 lỗi qua tái kiểm toán tự động); chỉ còn 2 hạng mục đóng gói cuối cùng chủ động để làm sau.** Sau Chặng A & Chặng B, mọi sai lệch số liệu, xung đột `CV%`, lỗi đè chữ/vỡ nét biểu đồ, lỗi câu chữ/thuật ngữ và cảnh báo code đã được xử lý triệt để 100%. Nhóm chỉ cần hoàn thiện nốt khâu hợp nhất báo cáo 12–15 trang, soạn Slide bảo vệ và dọn 89 tệp thừa trước khi nộp để chạm mốc **9,5 – 10,0**.
- **Bảng cân đối sức khỏe dự án (sau Đợt 1 chỉnh sửa):**
  - 🟢 **`21 hạng mục cốt lõi ĐẠT 100%` (bao gồm 15 hạng mục gốc + 6/8 mục Checklist đã khóa sổ Đợt 1):** Toàn bộ mã nguồn chạy sạch (`0` lỗi, đã thêm `super().__init__(**kwargs)` trong `NB03` và chú thích đồng bộ `utils.py`); `docs/IS403_ThucNghiem.xlsx` bảo toàn `312` công thức (`0` lỗi công thức), khớp thời gian Rossmann (`0,3943` / `0,6530` / tổng `1,05` phút), chuẩn hóa định dạng `C15, C18, C21`, bỏ dấu `=` thừa ở `G56/G58`, chuẩn hóa `p-value` và khớp `100%` bộ `CV%` với `runs/W3_h7_efficiency_stability.csv`; trọn bộ **9/9 biểu đồ `figs/H1–H9` đạt chuẩn 300 DPI**, sạch lỗi đè chữ/mã nội bộ `(N22)`, khớp **MD5 100%** với cả **8/8 ảnh nhúng** trong 5 tệp Word; quét toàn văn 5 tệp Word ghi nhận **0 lần xuất hiện** mọi chuỗi lỗi cũ; `docs/BaoCao_IS403_Draft.docm` nguyên vẹn Macro (`vbaProject.bin`), 6 bảng và 2 ảnh.
  - 🔴 **`2 hạng mục đóng gói cuối (chủ động giữ lại làm sau)`:** (1) Hợp nhất 4 bản `Draft_*.docx` vào khung báo cáo chuẩn **12–15 trang A4** (`.docx` + `.pdf`, bỏ đuôi `.docm`), viết **Chương 4 Kết luận**, chèn `H1_rmse_bar.png` và đánh số lại bảng/hình/mục toàn bài; (2) Soạn **Slide bảo vệ (`≤ 30 slide`)** & tạo bản sao nộp cuối đã dọn sạch **89 tệp thừa** theo sơ đồ Phần 6.4.
  - 🟡 **`0 cảnh báo nhỏ còn tồn đọng`** *(toàn bộ 7 cảnh báo nhỏ từ Chặng 1–4 đã được xử lý dứt điểm trong Đợt 1; các phần phân tích chi tiết ở PHẦN 1–7 bên dưới được giữ nguyên làm hồ sơ đối chứng gốc trước khi sửa).*

### 0.2. Checklist hành động theo thứ tự ưu tiên (Cập nhật trạng thái sau Đợt 1)

| Ưu tiên | Việc cần làm (Việc gì) | Ở tệp nào | Trạng thái & Kết quả sau chỉnh sửa | Ai phụ trách |
|---:|---|---|---|---|
| **1 🟢 `[ĐÃ SỬA]`** | **Đồng bộ thời gian huấn luyện Rossmann** | `docs/IS403_ThucNghiem.xlsx` (`F185:F187`, `ThongTin_Chay!E13`) & `Draft_Kiet_Muc231_31a_34.docx` (Mục 3.4) | 🟢 **`[ĐÃ SỬA]`** Đã khóa sổ khớp 100% với `NB06` Cell 9: LR = `0,0042`, XGBoost thuần thời gian = **`0,3943 phút`**, XGBoost + ngoại sinh = **`0,6530 phút`**, tổng = **`1,05 phút`**; sửa câu nhận xét thành *"khoảng 0,65 phút"*, chuẩn hóa thuật ngữ `Validation` và sửa chính tả `"kếts quả"` → `"kết quả"`. | **Hào Kiệt** |
| **2 🟢 `[ĐÃ SỬA]`** | **Chốt 1 bộ số `CV%` duy nhất & vẽ lại Hình H7 + Hình H4** | `runs/W3_h7_efficiency_stability.csv`, `figs/H7_*.png`, `figs/H4_*.png` & `Draft_Khanh_Muc233_31c.docx` | 🟢 **`[ĐÃ SỬA]`** Đã chốt duy nhất chuẩn Bảng 6 (`LSTM 2,12%`, `CNN-LSTM 3,61%`, `LR 3,83%`, `GRU 5,88%`, `XGB 6,75%`, `CNN 6,97%`); vẽ lại `H7` (`2460×1440 px`, 300 DPI, 0 đè nét) và `H4` (`3000×1320 px`, 300 DPI, legend ngoài khung); thay ảnh nhúng khớp MD5 100% và đồng bộ Mục 3.1c. | **Thế Khánh** |
| **3 🟢 `[ĐÃ SỬA]`** | **Đồng bộ 2 ảnh 300 DPI từ `.docm` sang `figs/H5, H6` & chỉnh `H1, H9`** | `figs/H5_inventory_cost.png`, `figs/H6_cost_sensitivity.png`, `figs/H1_*.png`, `figs/H9_stat_tests.png` & các file Draft | 🟢 **`[ĐÃ SỬA]`** Đã xuất 2 ảnh nâng cấp 300 DPI từ `.docm` ghi đè `figs/H5`, `figs/H6` (xóa sạch mã `(N22)`); vẽ lại `H1` (`2490×1395 px`) và `H9` (`2850×1560 px`, tách cột số khỏi đường `x = 0`), bỏ toàn bộ tiền tố nội bộ `H1/H4/H7/H9`; đồng bộ MD5 100% cho cả 8 ảnh nhúng (`H2, H3, H4, H5, H6, H7, H8, H9`). | **Anh Khôi & Trung Kiên** |
| **4 🟢 `[ĐÃ SỬA]`** | **Thống nhất `28` cột `lag_1..lag_28` & sửa diễn đạt đa bước** | `Draft_Kien_Muc21_22_32.docx` (Mục 2.1, 2.2, 3.2) & `notebooks/utils.py` | 🟢 **`[ĐÃ SỬA]`** Đã sửa `"Lag 1..30"` thành **`28 đặc trưng độ trễ trực tiếp (lag_1 đến lag_28)`**, thêm chú thích đồng bộ `utils.py` (bytecode giữ nguyên 100%), bổ sung tham số Causal STL (`period = 7`, `EWM span = 14`, đối chứng `7,3235` vs `7,8255`), xóa cụm *"biến độ trễ đích"* và chuẩn hóa viết hoa toàn bài. | **Trung Kiên** |
| **5 🔴** | **Hợp nhất 4 bản Draft vào báo cáo chuẩn 12–15 trang, bổ sung Kết luận & chèn H1** *(Chủ động để làm sau)* | `docs/BaoCao_IS403.docx` + xuất `docs/BaoCao_IS403.pdf` *(bỏ đuôi `.docm`)* | Ghép 4 bản `Draft_*.docx` (đã sạch lỗi) vào khung `BaoCao_IS403_Draft.docm` (đã sửa xong thì thời gian Tóm tắt/Mục 1 & Mục 2.4/3.3), viết **Chương 4 (Kết luận)**, đánh số lại mục/bảng/hình toàn bài (cắt trùng giữ đúng **12–15 trang A4**), chèn thêm `figs/H1_rmse_bar.png` và xuất `.docx`/`.pdf`. | **Trưởng nhóm & Toàn nhóm** |
| **6 🟢 `[ĐÃ SỬA]`** | **Giải trình số dò tham số `7,2382`, hệ số `0,9545` & sửa thì `.docm`** | `Draft_Kiet_Muc231_31a_34.docx` (Mục 2.3.1) & `BaoCao_IS403_Draft.docm` (Tóm tắt, Mục 1, Mục 2.4) | 🟢 **`[ĐÃ SỬA]`** Đã giải trình rõ khảo sát 30 lượt (`7,2382`) thuộc bản đặc trưng tiền kiểm chứng trước Causal STL; bổ sung chú thích nguồn gốc hệ số `0,9545` sau công thức (6a)–(6b), sửa chênh lệch Bảng 1 Mục 2.4 (`GRU = 0,41`, `LSTM = 0,44`) và chuyển toàn bộ thì tương lai ở Tóm tắt/Mục 1 sang thì đã hoàn thành. | **Hào Kiệt & Anh Khôi** |
| **7 🟢 `[ĐÃ SỬA]`** | **Chuẩn hóa `p-value`, định dạng Excel, chú thích Bảng 5/6 & `NB03`** | `docs/IS403_ThucNghiem.xlsx`, `Draft_Duy`, `Draft_Kien`, `Draft_Khanh`, `NB03_cnn_cnnlstm.ipynb` | 🟢 **`[ĐÃ SỬA]`** Đã đổi mọi `p = 0,0000` ở Bảng 3 Word thành `< 0,0001` kèm ghi chú chuẩn; chuẩn hóa Excel (`C15/C18` 4 số, `C21` format `0.00`, bỏ `=` ở `G56/G58`, chuẩn hóa `ThongTin_Chay`); thêm cầu nối `66 → 64 → 62 → 61`, chú thích đa bước Bảng 5, phân biệt `RAM` vs `Peak GPU VRAM` Bảng 6 và thêm `super().__init__(**kwargs)` trong `NB03`. | **Khánh Duy & Trung Kiên** |
| **8 🔴** | **Soạn Slide bảo vệ (`≤ 30 slide`) & dọn sạch 89 file thừa khi nộp** *(Chủ động để làm sau)* | `docs/Slide_IS403.pptx` (`.pdf`), `README.md` & gói nén nộp cuối | Thiết kế tối đa 25–30 slide *"ít chữ nhiều hình"* xoay quanh bộ `figs/H1–H9` (đã đồng bộ 300 DPI) nộp trước hạn 2 ngày, và tạo bản sao thư mục sạch xóa bỏ 89 tệp nháp/phân công nội bộ/`utils_backup*`/`archive_tuan1` theo đúng sơ đồ Phần 6.4. | **Toàn nhóm** |

### Nhật ký cập nhật sau chỉnh sửa (Đợt 1)

- 🟢 **`[KHÓA SỔ 100% — ĐỢT 1 | Xác nhận 0 lỗi bằng _audit_tmp/verify_after_fixes.py]`**
  - **Sao lưu an toàn:** Đã sao lưu nguyên trạng `18` tệp gốc vào `_backup_before_fix/`; **0 mô hình phải huấn luyện lại**, **0 tệp bị xóa**, toàn bộ output notebook và mã nguồn thực thi giữ nguyên `100%`.
  - **Bảng tính & CSV (`docs/IS403_ThucNghiem.xlsx`, `runs/W3_h7_efficiency_stability.csv`):** Bảo toàn trọn vẹn `312/312` công thức (`0` lỗi công thức); cập nhật thời gian Rossmann (`0,0042` / `0,3943` / `0,6530` / tổng `1,05` phút); chuẩn hóa `C15, C18, C21` (`0.00`), bỏ dấu `=` thừa tại `G56/G58`, chuẩn hóa vùng `p-value` `C46:F58` (`0.0000`) & `ThongTin_Chay`; khóa đồng nhất 100% bộ `CV%` (`LR 3,83%`, `XGBoost 6,75%`, `CNN 6,97%`, `LSTM 2,12%`, `GRU 5,88%`, `CNN-LSTM 3,61%`).
  - **Bộ 9 biểu đồ 300 DPI (`figs/H1–H9`) & 8 ảnh nhúng trong Word:** Đồng bộ `H5, H6` sạch mã `(N22)` từ `.docm`, vẽ lại sắc nét `H1, H4, H7, H9` (đủ `300 DPI`, kích thước chuẩn `1440–3000 px`, bỏ tiền tố nội bộ, dấu phẩy `,` tiếng Việt, 0 đè chữ); xác nhận **8/8 ảnh nhúng** trong `Draft_Kiet`, `Draft_Khanh`, `Draft_Kien`, `Draft_Duy` và `BaoCao_IS403_Draft.docm` **khớp MD5 100%** với `figs/`.
  - **Toàn văn 5 tệp Word & chú thích mã nguồn (`utils.py`, `NB03_cnn_cnnlstm.ipynb`):** Đã chỉnh đồng bộ `48` hạng mục văn bản/ảnh/chú thích across 5 thành viên; quét toàn văn `62.987` ký tự xác nhận **0 lần xuất hiện** mọi chuỗi lỗi cũ (`0,2662`, `0,5622`, `2,17%`, `6,79%`, `Lag 1..30`, `kếts quả`, `biến độ trễ đích`, `giai đoạn kế tiếp`, `giai đoạn tiếp theo`, `(N22)`); xác nhận `BaoCao_IS403_Draft.docm` mở đọc ZIP/XML sạch `0` lỗi, giữ nguyên vẹn Macro (`vbaProject.bin`), `6` bảng và `2` ảnh; đồng thời xuất `5` bộ hồ sơ bàn giao riêng từng thành viên tại `_member_changelogs/`.
  - **2 việc còn lại cho Đợt 2 (đóng gói nộp bài):** (1) Hợp nhất 4 bản Draft vào báo cáo chính thức `12–15 trang A4` (`.docx` + `.pdf`) + viết Chương 4 Kết luận + chèn `H1`; (2) Soạn Slide thuyết trình (`≤ 30 slide`) & dọn `89` tệp thừa trước khi nén nộp.

---

## PHẦN 1: KIỂM TOÁN MÃ NGUỒN, DỮ LIỆU & CHỐNG RÒ RỈ

### 1.1. Tổng quan cấu trúc thư mục dự án
- 🟢 **`[ĐẠT 100%]` Tổ chức dự án khoa học, đầy đủ bằng chứng thực nghiệm:**
  - Toàn bộ dự án gồm **148 tệp** (tổng dung lượng **298,04 MB**, chi tiết lưu tại `_audit_tmp/file_tree.txt`), chia rõ ràng thành các thư mục: `data/` (dữ liệu thô và đặc trưng), `notebooks/` (mã nguồn huấn luyện & `utils.py`), `preds/` (12 tệp dự báo gốc), `runs/` (nhật ký JSON/CSV/mô hình `.keras`), `figs/` (9 biểu đồ H1–H9), `docs/` (tài liệu và Excel đối chiếu) và `_ref_docs/` (bài báo gốc).

### 1.2. Kiểm toán 3 tệp đặc trưng cốt lõi (`data/features/*.parquet`)
Kiểm toán độc lập trực tiếp bằng Python trên cả 3 tệp `feat_full_v2.parquet`, `feat_val80_v2.parquet` và `feat_leak_n3.parquet`:

- 🟢 **`[ĐẠT 100%]` Quy mô, độ sạch dữ liệu và mốc chia tập chuẩn xác tuyệt đối:**
  - Cả 3 tệp đều có đúng **913.000 dòng × 66 cột**, **0 ô trống (`NaN`)**, **0 giá trị vô cực (`Inf`)**, trải dài liên tục từ `2013-01-01` đến `2017-12-31` (500 chuỗi = 10 cửa hàng × 50 mặt hàng × 1.826 ngày).
  - Mốc chia tập khớp 100% quy ước đề tài:
    - Tập huấn luyện (Train, `<= 2017-07-31`): **836.500 dòng**.
    - Tập kiểm tra (Test, `>= 2017-08-01`): **76.500 dòng**.
    - Tập dừng sớm (Val80, cắt tại `2016-08-30`): **669.000 dòng học** / **167.500 dòng kiểm định (validation)**.

- 🟢 **`[ĐẠT 100%]` Kiểm chứng toán học Causal STL một phía (chống rò rỉ tuyệt đối):**
  - *Giải thích dễ hiểu:* **Causal STL (phân rã chuỗi thời gian nhân quả một phía)** là kỹ thuật tách doanh số thành 3 phần (*xu hướng*, *mùa vụ theo thứ trong tuần*, và *phần dư*) nhưng tại ngày hôm nay chỉ được phép nhìn dữ liệu từ hôm qua trở về trước (nhờ dịch lùi 1 ngày `.shift(1)`), tuyệt đối không "nhìn trộm" tương lai.
  - Kết quả kiểm tra trên cả 913.000 dòng của cả 3 tệp: tổng `stl_trend + stl_seasonal + stl_resid` khớp với `lag_1` (doanh số ngày hôm qua) với sai số tối đa chỉ `1.526e-05` (thuần túy là sai số làm tròn số thực 32-bit của máy tính).

- 🟢 **`[ĐẠT 100%]` Kiểm chứng thực nghiệm đối chứng rò rỉ (`feat_leak_n3` vs `feat_full_v2`) và tập Val80 (`feat_val80_v2` vs `feat_full_v2`):**
  - `feat_leak_n3.parquet` có cấu trúc cột giống hệt `feat_full_v2.parquet` và **chỉ khác duy nhất 1 cột `monthlyavg`** (độ lệch tối đa `5.155`); toàn bộ 65 cột còn lại bằng nhau tuyệt đối (`0` sai khác). Điều này chứng minh thí nghiệm đo tác động rò rỉ (N3) của nhóm đã cô lập đúng 1 biến duy nhất.
  - `feat_val80_v2.parquet` chỉ khác `feat_full_v2.parquet` ở đúng **7 cột học từ tập Train** (`dailyavg`, `monthlyavg`, `item_rank`, `store_perf`, `stl_trend`, `stl_seasonal`, `stl_resid`), đúng chuẩn vì được tính riêng trên mốc `<= 2016-08-30` để tập kiểm định Val80 không bị lộ thông tin.

### 1.3. Kiểm toán mã nguồn (`notebooks/utils.py` và 10 Notebook `.ipynb`)

- 🟢 **`[ĐẠT 100%]` Không có lỗi chạy code (0 Traceback/Error):**
  - Toàn bộ 10 notebook (`NB00`..`NB06`, `KHO_kiem_tra_nhap.ipynb`, `utils_nang_cap_v2.ipynb`) có **0 cell báo lỗi hay Traceback**.

- 🟢 **`[ĐẠT 100%]` Quy ước chống rò rỉ dữ liệu (Data Leakage) được tuân thủ nghiêm ngặt:**
  - *Giải thích dễ hiểu:* **Data Leakage (rò rỉ dữ liệu)** giống như việc học sinh "nhìn trộm đáp án đề thi" trước khi thi, làm điểm số đẹp giả tạo nhưng áp dụng thực tế sẽ thất bại.
  - **Cố định ngẫu nhiên (`SEED = 42`):** Được cài đặt nhất quán trong `utils.py` và tất cả notebook huấn luyện (`NB01`, `NB02`, `NB03_cnn_cnnlstm`, `NB03_lstm_gru`, `NB06`) giúp kết quả có thể tái lập.
  - **Dịch lùi quá khứ (`.shift(1)`) và Train-only fit:** Toàn bộ biến trễ (`lag_*`), trung bình trượt (`mean_*`, `std_*`, `ewm_*`) và Causal STL trong `utils.py` đều dịch lùi ít nhất 1 ngày; hàm `apply_train_only_features` chỉ học thống kê nhóm trên `date <= train_end`.
  - **Chuẩn hóa dữ liệu (`StandardScaler`) ở 4 mạng Học sâu (CNN, LSTM, GRU, CNN-LSTM):**
    - *Giải thích dễ hiểu:* **StandardScaler** là bước đưa mọi con số về cùng một thang đo chung (trung bình = 0, độ lệch chuẩn = 1) để mạng nơ-ron dễ học.
    - Cả `NB03_cnn_cnnlstm.ipynb` và `NB03_lstm_gru.ipynb` đều chỉ gọi `.fit()` trên **80% dữ liệu học (`learn`, `<= 2016-08-30`)**, sau đó chỉ dùng `.transform()` cho tập Validation và tập Test.
  - **Dự báo đa bước (`make_multistep_features` cho Bảng 5):** Đã kiểm tra chi tiết mã nguồn `utils.py` và cả 2 notebook DL: khi dự báo trước `h` ngày (`h = 7, 14, 30`), mọi cột lịch sử đều được dịch lùi thêm `h - 1` ngày; đặc biệt ở `NB03_cnn_cnnlstm.ipynb` nhóm đã loại bỏ cột `sales` khỏi đầu vào (`d = 61`), còn ở `NB03_lstm_gru.ipynb` nhóm giữ cột `sales` (`d = 62`) nhưng đã chủ động dịch lùi `sales` thêm `h - 1` ngày trong hàm `w3_multistep_input` (Cell 40) kết hợp `today=False` nên **không hề xảy ra rò rỉ**.
  - **Mở rộng Rossmann (`NB06_rossmann_xgboost.ipynb`):** Đã xóa bỏ cột `Customers` (`sales.drop(columns=['Customers'])`) — vì thực tế khi dự báo doanh số tương lai ta không thể biết trước lượng khách — và có câu lệnh kiểm tra cứng `assert 'Customers' not in ALL_FEATURES and 'Sales' not in ALL_FEATURES`. Dữ liệu lọc đúng `Open == 1 & Sales > 0` (còn 844.338 dòng), chia Train (`<= 2015-06-19`, 804.056 dòng) và Validation 6 tuần cuối (`2015-06-20` → `2015-07-31`, 40.282 dòng).

- 🟡 **`[CẢNH BÁO NHỎ - NÊN CHỈNH]` Khác biệt cấu hình huấn luyện giữa Bảng 1 và Bảng 5 (mốc `h=1`) ở 4 mạng Học sâu:**
  - Ở Bảng 1 (Tuần 2), 4 mạng DL chạy với `batch_size = 64`, `patience = 10` và đầu vào `d = 62` cột (có cột `sales` quá khứ).
  - Ở Bảng 5 (Tuần 3, dự báo đa bước), để tiết kiệm thời gian GPU, nhóm chạy lại ở mốc `h=1` với `batch_size = 128`, `epochs <= 20`, `patience = 5` (riêng CNN và CNN-LSTM còn bỏ cột `sales` nên chỉ còn `d = 61` cột). Hệ quả là RMSE tại `h=1` của 4 mạng DL ở Bảng 5 (`CNN = 7.99`, `LSTM = 8.18`, `GRU = 8.30`, `CNN-LSTM = 7.96`) **khác (thấp hơn)** so với Bảng 1 (`8.04`, `8.30`, `8.33`, `8.11`), trong khi LR và XGBoost giống hệt Bảng 1.
  - *Khuyến nghị:* Ghi rõ một câu chú thích ngay dưới Bảng 5 trong báo cáo rằng 4 mạng DL được huấn luyện lại theo khung thực nghiệm đa bước (`batch_size=128`, `patience=5`) để so sánh công bằng giữa các mốc `h=1, 7, 14, 30`, tránh việc giảng viên tưởng nhầm nhóm chép sai số từ Bảng 1.

- 🟡 **`[CẢNH BÁO NHỎ - NÊN CHỈNH]` Cảnh báo Keras và trạng thái lưu output của một số Notebook:**
  - `NB03_cnn_cnnlstm.ipynb` xuất hiện 14 dòng `UserWarning` của Keras nhắc lớp `PyDataset` nên gọi `super().__init__(**kwargs)` — không ảnh hưởng kết quả số học nhưng nên thêm 1 dòng `super().__init__()` để log sạch đẹp.
  - Một số notebook (`NB01`, `NB02`, `NB03_*`) có thuộc tính `execution_count = None` (dấu hiệu tải từ Colab hoặc chỉnh sửa sau khi chạy) và `NB00_nhat_ky_sua_loi_va_bao_tri.ipynb` (10 cell code) không lưu sẵn output. Dù toàn bộ tệp `.html` xuất kèm đã có đủ kết quả, nhóm nên lưu ý điều này khi nộp mã nguồn.

---

## PHẦN 2: ĐỐI CHIẾU SỐ LIỆU THỰC NGHIỆM (PARQUET, RUNS & EXCEL)

Kiểm toán viên đã đọc trực tiếp **12 tệp dự báo gốc** trong `preds/` (`B01..B06`: đủ **76.500 dòng/tệp**, 0 NaN; `V01..V06`: đủ **167.500 dòng/tệp**, 0 NaN; tất cả khớp tuyệt đối khóa `date, store, item, sales`), tự tính lại toàn bộ các chỉ số từ con số 0 và đối chiếu từng ô (cả giá trị lẫn công thức) với `docs/IS403_ThucNghiem.xlsx` và thư mục `runs/`.

### 2.1. Bảng 1 — Độ chính xác 6 mô hình trên tập Test (`N = 76.500`)

| Mã | Mô hình | RMSE (Parquet) | MAE (Parquet) | R² (Parquet) | MAPE % (Parquet) | MSE (Parquet) | Bias (p−t) (Parquet) | Đối chiếu Excel `SoSanh_BaiBao` |
|---|---|---|---|---|---|---|---|---|
| B01 | LR | **8.4899** | **6.6243** | **0.9214** | **14.72%** | **72.08** | **+0.7396** | Khớp (nhập tròn 2 số: `8.49`, `6.62`, `0.921`, `14.7`) |
| B02 | XGBoost | **7.8255** | **6.0305** | **0.9332** | **12.33%** | **61.24** | **−0.3288** | Khớp (nhập tròn 2 số: `7.83`, `6.03`, `0.933`, `12.3`) |
| B03 | CNN | **8.0406** | **6.1660** | **0.9295** | **12.48%** | **64.65** | **−0.8438** | Khớp (nhập 4 số; 🟡 ô `C21` sai định dạng `General`) |
| B04 | LSTM | **8.2998** | **6.3194** | **0.9249** | **12.81%** | **68.89** | **−0.7888** | Khớp (nhập 4 số, hiển thị 2 số) |
| B05 | GRU | **8.3301** | **6.3752** | **0.9243** | **12.68%** | **69.39** | **−1.1568** | Khớp (`C27=8.33`, `H27=-1.16` nhập tròn 2 số; còn lại 4 số) |
| B06 | CNN-LSTM | **8.1082** | **6.2177** | **0.9283** | **12.74%** | **65.74** | **−0.3592** | Khớp (nhập 4 số, hiển thị 2 số) |

- 🟢 **`[ĐẠT 100%]` Toàn bộ giá trị độ chính xác và công thức xếp hạng Bảng 1 khớp tuyệt đối:** 36/36 chỉ số của 6 mô hình trên Excel và trong `runs/B01..B06.json` khớp hoàn toàn với kết quả tự tính lại từ `preds/B01..B06`. Công thức tự động tính chênh lệch và xếp hạng (`R35–R40`) hoạt động chính xác, không bị gõ đè.
- 🟡 **`[CẢNH BÁO NHỎ - NÊN CHỈNH]` Không đồng nhất độ chính xác nhập liệu & định dạng hiển thị ô `C21`:**
  - Ô `C21` (CNN RMSE = `8.0406`) bị để định dạng `General` nên hiển thị 4 chữ số thập phân, lạc quẻ so với 5 mô hình còn lại (`0.00`).
  - LR (`R15`) và XGBoost (`R18`) được nhập giá trị đã làm tròn 2 chữ số (`8.49`, `7.83`), trong khi CNN/LSTM/CNN-LSTM nhập đủ 4 chữ số. Điều này làm tỷ lệ giảm RMSE của XGBoost so với LR trên Excel là `7.77%` (`1 - 7.83/8.49`) thay vì `7.83%` (`1 - 7.8255/8.4899`). Nên thống nhất nhập đủ 4 chữ số cho cả 6 mô hình và định dạng hiển thị `0.00`.

### 2.2. Bảng 3 — Kiểm định thống kê 7 cặp mô hình (trên 500 chuỗi)
- *Giải thích dễ hiểu:* **Paired t-test** và **Wilcoxon** là 2 phép kiểm định giúp trả lời câu hỏi *"Mô hình A thắng mô hình B là thắng thật hay chỉ do ăn may?"*. Vì so sánh cùng lúc 7 cặp dễ bị "trúng số ngẫu nhiên", nhóm áp dụng hiệu chỉnh **Holm-Bonferroni (m=7)** để siết chặt ngưỡng kết luận. **Cohen's d** đo *độ lớn* của sự chênh lệch (lớn hơn 0,8 là khác biệt rất lớn), và **khoảng tin cậy 95% (95% CI)** là dải giá trị chứa Cohen's d thật với độ tin cậy 95%.

- 🟢 **`[ĐẠT 100%]` Tính toán thống kê chuẩn xác 100% đến từng chữ số:**
  - Tự tính độc lập từ `preds/B01..B06` trên 500 chuỗi `(store, item)` khớp **tuyệt đối** với `runs/bang3_kiem_dinh_2111.csv` trên cả 7 cặp: `t_stat`, `p_t`, `w_stat`, `p_w`, `p_t_holm`, `p_w_holm`, `Cohen's d` và `95% CI`.
  - Kiểm tra tính đối xứng: **7/7 cặp có `Cohen's d` nằm chính xác tại trung điểm của `95% CI`** (khắc phục hoàn toàn điểm bất thường trong bài báo gốc nơi `d` nằm ngoài cả khoảng tin cậy!).

- 🟡 **`[CẢNH BÁO NHỎ - NÊN CHỈNH]` Cách nhập `p-value = 0` và công thức thừa dấu `=` trên Excel Bảng 3:**
  - Ở các cặp có `p-value` rất nhỏ (như `2.81e-123` hay `4.75e-09`), các ô `C46:F56`, `D58`, `F58` trên Excel bị gõ cứng thành số **`0`** (hiển thị `0.000` hoặc `0.0000`). Trong thống kê học thuật, **p-value không bao giờ bằng 0 tuyệt đối**; khi đưa vào báo cáo Word cần ghi là `< 0.001` (hoặc dạng khoa học như `2.81e-123`), và trên Excel nên đồng nhất định dạng số thập phân giữa các hàng (hiện hàng R48, R54 để `0.0000` còn hàng R46, R50, R52, R56 để `0.000`).
  - Ô `C58` và `E58` (cặp `GRU vs LSTM`) nhập `1.4e-05` (`0.000014`), hơi hụt nhẹ so với giá trị làm tròn chuẩn `1.45e-05` (`1.4450e-05`).
  - Ô `G56` (`=1.0578`) và `G58` (`=0.1959`) bị gõ thừa dấu `=` thành công thức hằng số (trong khi `G46:G54` là số thường). Nên bỏ dấu `=` cho đồng nhất.

### 2.3. Bảng 4 & Bảng 6 — Độ ổn định theo tháng (`ddof=1`), CV% & Chi phí tính toán
- *Giải thích dễ hiểu:* **Độ lệch chuẩn mẫu (`ddof=1`)** đo mức độ "lên xuống thất thường" của sai số qua 5 tháng (dùng mẫu số `n − 1 = 4` theo chuẩn thống kê mẫu). **Hệ số biến thiên (`CV% = Độ lệch chuẩn / Trung bình × 100%`)** cho biết mức dao động đó chiếm bao nhiêu phần trăm so với sai số trung bình — CV% càng nhỏ thì mô hình càng ổn định.

| Mô hình | T8 | T9 | T10 | T11 | T12 | Mean (Parquet) | Std `ddof=1` (Parquet) | CV% (Parquet gốc) | CV% (Excel Bảng 6) | CV% (`runs/B0x.json` & H7) |
|---|---|---|---|---|---|---|---|---|---|---|
| LR | 8.90 | 8.41 | 8.14 | 8.74 | 8.24 | 8.4861 | 0.3254 | **3.83%** | **3.83%** | 3.89% *(lệch +0.06%)* |
| XGBoost | 8.38 | 7.96 | 7.72 | 8.04 | 6.97 | 7.8135 | 0.5277 | **6.75%** | **6.75%** | 6.79% *(lệch +0.04%)* |
| CNN | 8.32 | 8.04 | 7.76 | 8.76 | 7.28 | 8.0299 | 0.5591 | **6.96%** | **6.97%** | 6.97% *(lệch +0.01%)* |
| LSTM | 8.36 | 8.16 | 8.09 | 8.36 | 8.53 | 8.2977 | 0.1760 | **2.12%** | **2.12%** | 2.17% *(lệch +0.05%)* |
| GRU | 8.52 | 8.09 | 8.63 | 8.79 | 7.58 | 8.3203 | 0.4862 | **5.84%** | **5.88%** | 5.89% *(lệch +0.05%)* |
| CNN-LSTM | 8.38 | 8.30 | 7.83 | 8.27 | 7.75 | 8.1062 | 0.2950 | **3.64%** | **3.61%** | 3.70% *(lệch +0.06%)* |

- 🟢 **`[ĐẠT 100%]` Bảng 4 (30/30 ô RMSE theo tháng) và công thức Excel:** Toàn bộ 30 ô RMSE tháng 8–12 trên Excel khớp 100% với Parquet; các ô Trung bình (`AVERAGE`) và Độ lệch chuẩn (`STDEV.S`, tức `ddof=1`) đều dùng công thức động chuẩn xác.
- 🟡 **`[CẢNH BÁO NHỎ - NÊN CHỈNH]` Chênh lệch `CV%` giữa Excel Bảng 6 và các tệp `runs/` (kể cả tệp vẽ Hình H7):**
  - Nguyên nhân là hàm `monthly_rmse()` trong `utils.py` (dòng 177) tính `CV_pct = round(std_r / mean_r * 100, 2)` từ **2 con số `Std_5M` và `Mean_5M` đã bị làm tròn 2 chữ số**, nên tạo ra chênh lệch `0.04–0.09` điểm phần trăm (ví dụ LR: `0.33 / 8.49 = 3.89%`, trong khi Excel tính chính xác từ 5 tháng là `3.83%`, khớp Parquet gốc `3.83%`). Tệp `runs/W3_h7_efficiency_stability.csv` dùng để vẽ biểu đồ H7 lại lấy bộ số `3.89%, 6.79%, 6.97%, 2.17%, 5.89%, 3.70%` từ JSON.
  - *Khuyến nghị:* Thống nhất dùng bộ số CV% tính từ số chưa làm tròn (hoặc đồng nhất với công thức Excel Bảng 6) và kiểm tra lại nhãn số trên Hình H7 trong báo cáo.
- 🟡 **`[CẢNH BÁO NHỎ - NÊN CHỈNH]` Khác biệt cách đo Bộ nhớ (RAM vs GPU VRAM) ở Bảng 6:**
  - Trên Excel Bảng 6 (`D109..D124`), bộ nhớ của LR (`1.89 GB`), XGBoost (`1.26 GB`), CNN (`2.4 GB`), CNN-LSTM (`2.1 GB`) là **RAM hệ thống**, còn LSTM (`0.159 GB`, hiển thị `0.2`) và GRU (`0.159 GB`, hiển thị `0.2`) lại là **Peak GPU VRAM đo bằng `nvidia-smi`** (riêng tệp `runs/lstm_gru_bang6.csv` còn ghi một con số khác là `0.0176 GB` và `0.0201 GB`). Nhóm đã có ghi chú nhỏ ở cột H nhưng cần nhấn mạnh rõ trong báo cáo để tránh bị hiểu nhầm rằng LSTM/GRU tốn bộ nhớ ít hơn CNN tới 15 lần.

### 2.4. Bảng 5 — Dự báo đa bước (`h = 1, 7, 14, 30`)
- 🟢 **`[ĐẠT 100%]` 24/24 giá trị RMSE đa bước khớp tuyệt đối giữa Excel và nguồn chạy:**
  - LR & XGBoost khớp 100% với đầu ra Cell 36 của `NB02_mo_hinh_co_dien.ipynb`.
  - CNN & CNN-LSTM khớp 100% với `runs/multistep_cnn_cnnlstm.json`.
  - LSTM & GRU khớp 100% với `runs/W3_bang5_lstm_gru.csv` và kiểm chứng lại trực tiếp từ 8 tệp dự báo `runs/W3_{lstm,gru}_h{01,07,14,30}_preds.parquet` (mỗi tệp đủ 76.500 dòng).
- 🟡 **`[CẢNH BÁO NHỎ - NÊN CHỈNH]` Sai số làm tròn nhỏ ở dòng Degradation Rate của LR & XGBoost trên Excel:**
  - Do `C90, C99` (LR: `8.49`, `8.72`) và `D90, D99` (XGBoost: `7.83`, `7.83`) bị nhập số đã làm tròn 2 chữ số, công thức Excel ra Degradation Rate của LR là `2.71%` (số gốc từ NB02 là `2.76%`) và XGBoost là `0.00%` (số gốc là `-0.01%`).

### 2.5. Bảng 7 & Bảng 8 — Chi phí tồn kho & Phân tích độ nhạy (`Cs/Ch = 3:1, 10:1, 20:1`)
- 🟢 **`[ĐẠT 100%]` Khớp tuyệt đối đến từng đơn vị (0 sai lệch):**
  - Toàn bộ số liệu Chi phí giữ hàng, Chi phí thiếu hàng, Tổng chi phí của cả 6 mô hình (tại 3 tỷ lệ `3:1`, `10:1`, `20:1`) trên Excel khớp 100% với `runs/NB05_out/k2_bang7_mophong.csv` và `k2_bang8_mophong.csv`.
  - Các công thức tổng cộng (`E131:E146`), tính tồn kho trung bình (`F130:F146`), liên kết sang Bảng 8 (`D153:D168`) và xếp hạng tự động (`R173:R177`) đều chuẩn xác 100%.

### 2.6. Bảng 9 — Mở rộng quy mô trên bộ dữ liệu Rossmann (`NB06_rossmann_xgboost.ipynb`)
- 🟢 **`[ĐẠT 100%]` Chỉ số độ chính xác (RMSE, R², MAE) khớp tuyệt đối 100%:**
  - LR cơ sở: `RMSE = 1262.17`, `R² = 0.8293`, `MAE = 897.14`.
  - XGBoost thuần thời gian/trễ: `RMSE = 898.78`, `R² = 0.9134`, `MAE = 615.70`.
  - XGBoost + biến ngoại sinh: `RMSE = 840.16`, `R² = 0.9244`, `MAE = 576.20`.
  - Dòng đối chiếu `Store Item - XGBoost` (`R183`) tự động link bằng công thức (`=C18`, `=E18`, `=D18`, `=C112`) chuẩn xác.

- 🔴 **`[LỖI NGHIÊM TRỌNG - BẮT BUỘC SỬA]` Lệch thời gian huấn luyện Rossmann giữa Excel (`IS403_ThucNghiem.xlsx`) và Notebook `NB06_rossmann_xgboost.ipynb`:**
  - Đối chiếu trực tiếp Cell 8 của `NB06_rossmann_xgboost.ipynb` với sheet `SoSanh_BaiBao` (`F185:F187`) và `ThongTin_Chay` (`E13`):
    - **LR cơ sở:** Notebook = `0.0042` phút | Excel `F185` = `0.0042` phút *(Khớp)*.
    - **XGBoost thuần thời gian/trễ:** Notebook = **`0.3943` phút** | Excel `F186` = **`0.2662` phút** *(Lệch **−32,5%**!)*.
    - **XGBoost + biến ngoại sinh:** Notebook = **`0.6530` phút** | Excel `F187` = **`0.5622` phút** *(Lệch **−13,9%**!)*.
    - **Tổng thời gian tại `ThongTin_Chay!E13`:** Excel ghi **`0.83` phút** (tổng theo số cũ `0.0042 + 0.2662 + 0.5622`), trong khi tổng từ lần chạy mới nhất của `NB06` là **`1.05` phút** (`0.0042 + 0.3943 + 0.6530`).
  - *Cách sửa:* Cập nhật lại 2 ô `F186 = 0.3943`, `F187 = 0.6530` (sheet `SoSanh_BaiBao`) và `E13 = 1.05` (sheet `ThongTin_Chay`) để khớp 100% với tệp `NB06_rossmann_xgboost.ipynb` và `.html` nộp kèm.

### 2.7. Sheet `ThongTin_Chay` (`IS403_ThucNghiem.xlsx`)
- 🟢 **`[ĐẠT 100%]`** Các công thức đếm tiến độ (`J2=9`, `J3=9`, `J4=0`) hoạt động đúng.
- 🟡 **`[CẢNH BÁO NHỎ - NÊN CHỈNH]`** Cột `E` (Thời gian chạy) định dạng lẫn lộn giữa `0.0` (`E9, E10, E14, E15`) và `#,##0.00` (`E11, E12, E13`); cột `D` (mô tả text) dùng lẫn lộn dấu chấm thập phân (`B01–B03, B06`) và dấu phẩy thập phân (`B04, B05`). Nên đồng nhất về 1 chuẩn duy nhất.

---
*(Ghi chú: Toàn bộ số liệu gốc kiểm chứng được lưu tại `_audit_tmp/ground_truth_numbers.txt`. Tài liệu văn bản đã được trích xuất 100% vào `_audit_tmp/docs_text/`, sẵn sàng cho Chặng 2 kiểm toán Báo cáo Word và phản biện bài báo gốc.)*


---

## PHẦN 3: ĐỐI CHIẾU BÀI BÁO GỐC, ĐỘ LỆCH MÔ HÌNH & TRUY XUẤT NGUỒN GỐC MỌI SỐ LIỆU

### 3.1. Bảng xác nhận kiểm toán toàn văn 100% tài liệu cốt lõi (Manifest Chặng 2)

Thực hiện đúng quy tắc kiểm toán toàn văn không cắt xén, kiểm toán viên đã đọc trọn vẹn **100% nội dung** (đủ mọi tệp thành phần `_partN.txt`, từng trang, từng đoạn văn, từng bảng biểu) của đúng **7/7 tài liệu cốt lõi** trong `_audit_tmp/docs_text/` và đối chiếu trực tiếp với `_audit_tmp/ground_truth_numbers.txt` (1.381/1.381 dòng) cùng mã nguồn gốc:

| STT | Tài liệu cốt lõi | Loại tệp | Xác nhận đọc đủ Trang | Xác nhận đọc đủ Đoạn văn | Xác nhận đọc đủ Bảng (Ảnh) | Dung lượng văn bản & Số phần (`_partN`) | Trạng thái |
|---|---|---|---|---|---|---|---|
| 1 | `_ref_docs\Bài báo.pdf` *(Alsaif, 2026)* | `.pdf` | **14 / 14 trang** | Toàn văn (1.814 dòng trích xuất) | **10 / 10 bảng** *(Bảng 1–9 & Bảng A1)* | 68.095 ký tự — Đọc đủ **4 / 4 parts** | 🟢 **Đủ 100%** |
| 2 | `_ref_docs\Note buổi 1.docx` | `.docx` | — | **17 / 17 đoạn** | **0 / 0 bảng** *(0 ảnh)* | 2.200 ký tự — Đọc đủ **1 / 1 part** | 🟢 **Đủ 100%** |
| 3 | `docs\BaoCao_IS403_Draft.docm` *(bản mới cập nhật)* | `.docm` | — | **94 / 94 đoạn** *(92 có chữ)* | **6 / 6 bảng** *(**2 ảnh 300 DPI**)* | 30.495 ký tự thuần — Đọc đủ **1 / 1 part** (`BaoCao_IS403_Draft_new.txt`) | 🟢 **Đủ 100%** |
| 4 | `docs\Tuần 3\Draft_Kien_Muc21_22_32.docx` | `.docx` | — | **34 / 34 đoạn** | **2 / 2 bảng** *(1 ảnh)* | 9.086 ký tự — Đọc đủ **1 / 1 part** | 🟢 **Đủ 100%** |
| 5 | `docs\Tuần 3\Draft_Kiet_Muc231_31a_34.docx` | `.docx` | — | **19 / 19 đoạn** | **2 / 2 bảng** *(1 ảnh)* | 6.442 ký tự — Đọc đủ **1 / 1 part** | 🟢 **Đủ 100%** |
| 6 | `docs\Tuần 3\Draft_Duy_Muc232_31b.docx` | `.docx` | — | **27 / 27 đoạn** | **3 / 3 bảng** *(2 ảnh)* | 10.175 ký tự — Đọc đủ **1 / 1 part** | 🟢 **Đủ 100%** |
| 7 | `docs\Tuần 3\Draft_Khanh_Muc233_31c.docx` | `.docx` | — | **16 / 16 đoạn** | **3 / 3 bảng** *(2 ảnh)* | 4.809 ký tự — Đọc đủ **1 / 1 part** | 🟢 **Đủ 100%** |

- **Danh sách 14 / 21 tệp trong `_audit_tmp/extract_manifest.txt` được loại trừ (bỏ qua không đọc theo đúng quy định phạm vi để tránh nhiễu từ hướng dẫn nội bộ/nháp cũ):**
  1. `docs\Tom_tat_chi_phi_ton_kho.docx` *(tài liệu tóm tắt cũ)*
  2. `docs\Tuần 1\07_Phân công tuần 1.docx` *(phân công nội bộ Tuần 1)*
  3. `docs\Tuần 2\07_Phân công tuần 2.docx` *(phân công nội bộ Tuần 2)*
  4. `docs\Tuần 3\07_Phân công tuần 3.docx` *(phân công nội bộ Tuần 3)*
  5. `docs\Tuần 3\W3_bang5_so_lieu_thuc_Khanh.md` *(ghi chú số trung gian, đã có trong `Draft_Khanh` & CSV)*
  6. `docs\Tổng hợp tài liệu\01_Tóm tắt đề tài và phạm vi.pdf` *(tài liệu hướng dẫn nội bộ)*
  7. `docs\Tổng hợp tài liệu\02_Sổ đọc hiểu bài báo.pdf` *(tài liệu hướng dẫn nội bộ)*
  8. `docs\Tổng hợp tài liệu\03_Bảng thông số tái hiện.docx` *(tài liệu hướng dẫn nội bộ)*
  9. `docs\Tổng hợp tài liệu\04_Sổ nghi vấn và lời bài gốc.docx` *(tài liệu hướng dẫn nội bộ)*
  10. `docs\Tổng hợp tài liệu\05_Từ điển dữ liệu và quy ước tiền xử lý.docx` *(tài liệu hướng dẫn nội bộ)*
  11. `docs\Tổng hợp tài liệu\09_Hướng dẫn công cụ và code mẫu.docx` *(tài liệu hướng dẫn nội bộ)*
  12. `docs\Tổng hợp tài liệu\Bài báo.pdf` *(bản sao trùng lặp của `_ref_docs\Bài báo.pdf`)*
  13. `docs\Tổng hợp tài liệu\Giới thiệu tổng quan bài báo.pdf` *(tài liệu tóm tắt nội bộ)*
  14. `docs\Tổng hợp tài liệu\Sổ tay kiến thức nền.pdf` *(tài liệu ôn tập nội bộ)*

---

### 3.2. Kiểm tra độ lệch kết quả tái hiện so với bài báo gốc Alsaif (2026)

*Giải thích dễ hiểu cho người mới:* Trong khoa học dữ liệu, khi **tái hiện độc lập (reproduction)** một bài báo không công bố mã nguồn mở, kết quả không bao giờ giống 100% đến từng chữ số thập phân. Một đồ án xuất sắc không phải là "ép số cho giống bài báo", mà là phân biệt rạch ròi: **(1)** đâu là sai khác nhỏ tự nhiên do môi trường/ngẫu nhiên, và **(2)** đâu là sai khác lớn giúp phát hiện ra lỗi toán học hoặc điểm mập mờ trong chính bài báo gốc.

#### A. Nhóm chỉ số bám sát bài báo gốc (Lệch nhẹ chấp nhận được, giữ vững kết luận cốt lõi)

| Bảng & Nhóm chỉ số | Bài báo gốc (Alsaif, 2026) | Nhóm tái hiện (Parquet chuẩn) | Độ lệch tương đối / tuyệt đối | Giải thích vì sao lệch nhẹ là hợp lý |
|---|---|---|---|---|
| **Bảng 1 — XGBoost (Hạng 1)** | RMSE `7,95` · MAE `6,11` · R² `0,931` · MAPE `12,5%` | RMSE **`7,83`** (`7,8255`) · MAE **`6,03`** · R² **`0,9332`** · MAPE **`12,33%`** | RMSE **−1,57%**, R² **+0,0022** *(Khớp sát)* | Giữ vững **Hạng 1 tuyệt đối** trên mọi thước đo sai số. Chênh ~1,5% do bài báo không công bố `SEED`, không nêu rõ `tree_method` và công thức chi tiết của 3 cột STL. |
| **Bảng 1 — CNN** | RMSE `8,08` · MAE `6,21` · R² `0,929` · MAPE `12,4%` | RMSE **`8,04`** (`8,0406`) · MAE **`6,17`** · R² **`0,9295`** · MAPE **`12,48%`** | RMSE **−0,49%**, R² **+0,0005** *(Khớp rất sát)* | Gần như trùng khít bài báo gốc dưới kiến trúc chuẩn Bảng A1 (`Conv1D(32) → Conv1D(64) → Dense(50)`). |
| **Bảng 1 — LSTM, GRU, CNN-LSTM** | LSTM `8,64` · GRU `8,02` · CNN-LSTM `8,56` | LSTM **`8,30`** · GRU **`8,33`** · CNN-LSTM **`8,11`** | Từ **−5,28%** đến **+3,87%** *(Lệch nhẹ < 5,5%)* | Nằm hoàn toàn trong biên độ dao động tự nhiên của mạng học sâu khi bài báo ẩn hạt giống khởi tạo trọng số, cách chia 20% validation và số chiều đặc trưng đầu vào `d`. |
| **Bảng 1 — LR (Hạng 6 - Baseline)** | RMSE `9,33` · MAE `7,37` · R² `0,905` · MAPE `17,4%` | RMSE **`8,49`** (`8,4899`) · MAE **`6,62`** · R² **`0,9214`** · MAPE **`14,72%`** | RMSE **−9,00%**, R² **+0,0164** *(Tốt hơn bài báo)* | Vẫn đứng **Hạng 6 (cuối bảng)** đúng bản chất Baseline tuyến tính. Nhóm đạt sai số thấp hơn bài báo vì cung cấp đầy đủ 28 biến trễ `lag_1..lag_28` và Causal STL sạch nhiễu. |
| **Bảng 4 — RMSE trung bình 5 tháng** | LR `9,27` · XGB `7,94` · CNN `8,09` · LSTM `8,65` · GRU `8,04` · CNN-LSTM `8,56` | LR **`8,49`** · XGB **`7,81`** · CNN **`8,03`** · LSTM **`8,30`** · GRU **`8,32`** · CNN-LSTM **`8,11`** | 5/6 mô hình lệch **≤ 5,3%** (LR lệch −8,4%) | Phản ánh nhất quán kết quả Bảng 1 trên toàn bộ giai đoạn kiểm thử tháng 08–12/2017. |
| **Bảng 7 — Chi phí giữ hàng (`Ch`)** | XGB `504.665` · GRU `509.448` · CNN `509.949` · LSTM `552.959` · CNN-LSTM `540.243` ($) | XGB **`491.008`** · GRU **`492.612`** · CNN **`486.160`** · LSTM **`504.089`** · CNN-LSTM **`508.019`** ($) | Từ **−2,7%** đến **−8,8%** *(Bám sát)* | Lượng tồn kho an toàn $z \cdot \sigma = 1,65 \times \text{RMSE} \approx 13$ đơn vị/ngày đóng vai trò chi phối chính nên chi phí giữ hàng mô phỏng bám rất sát bài báo. |
| **Bảng 9 — Mở rộng Rossmann (XGBoost)** | RMSE `841,2` · MAE `612,3` · R² `0,946` | RMSE **`840,16`** · MAE **`576,20`** · R² **`0,9244`** | RMSE **−0,12%**, MAE **−5,90%** *(Khớp sát)* | RMSE khớp tới 99,88% dù bài báo không nêu rõ cách lọc ngày đóng cửa (`Open = 0`) và danh sách biến trễ cụ thể trên Rossmann. |

#### B. Nhóm chỉ số lệch rõ rệt / Đảo chiều kết luận & Đánh giá sức thuyết phục của lập luận phản biện

1. **Dấu của `Bias` âm đồng loạt và sự đổi chỗ thứ hạng của `GRU` (từ Hạng 2 xuống Hạng 5) ở Bảng 1:**
   - *Hiện tượng lệch:* Bài báo gốc có `Bias` gần 0 và dương nhẹ ở XGBoost (`+0,08`), GRU (`+0,09`), LSTM (`+0,21`); đồng thời GRU đứng Hạng 2 (`8,02`), sát nút XGBoost (`7,95`). Ngược lại, ở nhóm, 5/6 mô hình mang **Bias âm** (`XGB = -0,33`, `CNN-LSTM = -0,36`, `LSTM = -0,79`, `CNN = -0,84`, `GRU = -1,16`; riêng `LR = +0,74`) và GRU rơi xuống Hạng 5 (`8,33`).
   - *Đánh giá lập luận trong Word:* 🟡 **Đạt 80% — Cần bổ sung thêm 1 ý về GRU.** Duy (`Draft_Duy` mục 3.1b) và Khánh (`Draft_Khanh` mục 3.1c) đã giải thích đúng bản chất dữ liệu: doanh số giai đoạn Test cuối năm 2017 có mặt bằng tăng cao hơn giai đoạn học trọng số `Learn 80%` (`01/2013–08/2016`), nên các mô hình cây và mạng nơ-ron có xu hướng dự báo thấp hơn thực tế (`Bias = Dự báo − Thực tế < 0`), trong khi LR ngoại suy tuyến tính theo biến năm/xu hướng nên dự báo vọt dương (`+0,74`). Tuy nhiên, khi tổng hợp Bảng 1 chung, nhóm cần nhấn mạnh thêm rằng GRU dùng `64 units` (gấp đôi LSTM `32 units`, `24.641` tham số) dẫn đến hiện tượng hội tụ cực sớm trên tập dừng sớm (`best_epoch = 2`), làm mô hình chưa kịp thích nghi hết biên độ tăng trưởng của năm 2017 (`Bias = -1,16`), qua đó giải thích trọn vẹn vì sao GRU tụt từ Hạng 2 xuống Hạng 5.

2. **Chủ động phát hiện & sửa lỗi rò rỉ STL hai phía sang Causal STL một phía (N29) và kiểm chứng rò rỉ `monthlyavg` (N3):**
   - *Bằng chứng trong dự án:* Trong `NB02_mo_hinh_co_dien.ipynb` (lần chạy ngày 15/11/2026 trước khi sửa STL), phép phân rã STL hai phía truyền thống đã vô tình "nhìn trộm" tương lai, đẩy RMSE của XGBoost xuống mức đẹp giả tạo `7,3235` và LR xuống `7,7530`. Nhóm đã không chạy theo thành tích ảo mà tự thiết kế lại **Causal STL một phía** trong `utils.py` (khớp mùa vụ tuần `period=7, robust=True` chỉ trên `date <= train_end`, tính xu hướng bằng trung bình trượt mũ một phía `EWM(span=14)` trên chuỗi đã khử mùa vụ, rồi dịch lùi `.shift(1)` cả 3 cột), đưa RMSE về mức trung thực `7,8255` (XGBoost) và `8,4899` (LR). Đồng thời, thí nghiệm đối chứng N3 cô lập riêng biến `monthlyavg` chứng minh rò rỉ trung bình tháng chỉ làm giảm RMSE `-0,17%` (`7,8255` → `7,8119`).
   - *Đánh giá lập luận trong Word:* 🟡 **Cần bổ sung chi tiết kỹ thuật trong `Draft_Kien` (Mục 2.2.2).** Hiện Kiên mới mô tả khái quát Causal STL một phía, quên nêu tham số `period = 7`, `EWM(span = 14)` và chưa kể câu chuyện đối chứng đắt giá `7,3235` (STL hai phía rò rỉ) vs `7,8255` (Causal STL an toàn). Ngoài ra, nhóm cũng có thể chỉ ra thêm bất nhất ngay trong bài báo gốc: Mục 3.1 (tr. 4) bài báo viết dữ liệu có *"1.913 ngày và một số tổ hợp bị thiếu nên chỉ còn 913.000 dòng thay vì 956.500"*, trong khi thực tế 5 năm `2013–2017` có đúng **1.826 ngày** ($4 \times 365 + 366$) và $500 \times 1.826 = 913.000$ dòng (không thiếu bất kỳ ngày nào!), còn Mục 3.2 (tr. 5) bài báo lại nhắc tới biến *"holidays and promotions"* vốn hoàn toàn không tồn tại trong bộ Store Item!

3. **Bảng 3 — Kiểm định thống kê 7 cặp mô hình & Lỗi toán học của bài báo gốc (N17):**
   - *Hiện tượng lệch:* Bài báo kết luận 3 cặp (`XGBoost vs CNN`, `XGBoost vs GRU`, `GRU vs CNN`) không có ý nghĩa thống kê sau hiệu chỉnh Holm (`p > 0,05`), còn nhóm kết luận **cả 7/7 cặp đều có ý nghĩa thống kê rất mạnh** ($p_{\text{Holm}} \le 1,45 \times 10^{-5}$, $|d| > 1,05$ cho mọi cặp có XGBoost).
   - *Đánh giá lập luận trong Word (`Draft_Kien` Mục 3.2.1):* 🟢 **Rất thuyết phục ở phần vạch lỗi bài báo, nên bổ sung 1 câu giải thích cơ chế ghép cặp.**
     - Nhóm đã chỉ ra lỗi toán học không thể chối cãi ở **4/7 dòng của Bảng 3 bài báo gốc (tr. 9)**: giá trị `Effect size (Cohen's d)` nằm **ngoài hoàn toàn** khoảng tin cậy `95% CI` của chính nó (ví dụ `XGBoost vs LR`: bài báo ghi `d = 0,42` nhưng `95% CI = [1,28; 1,48]`; `XGBoost vs LSTM`: `d = 0,31` nhưng `CI = [0,58; 0,81]`). Nguyên nhân sâu xa là tác giả bài báo đã trộn lẫn 2 công thức khác nhau: tính `d` theo độ lệch chuẩn gộp của 2 mẫu độc lập ($\approx 0,42$), nhưng lại tính `95% CI` theo độ lệch chuẩn của hiệu số ghép cặp ($\approx 1,38$, rất gần giá trị `|-1,4339|` của nhóm!).
     - Để lập luận chặt chẽ 100% trước giảng viên, nhóm nên thêm 1 câu giải thích vì sao $p$-value của nhóm cực nhỏ (như `XGBoost vs CNN`: chênh RMSE tổng thể chỉ `0,21` đơn vị nhưng $t = -23,62, p = 2,30 \times 10^{-83}$): bởi trên 500 chuỗi có quy luật mùa vụ đồng dạng, XGBoost hạ sai số một cách **đồng loạt trên gần như cả 500 chuỗi**, làm độ lệch chuẩn hiệu số giữa các chuỗi rất nhỏ ($s_{\Delta} = 0,1900$).

4. **Bảng 4 & Bảng 6 — Độ ổn định theo tháng (`CV%`) và Số lượng tham số mạng học sâu (N13, N14, N25):**
   - *Hiện tượng lệch:* (i) `CV%` của nhóm cao hơn bài báo ở XGBoost (`6,75%` vs `2,14%`), CNN (`6,97%` vs `1,48%`), và mô hình ổn định nhất là **LSTM (`2,12%`)** chứ không phải CNN (`1,48%`) hay XGBoost. (ii) Số tham số mạng nơ-ron lệch hoàn toàn (`CNN: 105.093 vs 64.293`; `LSTM: 12.193 vs 7.435`; `GRU: 24.641 vs 32.791`; `CNN-LSTM: 14.337 vs 32.000`).
   - *Đánh giá lập luận trong Word (`Draft_Duy` & `Draft_Khanh`):* 🟢 **Đạt 10/10 — Cực kỳ chặt chẽ!**
     - Về `CV%`: Nhóm chỉ rõ hai điểm: thứ nhất, bài báo tự mâu thuẫn nội tại giữa Mục 4.2.3 (khen XGBoost ổn định nhất mọi tháng, dù tháng 12 ở Bảng 4 GRU `7,98 < 8,15` của XGBoost) và Mục 4.2.5 / Bảng 6 (khen CNN ổn định nhất `1,48%`); thứ hai, ở thực nghiệm nhóm, XGBoost và CNN bắt rất tốt nhịp giảm doanh số tháng 12/2017 làm RMSE tháng 12 giảm sâu (`6,97` và `7,28`), vô tình kéo độ lệch chuẩn giữa 5 tháng tăng lên. *(Phát hiện bổ sung của kiểm toán viên cho nhóm: Nếu bấm máy tính trực tiếp độ lệch chuẩn của 5 con số tháng 8–12 của GRU in ngay tại Bảng 4 bài báo gốc `[7.91, 8.18, 8.09, 8.05, 7.98]`, kết quả đúng chỉ là `0,103` theo mẫu hoặc `0,092` theo tổng thể — **không thể ra `0,15`** như bài báo in!)*
     - Về số tham số (`N25`): Duy chứng minh xuất sắc rằng riêng lớp `Flatten → Dense(50)` của CNN với cửa sổ $T=29$ đã có $29 \times 64 \times 50 + 50 = 92.850 > 64.293$ tham số. *(Phát hiện bổ sung cho Khánh: Với kiến trúc Bảng A1 `LSTM(32) → Dense(1)`, tổng tham số bắt buộc thỏa phương trình nguyên $128(d + 33) + 33$; thử với con số `7.435` của bài báo cho $(7.435 - 33) / 128 = 57,828125$ lẻ thập phân — chứng minh con số `7.435` và số tròn chẵn `32.000` trong Bảng 6 bài báo gốc là không thể sinh ra từ code Keras chuẩn!).*

5. **Bảng 5 — Tốc độ suy giảm dự báo đa bước (`-0,06%..+2,71%` so với `18%..27%` của bài báo — N15, N16, N18):**
   - *Đánh giá lập luận trong Word:* 🟢 **`Draft_Duy` & `Draft_Khanh` rất thuyết phục** khi chỉ ra: (i) mâu thuẫn mốc `1-day` giữa Bảng 5 và Bảng 1 của bài báo (XGBoost `7,23` vs `7,95`), (ii) bài báo nhiều khả năng dùng dự báo đệ quy (recursive) làm tích lũy sai số, còn nhóm dùng dự báo trực tiếp (Direct Multi-step) giữ nguyên đặc trưng lịch ngày đích $t$ và thống kê trung bình nhóm từ tập Train trên bộ dữ liệu có tính chu kỳ rất đều đặn.
   - *Phát hiện bổ sung của kiểm toán viên:* Ngay trong Bảng 5 bài báo gốc (tr. 10), với XGBoost có `1-day = 7,23` và `30-day = 9,23`, tốc độ suy giảm đúng phải là $(9,23 - 7,23) / 7,23 = \mathbf{27,66\% \approx 0,28}$ (cao nhất bảng!), nhưng tác giả bài báo tính nhầm thành **`0,18`** rồi in đậm kết luận XGBoost suy giảm thấp nhất!
   - 🟡 *Điểm cần sửa trong `Draft_Kien` (dòng 17 & 57):* Kiên diễn đạt là *"bổ sung các biến độ trễ đích trong `make_multistep_features`"* — dùng từ *"biến độ trễ đích"* rất nguy hiểm vì dễ làm giảng viên hiểu nhầm là lấy thông tin gần ngày đích gây rò rỉ! Thực tế hàm này **dịch lùi xa hơn thêm $h - 1$ ngày** đối với toàn bộ biến lịch sử. Cần thay bằng cách giải thích chuẩn xác của Duy và Khánh.

6. **Bảng 7 & Bảng 8 — Chi phí tồn kho & Phân tích độ nhạy tỷ lệ $C_s/C_h$ (N6, N19, N20, N22, N23):**
   - *Đánh giá lập luận trong `BaoCao_IS403_Draft.docm` (Mục 2.4 & Mục 3.3 bản mới):* 🟢 **Xuất sắc bậc nhất đồ án (10/10)** cả về phương pháp luận lẫn phân tích kết quả thực nghiệm! Nhóm đã chứng minh: (1) công thức (1) của bài báo ghi chu kỳ bảo vệ $R+L=4$ ngày ($\approx 189$ đơn vị tồn kho) mâu thuẫn trực tiếp với con số thực tế $\approx 13$ đơn vị của dự báo **1 ngày** trong Bảng 7 (N20); (2) 25 con số trong Bảng 7–8 của bài báo thực chất khớp khít (lệch $\le 3\text{ USD}$) với công thức tính thẳng từ `RMSE` và `Bias` thay vì mô phỏng từng ngày (N19); (3) giải thích rõ bằng giải tích lý do chi phí thiếu hàng mô phỏng thấp hơn hẳn bài báo: dưới phân phối chuẩn tại $z = 1,65$, hàm mất mát chuẩn tắc $L(1,65) = \phi(1,65) - 1,65[1 - \Phi(1,65)] \approx \mathbf{0,0206}$ thấp hơn hệ số xấp xỉ `0,05` của bài báo tới **`58,7%`**; và (4) việc tối ưu hóa $z^*$ theo định lý Newsvendor không chỉ tiết kiệm tới `26,69%` (`138.825 USD` cho XGBoost ở tỷ lệ `3:1`) mà còn **khôi phục hoàn toàn tính nhất quán thứ hạng** của cả 6 mô hình (xếp đúng theo thứ tự RMSE trên cả 3 tỷ lệ `3:1, 10:1, 20:1`).
   - 🟢 **Kiểm chứng số liệu Mục 3.3 (bản `.docm` mới):** Kiểm toán độc lập bằng Python trên toàn bộ **4 bảng mới** (`Bảng 3–6` nội bộ: mô phỏng `10:1` bổ sung LR, độ nhạy `3:1/10:1/20:1`, đánh giá $\sigma_{\text{val}}$ vs $\sigma_{\text{test}}$, và tối ưu $z^*$ Newsvendor — tổng cộng **>210 giá trị số**) cùng toàn bộ các con số ngoại suy/chênh lệch trong văn bản (`20.474 $`, `48.843 $/năm`, `86.017 $`, `205.204 $/năm`, `138.825 $`, `+29,9%..+83,4%`, `-27,5%..-56,3%`, `+0,89%..+13,01%`) xác nhận **khớp tuyệt đối 100% (0 ô sai lệch)** với `_audit_tmp/ground_truth_numbers.txt` và `runs/NB05_out/*.csv`, kèm đủ 2 biểu đồ 300 DPI nhúng trực tiếp!
   - 🟡 *Điểm nhỏ còn lại khi ghép bài:* Chỉ cần bổ sung 1 câu chú thích nguồn gốc hệ số `0,9545` sau công thức (6a)–(6b), sửa chênh lệch dòng LSTM ở Bảng 1 Mục 2.4 (`0,45` → `0,44`) và **đánh số lại toàn bộ bảng/hình/tham chiếu chéo** (`Bảng 1..6`, `Hình 1..2`, `Mục 2.2/2.3`) khi hợp nhất với 4 bản Draft Tuần 3.

---

### 3.3. Truy xuất nguồn gốc mọi con số & siêu tham số ("Không có số từ trên trời rơi xuống")

Kiểm toán viên đã rà quét toàn bộ các con số, siêu tham số, tham số vận hành và mốc cắt dữ liệu xuất hiện trong cả 5 tệp Word để phân loại vào:
- **Nguồn (A):** Ghi rõ trong bài báo gốc Alsaif (2026).
- **Nguồn (B):** Nhóm chủ động chuẩn hóa hợp lý (khi bài báo bỏ trống hoặc bất nhất), khớp 100% với code Python và Excel.
- **🔴 Nguồn (C — Vi phạm):** Con số "mồ côi", lấy từ bản chạy cũ nhiễm lỗi, mâu thuẫn trực tiếp với code/dữ liệu thực tế, hoặc chưa giải thích nguồn gốc!

#### Bảng truy xuất các thông số hợp lệ thuộc Nguồn (A) và Nguồn (B)

| Nhóm thông số | Giá trị cụ thể trong Word | Phân loại nguồn | Vị trí đối chiếu gốc (Bài báo / Code dự án) |
|---|---|---|---|
| **Quy mô & Chia tập Store Item** | `913.000` dòng (`10` store × `50` item × `1.826` ngày, `2013–2017`); Train `836.500` (`01/2013–07/2017`); Test `76.500` (`153` ngày, `08–12/2017`) | **(A)** *(đính chính `1.913` ngày sai của bài thành `1.826` ngày)* | Bài báo Mục 3.1, 4.1 & Bảng 2 (tr. 4, 7); `utils.py` dòng 26, 33–36. |
| **Chia tập Dừng sớm DL (80/20)** | Cắt tại `30/08/2016`: `669.000` dòng học (`1.338` ngày đầu) / `167.500` dòng dừng sớm (`335` ngày cuối `31/08/2016–31/07/2017`) | **(A) + (B)** *(bài ghi 80%/20%, nhóm cắt theo thời gian $\lfloor 1673 \times 0,8 \rfloor = 1338$ ngày)* | Bài báo Mục 4.1 & Bảng 2 (tr. 7); hàm `early_stop_split()` tại `utils.py` dòng 50–59. |
| **3 Fold mở rộng (Algorithm 2)** | Fold 1 (`Val 08–11/2016`), Fold 2 (`Val 12/2016–03/2017`), Fold 3 (`Val 04–07/2017`, mỗi fold 4 tháng) | **(A) + (B)** *(bài ghi min train 2 năm, val 4 tháng; nhóm chốt 3 mốc cụ thể trước Test)* | Bài báo Algorithm 2 dòng 1–2 (tr. 5); `FOLDS` tại `utils.py` dòng 21–25. |
| **Siêu tham số XGBoost (B02)** | `n_estimators=300`, `max_depth=6`, `learning_rate=0,05`, `subsample=0,8`, `colsample_bytree=0,8` \| Nhóm chốt thêm: `tree_method='hist'`, `SEED=42`, `early_stopping_rounds=20` (N10) | **(A)** cho 5 tham số chính + **(B)** cho `hist`, `SEED=42`, `patience=20` | Bài báo Bảng A1 (tr. 14); `NB02_mo_hinh_co_dien.ipynb` & `runs/B02_xgb.json`. |
| **Siêu tham số 4 mạng Học sâu (B03–B06)** | `Adam(lr=1e-3)`, `loss='mse'`, `max_epochs=100`, `patience=10`, `batch_size=64`; `CNN`: filters `32, 64`, `k=3`, `Dense(50)`; `LSTM(32, drop=0,2)`; `GRU(64, drop=0,2)`; `CNN-LSTM`: `Conv1D(32)`, `LSTM(32)`, `drop=0,3` \| Nhóm chốt: `T=29`, `padding='same'`, `ReLU`, không `MaxPooling`, `restore_best_weights=True`; đa bước Bảng 5 dùng `batch=128, epochs=20, patience=5` | **(A)** (Bảng A1 & Algorithm 1) + **(B)** cho các chi tiết Bảng A1 bỏ trống & chế độ rút gọn Bảng 5 | Bài báo Algorithm 1 dòng 18 (tr. 4) & Bảng A1 (tr. 14); `NB03_cnn_cnnlstm.ipynb`, `NB03_lstm_gru.ipynb` (đã giải thích rõ lý do trong `Draft_Duy` & `Draft_Khanh`). |
| **Tham số chi phí tồn kho (Bảng 7–8)** | `Ch = 0,50 $`, `Cs = 5,00 $` (`3:1 → 1,50 $`; `10:1 → 5,00 $`; `20:1 → 10,00 $`), `R = 1`, `L = 3`, `z = 1,65` (mức phục vụ 95% → `service_loss = 0,05`), doanh số TB Test `58,52`; Newsvendor `z* = 0,6745 / 1,3352 / 1,6684` | **(A)** cho toàn bộ tham số cơ sở + **(B)** cho `58,52` (tính từ Test) và `z*` (định lý Newsvendor) | Bài báo Mục 3.4.1, 4.3.2, 4.4 (tr. 6, 10, 11); `utils.py` dòng 39, 191–206 & `NB05_chi_phi_ton_kho.ipynb`. |
| **Thiết lập mở rộng Rossmann (Bảng 9)** | `1.115` cửa hàng, `01/01/2013–31/07/2015`; lọc `Open=1 & Sales>0` còn `844.338` dòng (`Train = 804.056` đến `19/06/2015`; `6 tuần cuối = 40.282` dòng từ `20/06–31/07/2015`), bỏ cột `Customers` | **(A)** (`1.115` store, `01/2013–07/2015`, validation `6 tuần`) + **(B)** (lọc ngày mở cửa, bỏ `Customers` chống rò rỉ) | Bài báo Mục 4.4 (tr. 10); `NB06_rossmann_xgboost.ipynb` Cell 4–8 (giải thích rất rõ trong `Draft_Kiet` Mục 3.4). |

#### Danh sách các con số 🔴 VI PHẠM / "MỒ CÔI" (Nguồn C) hoặc 🟡 THIẾU GIẢI THÍCH CẦU NỐI cần chỉnh sửa ngay

1. 🔴 **Thời gian chạy Rossmann `0,2662 phút` và `0,5622 phút` trong `Draft_Kiet_Muc231_31a_34.docx` (Bảng 2 & đoạn nhận xét Mục 3.4) — Số mồ côi không khớp Notebook nộp:**
   - Trong `NB06_rossmann_xgboost.ipynb` (Cell 9 và bản `.html`), thời gian chạy thực tế được lưu là **`0,3943 phút`** (XGBoost thuần thời gian) và **`0,6530 phút`** (XGBoost + ngoại sinh). Hai con số `0,2662` và `0,5622` trong bài viết của Kiệt (và trên Excel) là số từ lần chạy nháp cũ đã bị ghi đè, không còn dấu vết trong code nộp!

2. 🔴 **Con số dò tham số `RMSE trung bình = 7,2382` (cấu hình 8) trong `Draft_Kiet_Muc231_31a_34.docx` (Mục 2.3.1) — Sót lại từ bộ dữ liệu cũ nhiễm lỗi rò rỉ STL hai phía:**
   - Truy vết `NB02_mo_hinh_co_dien.ipynb` cho thấy bảng dò 30 lượt (`runs/XGB_10_configs_3fold.csv`, ngày 14/11/2026) được chạy trên **bộ dữ liệu cũ 65 đặc trưng trước khi sửa Causal STL** (khi đó Fold 3 của cấu hình chuẩn đạt `8,0244`, thấp giả tạo!). Sau khi sửa sang Causal STL một phía (64 đặc trưng), tại thí nghiệm N10 (Mục 3.1a ngay bên dưới), chính cấu hình đó trên Fold 3 ra **`RMSE Validation = 8,5474`**. Việc để nguyên con số `7,2382` mà không chạy lại (hoặc không chú thích rõ là chạy trên bản đặc trưng v1 trước khi vá STL) tạo ra mâu thuẫn nội tại ngay trong phần viết của Kiệt!

3. 🔴 **Con số `"Lag 1..30"` trong `Draft_Kien_Muc21_22_32.docx` (Mục 2.2.1, dòng 12) — Sai lệch với cả dữ liệu Parquet thực tế lẫn `utils.py`:**
   - Kiên viết *"Tất cả các đặc trưng độ trễ (Lag 1..30)"*. Kiểm tra trực tiếp 66 cột của `feat_full_v2.parquet` và `feat_val80_v2.parquet` cho thấy dữ liệu thực tế chỉ có **`lag_1` đến `lag_28` (28 cột độ trễ liên tiếp, không hề có `lag_29, lag_30`)**; thậm chí hàm `add_features()` hiện lưu trong `utils.py` (dòng 85) lại chỉ viết `for k in [1, 7, 14, 21, 28]:` (5 cột trễ!). Nhóm bắt buộc phải sửa văn bản thành `lag_1..lag_28` (28 biến trễ) và chú thích đồng bộ với `utils.py` để giảng viên kiểm code không bắt lỗi.

4. 🔴 **Hệ số thực nghiệm `0,9545` trong công thức (6a)–(6b) và sai số làm tròn `0,45` (dòng LSTM, Bảng 1) trong `BaoCao_IS403_Draft.docm` (Mục 2.4):**
   - Trong `utils.py` (dòng 184) và `NB05`, công thức tính thẳng (6a)–(6b) chứa hằng số `BIAS_COEF = 0,9545`. Đây là hệ số nhóm **ước lượng ngược từ số liệu Bảng 7 bài báo gốc** (tương ứng $\Phi(1,69) \approx 0,9545$), không có sẵn trong văn bản bài báo gốc. Trong `BaoCao_IS403_Draft.docm` (dòng 48–50), văn bản chưa giải thích rõ con số `0,9545` này được suy ra như thế nào — nếu không chú thích, người đọc sẽ coi đây là "hằng số rơi từ trên trời xuống".
   - Ngoài ra, tại Bảng 1 của `BaoCao_IS403_Draft.docm` (dòng 40, mô hình LSTM), cột Chênh lệch ghi `0,45` (lấy từ hai số đã làm tròn `14,47 − 14,02`), trong khi kết quả tính chính xác trong `NB05` (Cell 3) là `|-0,4416| = 0,44` (và dòng GRU là `|-0,4051| = 0,41` thay vì `0,40`).

5. 🟡 **Thiếu cầu nối giải thích số chiều đặc trưng `66 cột Parquet → 64 đặc trưng (LR/XGB) → d = 62 (DL Bảng 1) → d = 61 (CNN/CNN-LSTM Bảng 5)`:**
   - Trong các bản nháp của Duy và Khánh xuất hiện ngay `d = 62` và `d = 61`, còn `NB02` của Kiệt in `Số đặc trưng: 64`, nhưng chưa có đoạn văn nào bóc tách: từ **66 cột** của `feat_full_v2.parquet`, nhóm mô hình bảng (LR, XGBoost) bỏ `date` và `sales` nên dùng **64 đặc trưng** (`store, item, year` + 18 biến lịch + 28 biến trễ `lag_1..28` + 8 biến trượt/EWM + 4 thống kê nhóm + 3 biến STL); còn 4 mạng học sâu bỏ `date, store, item, year` nhưng đưa cột `sales` quá khứ ($t-29\dots t-1$) vào cửa sổ 3D nên có **`d = 62` đặc trưng** (riêng đa bước Bảng 5 của CNN & CNN-LSTM bỏ thêm cột `sales` nên còn **`d = 61`**, gồm `39` biến quá khứ + `18` biến lịch + `4` biến nhóm). Chỉ cần thêm 2 câu giải thích này vào Mục 2.2/2.3, mọi con số chiều dữ liệu sẽ khớp nhau hoàn hảo!

---

## PHẦN 4: RÀ SOÁT MÂU THUẪN CHÉO GIỮA CÁC FILE WORD, EXCEL & YÊU CẦU MÔN HỌC

### 4.1. Đối chiếu yêu cầu bắt buộc của Giảng viên tại `Note buổi 1.docx` (Trục 1)

| STT | Yêu cầu của Giảng viên (`Note buổi 1.docx`) | Trạng thái hiện tại | Nhận xét kiểm toán & Cảnh báo nguy cơ vi phạm |
|---|---|---|---|
| 1 | Lập trình bằng ngôn ngữ **Python**, sử dụng **Google Colab** (kết hợp Excel khi cần). | 🟢 **Đạt 100%** | Toàn bộ 10 notebook `.ipynb` chạy trên Google Colab + bảng đối chiếu tự động `IS403_ThucNghiem.xlsx`. |
| 2 | Dữ liệu **kinh doanh, thương mại, buôn bán** (tuyệt đối **không** dùng dữ liệu ảnh, **không** dùng y tế). | 🟢 **Đạt 100%** | Sử dụng 2 bộ dữ liệu doanh số bán lẻ thực tế trên Kaggle (*Store Item Demand* & *Rossmann Store Sales*). |
| 3 | Tối thiểu **6 phương pháp/thuật toán**, gồm cả thuật toán **đã học trong môn** và thuật toán **mới ngoài chương trình**. | 🟢 **Đạt 100%** | Đủ **6 mô hình dự báo**: trong chương trình có *Linear Regression* (kèm phân rã chuỗi *STL*, kiểm định *t-test/Wilcoxon*); ngoài chương trình có *XGBoost, 1D-CNN, LSTM, GRU, CNN-LSTM* và tối ưu tồn kho *(R, S) / Newsvendor*. |
| 4 | Đi đúng hướng đồ án: **Đọc – hiểu – thực nghiệm – trình bày lại một bài báo** phân tích dữ liệu kinh doanh (lấy được dataset + cài đặt lại thuật toán). | 🟢 **Đạt xuất sắc** | Tái hiện toàn diện bài báo *Alsaif (2026)* trên cả 2 dataset gốc, tự cài đặt toàn bộ pipeline và còn phản biện sâu sắc hơn chục điểm bất nhất của bài báo gốc. |
| 5 | Hiểu bản chất cách ra kết quả (dùng AI hỗ trợ code nhưng phải giải thích & tính tay được). | 🟢 **Đạt tốt** | Có kiểm chứng tính tay (Đề A.1 trong `NB01`), tự chứng minh công thức đếm tham số Keras và giải tích hóa công thức tồn kho. |
| 6 | Báo cáo viết dạng **bài báo khoa học**, độ dài **12–15 trang A4** (nộp cả `.docx`/LaTeX và `.pdf`), tinh thần **"ít chữ nhiều hình"**. | 🔴 **NGUY CƠ VI PHẠM CAO — CẦN HỢP NHẤT GẤP** | **(1) Chưa hợp nhất toàn bài:** `BaoCao_IS403_Draft.docm` bản mới đã hoàn thiện xuất sắc ~55% bài báo (Tóm tắt, Mục 1, Phương pháp tồn kho Mục 2.4, **đầy đủ Mục 3.3 Kết quả tồn kho 4 bảng + 2 ảnh 300 DPI**, Tài liệu tham khảo), nhưng **chưa ghép 4 bản nháp Tuần 3**, **đang khuyết Chương 4 (Kết luận)**, chưa bỏ đuôi `.docm` và chưa xuất `.pdf`.<br>**(2) Thiếu 1 hình & cần đồng bộ DPI:** Đã có **8/9 biểu đồ** nằm rải rác trong các tệp Word (`2` ảnh tồn kho 300 DPI rất đẹp trong `.docm` mới + `6` ảnh trong 4 bản Draft Tuần 3); hiện chỉ còn duy nhất **`H1_rmse_bar.png`** chưa nhúng vào tệp Word nào *(nhưng cần chèn lại bản 300 DPI cho `H4, H8` và vẽ lại `H4, H7`)*.<br>**(3) Nguy cơ lố trang & nhiều chữ:** Tổng dung lượng thô của 5 file hiện đã tăng lên **~61.000 ký tự (~10.500 từ)** + bảng trùng lặp (Bảng 5 lặp lại ở cả 4 bản nháp!). Khi ghép bắt buộc phải gộp bảng chung và cắt gọn văn xuôi để giữ đúng khung **12–15 trang A4, ít chữ nhiều hình**. |
| 7 | **Slide báo cáo tối đa 30 slide** (trình bày 15–20 phút, nộp trước ngày báo cáo 2 ngày kèm Source code). | 🔴 **ĐANG THIẾU TRONG DỰ ÁN** | Trong 148 tệp hiện tại chưa có tệp Slide thuyết trình (`.pptx`/`.pdf`). Nhóm cần soạn ngay bộ slide cô đọng ($\le 30$ trang, ưu tiên đưa 9 biểu đồ `H1–H9` và các bảng đối chiếu phản biện). |

---

### 4.2. Rà soát mâu thuẫn chéo giữa tất cả các tệp Word & Excel (Trục 4)

Đối chiếu chéo từng con số, thứ hạng, ký hiệu bảng/hình và thuật ngữ giữa `IS403_ThucNghiem.xlsx` ↔ `BaoCao_IS403_Draft.docm` ↔ `Draft_Kien` ↔ `Draft_Kiet` ↔ `Draft_Duy` ↔ `Draft_Khanh`, kiểm toán viên phát hiện **8 điểm không thống nhất** sau:

1. 🔴 **Mâu thuẫn 1 — Hai bộ số `CV%` (Bảng 6 & Hình H7) xung đột trực tiếp giữa `Draft_Khanh` / Hình H7 với 3 thành viên còn lại & Excel:**
   - **Excel (`SoSanh_BaiBao!G109:G124`), `Draft_Kien` (dòng 41), `Draft_Kiet` (dòng 20), `Draft_Duy` (dòng 28, 39):** Ghi `LSTM = 2,12%`, `CNN-LSTM = 3,61%`, `LR = 3,83%`, `GRU = 5,88%`, `XGBoost = 6,75%`, `CNN = 6,97%`.
   - **`Draft_Khanh` (dòng 25) & Biểu đồ `figs/H7_efficiency_stability.png` (vẽ từ `runs/W3_h7_efficiency_stability.csv`):** Lại ghi **`LSTM = 2,17%`**, **`XGBoost = 6,79%`**, **`GRU = 5,89%`**, `CNN = 6,97%` (và trên hình H7 còn vẽ `LR = 3,89%`, `CNN-LSTM = 3,70%`)!
   - *Nguyên nhân gốc:* Hàm `monthly_rmse()` trong `utils.py` lấy hai số đã làm tròn `0,18 / 8,30 = 2,17%`, còn Excel lấy `STDEV.S` chia `AVERAGE` trên 5 tháng nên ra `2,12%` (khớp sát Parquet gốc chưa làm tròn `2,1210%`). Nhóm bắt buộc phải chọn **1 bộ số duy nhất** (khuyến nghị chọn bộ số chuẩn Excel/Parquet: **`2,12%`**, **`3,61%`** [hoặc `3,64%`], **`3,83%`**, **`5,88%`** [hoặc `5,84%`], **`6,75%`**, **`6,97%`**) và **vẽ lại Hình H7** + sửa `Draft_Khanh` cho khớp 100%!

2. 🔴 **Mâu thuẫn 2 — Thời gian huấn luyện Rossmann lệch giữa Notebook `NB06` với Excel & `Draft_Kiet`:**
   - `NB06` = `0,0042` / **`0,3943`** / **`0,6530`** phút (tổng **`1,05`** phút) ↔ Excel & `Draft_Kiet` = `0,0042` / **`0,2662`** / **`0,5622`** phút (tổng **`0,83`** phút).

3. 🔴 **Mâu thuẫn 3 — Độ lệch thì thời gian ở Tóm tắt & Giới thiệu của `BaoCao_IS403_Draft.docm`:**
   - Dù bản cập nhật mới của `BaoCao_IS403_Draft.docm` đã bổ sung xong Mục 3.3 tồn kho, phần Tóm tắt (`P005`) và Giới thiệu (`P012, P014`) vẫn còn giữ nguyên văn cũ ghi Bảng 3, Bảng 5 và Rossmann là *"chuẩn bị cho giai đoạn kế tiếp / định hướng ở giai đoạn tiếp theo"*, mâu thuẫn hoàn toàn với 4 bản nháp Tuần 3 nơi toàn bộ kết quả Bảng 3, Bảng 5 và Bảng 9 (Rossmann) đã hoàn thành.

4. 🔴 **Mâu thuẫn 4 — Đánh số Bảng, Hình & tham chiếu mục xung đột hỗn loạn khi hợp nhất 5 tệp Word:**
   - Cùng là bảng dự báo đa bước: bài báo gốc gọi là **Bảng 5**, Kiên gọi là **Bảng 5**, Duy gọi là **Bảng 3.2**, Khánh gọi là **Bảng B**.
   - Trong `BaoCao_IS403_Draft.docm` bản mới, toàn bộ 6 bảng tồn kho và 2 hình tồn kho đang được đánh số độc lập từ **`Bảng 1` → `Bảng 6`** và **`Hình 1` → `Hình 2`** kèm nhiều tham chiếu nội bộ trong câu (`Mục 2.2`, `Mục 2.3`, `Bảng 3`, `Bảng 4`, `Bảng 6`, `Hình 1`, `Hình 2a/2b`), sẽ **đè trực tiếp** lên tên `Bảng 1–6` và `Hình 1–4` của phần mô hình khi ghép 4 bản Draft Tuần 3 vào!
   - Các bản Draft Tuần 3 vẫn gọi hình bằng mã nội bộ `Hình H2, H3, H4, H7, H8, H9` (và còn thiếu duy nhất `H1` chưa chèn vào Word), cần chuẩn hóa lại thành `Hình 1` → `Hình 9` theo đúng thứ tự xuất hiện.

5. 🟡 **Mâu thuẫn 5 — Không đồng nhất số chữ số thập phân (2 chữ số vs 4 chữ số) làm lệch tỷ lệ phần trăm giữa Excel và các bản Word:**
   - `Draft_Kiet` (Bảng 1: `8,4899`; `7,8255`) và `Draft_Khanh` (Bảng B: `8,1791`; `8,2980`) dùng 4 chữ số thập phân, trong khi Excel, `Draft_Kien`, `Draft_Duy` và Bảng A của `Draft_Khanh` dùng 2 chữ số thập phân (`8,49`; `7,83`; `8,30`; `8,33`).
   - Hệ quả: `Draft_Kiet` (dòng 19) ghi XGBoost giảm RMSE **`7,83%`** so với LR và **`1,57%`** so với bài báo (tính từ 4 chữ số), nhưng Excel (`G36`, `C19`) tính từ số 2 chữ số lại ra **`7,77%` (`7,8%`)** và **`1,51%` (`1,5%`)**! Tương tự, Degradation Rate của LR tính từ 4 chữ số (`NB02`) là **`+2,76%`**, nhưng trên Excel và Word của Kiên/Kiệt/Duy tính từ 2 chữ số là **`+2,71%`**.

6. 🟡 **Mâu thuẫn 6 — Định dạng `p-value` thiếu chuẩn mực trong Bảng 3 (`Draft_Kien` & Excel):**
   - Trong cùng Bảng 3 của `Draft_Kien`, 6 dòng đầu ghi `0,0000` ở cột `p` thô nhưng lại ghi `< 0,0001` ở cột `Holm`, còn dòng cuối ghi `1,45e-05` và `4,75e-09` (trộn 3 kiểu định dạng và vi phạm quy tắc thống kê không viết `p = 0`).

7. 🟡 **Mâu thuẫn 7 — Khác biệt nhẹ `SD` tháng của LR và CNN-LSTM giữa `Draft_Duy` và JSON (`0,32` vs `0,33`; `0,29` vs `0,30`):**
   - `Draft_Duy` (dòng 28, 39) lấy từ Excel (`0,3248 → 0,32` và `0,2926 → 0,29`), còn `runs/B01_lr.json` & `B06_cnnlstm.json` lấy từ Parquet chưa làm tròn từng tháng (`0,3254 → 0,33` và `0,2950 → 0,30`).

8. 🟡 **Mâu thuẫn 8 — Chưa đồng nhất thuật ngữ tập dữ liệu, lỗi chính tả & quy tắc viết hoa:**
   - 6 tuần cuối của Rossmann: `NB06` & bài báo gốc gọi là **`Validation`**, còn `Draft_Kiet` (dòng 27) gọi là **`Test`**.
   - Phần 80% đầu (`669.000` dòng): người gọi *"dòng học"*, người gọi *"giai đoạn Learn"*, trong khi `Draft_Kien` gọi cả tệp là *"Tập Dừng Sớm (Validation 80%)"* (rất dễ hiểu nhầm 80% là validation thay vì 80% learn + 20% validation!).
   - Lỗi chính tả trong `Draft_Kiet` dòng 38 (`"kếts quả"` → `"kết quả"`) và lỗi viết hoa tràn lan trong `Draft_Kien` (*"Tập Huấn Luyện, Tập Kiểm Thử, Học Sâu, Nhóm"*).

---

### 4.3. Bảng tổng hợp "Cầm tay chỉ việc": Đang ghi sai ở đâu → Số/Nội dung đúng là gì → Nên sửa thành câu nào

| STT | Tệp & Vị trí đang ghi sai / mâu thuẫn | Đang ghi là gì | Số / Nội dung đúng là gì | Câu văn chuẩn khuyến nghị sửa lại (có thể copy-paste trực tiếp) |
|---|---|---|---|---|
| 1 | 🔴 `Draft_Kiet_Muc231_31a_34.docx` *(Mục 3.4, Bảng 2 dòng 32–33 & dòng 37)* + `IS403_ThucNghiem.xlsx` *(`F186:F187`, `ThongTin_Chay!E13`)* | `XGBoost thuần thời gian: 0,2662 phút`; `XGBoost + ngoại sinh: 0,5622 phút` ("khoảng 0,56 phút"); Tổng `0,83 phút`. | Theo đúng `NB06` (Cell 9): **`0,3943 phút`** và **`0,6530 phút`**; Tổng = **`1,05 phút`**. | Trong Bảng 9 (Rossmann), sửa cột Phút thành **`0,0042`**, **`0,3943`**, **`0,6530`**. Câu nhận xét sửa thành: *"Khi đối chiếu với mốc tham khảo của bài báo gốc, RMSE của nhóm thấp hơn khoảng 0,12% và MAE thấp hơn 5,90%, với thời gian huấn luyện chỉ khoảng **0,65 phút** so với 18,50 phút."* |
| 2 | 🔴 `Draft_Khanh_Muc233_31c.docx` *(Mục 3.1c, dòng 25)* + Biểu đồ `figs/H7_efficiency_stability.png` | *"hệ số biến thiên CV từ RMSE các tháng chỉ 2,17%, thấp nhất nhóm; các giá trị đối chiếu là XGBoost 6,79%, CNN 6,97% và GRU 5,89%."* | Đồng bộ theo chuẩn Excel Bảng 6 (`Draft_Kien`, `Draft_Kiet`, `Draft_Duy`): LSTM **`2,12%`**, CNN-LSTM **`3,61%`**, LR **`3,83%`**, GRU **`5,88%`**, XGBoost **`6,75%`**, CNN **`6,97%`**. | Sửa câu trong Mục 3.1c thành: *"Dù LSTM chỉ xếp thứ tư về RMSE tổng thể, hệ số biến thiên theo tháng đạt **CV = 2,12%** (tính nhất quán theo Bảng 6), thấp nhất trong sáu mô hình; tiếp theo là CNN-LSTM (**3,61%**), LR (**3,83%**), GRU (**5,88%**), XGBoost (**6,75%**) và CNN (**6,97%**)."* *(Đồng thời cập nhật lại `W3_h7_efficiency_stability.csv` để xuất lại Hình H7 khớp số).* |
| 3 | 🔴 `Draft_Kien_Muc21_22_32.docx` *(Mục 2.2.1, dòng 12)* + chú thích `utils.py` | *"Tất cả các đặc trưng độ trễ (Lag 1..30), trung bình trượt (Rolling Mean 7..30 ngày)..."* | Bộ Parquet thực tế có **28 cột độ trễ liên tiếp (`lag_1` đến `lag_28`)**, cửa sổ trượt `7, 14, 30` ngày và EWM `7, 30` ngày. | Sửa thành: *"Tất cả **28 đặc trưng độ trễ trực tiếp (`lag_1` đến `lag_28`)**, trung bình và độ lệch chuẩn trượt trên cửa sổ 7, 14, 30 ngày cùng trung bình mũ EWM (span 7, 30) đều bắt buộc tính trên chuỗi đã dịch lùi 1 ngày (`.shift(1)`) và điền giá trị 0,0 cho các ô trống đầu chuỗi."* |
| 4 | 🔴 `Draft_Kiet_Muc231_31a_34.docx` *(Mục 2.3.1, dòng 8)* | *"Theo kết quả khảo sát, cấu hình số 8 đạt RMSE trung bình 7,2382."* *(không giải thích khác biệt với `8,5474` ở Mục 3.1a)* | Bảng dò 30 lượt được chạy trên bản đặc trưng trước khi vá Causal STL (hoặc nên chạy lại 30 lượt trên `feat_full_v2`). | Nếu không chạy lại GPU/CPU, bắt buộc sửa thành: *"Trong bước khảo sát sơ bộ 10 cấu hình trên 3 Fold mở rộng (30 lượt chạy ở giai đoạn tiền kiểm chứng trước khi cập nhật Causal STL một phía), cấu hình số 8 (`max_depth = 8, lr = 0,03, 500 cây`) đạt RMSE trung bình thấp nhất (7,2382); tuy nhiên trong lần chạy chính thức B02 trên `feat_full_v2`, nhóm giữ nguyên cấu hình chuẩn Bảng A1 của bài báo để đảm bảo đối chiếu công bằng."* |
| 5 | 🔴 `BaoCao_IS403_Draft.docm` *(Tóm tắt dòng 7 & Giới thiệu dòng 14, 16)* | Viết rằng Bảng 3, Bảng 5 và mở rộng Rossmann *"chuẩn bị cho giai đoạn kế tiếp / định hướng ở giai đoạn tiếp theo"*. | Cả 3 hạng mục (Bảng 3, Bảng 5, Bảng 9 Rossmann) **đã hoàn thành thực nghiệm 100%**. | Sửa câu cuối Tóm tắt thành: *"Cuối cùng, nghiên cứu kiểm chứng khả năng mở rộng trên bộ dữ liệu Rossmann Store Sales (1.115 cửa hàng, 844.338 bản ghi mở cửa) qua ba cấu hình đối chứng, xác nhận XGBoost kết hợp biến ngoại sinh giảm 33,44% RMSE so với mô hình tuyến tính cơ sở và đạt RMSE = 840,16 (bám sát mốc 841,20 của bài báo gốc)."* *(Cập nhật tương tự cho ý 2 và ý 4 ở Mục 1 Giới thiệu).* |
| 6 | 🟡 `BaoCao_IS403_Draft.docm` *(Mục 2.4, Bảng 1 dòng LSTM & công thức 6a–6b — đã xong Mục 3.3!)* | Bảng 1 dòng LSTM ghi chênh lệch `0,45`; công thức (6a)–(6b) chưa chú thích nguồn gốc hệ số `0,9545` *(Mục 3.3 đã hoàn thiện đầy đủ 4 bảng + 2 ảnh 300 DPI khớp 100%)*. | Dòng LSTM chênh chính xác **`0,44`** (`14,024 − 14,466 = −0,442`), dòng GRU chênh **`0,41`**; bổ sung 1 câu giải thích hệ số `0,9545` ngay dưới công thức (6a)–(6b). | Chú thích ngay sau công thức (6a)–(6b): *"trong đó hệ số thực nghiệm `0,9545` phản ánh tỷ lệ truyền dẫn của độ chệch trung bình vào chi phí giữ hàng/thiếu hàng được nhóm ước lượng ngược từ Bảng 7 của bài báo gốc."* *(Đồng thời đổi `0,45` → `0,44` ở dòng LSTM Bảng 1 Mục 2.4 và cập nhật lại số bảng/hình khi ghép toàn bài).* |
| 7 | 🟡 `Draft_Kien_Muc21_22_32.docx` *(Mục 2.2.2 dòng 16–17 & Mục 3.2.3 dòng 57)* | Mô tả thiếu `period=7, span=14`; dùng cụm từ dễ hiểu nhầm *"bổ sung các biến độ trễ đích trong `make_multistep_features`"*. | Causal STL khớp mùa vụ tuần (`period=7`) trên `date <= train_end`, xu hướng `EWM(span=14)` một phía + `.shift(1)`; đa bước **dịch lùi thêm `h − 1` ngày** cho 39 biến lịch sử. | Sửa Mục 2.2.2 thành: *"Nhóm ước lượng mẫu mùa vụ tuần bằng `STL(period = 7, robust = True)` chỉ trên dữ liệu `≤ train_end`, sau đó tính xu hướng trên chuỗi khử mùa vụ bằng trung bình trượt mũ một phía `EWM(span = 14)` và dịch lùi `.shift(1)` toàn bộ ba thành phần (`stl_trend, stl_seasonal, stl_resid`)."* Ở Mục 3.2.3, bỏ cụm *"biến độ trễ đích"* và gộp vào đoạn giải thích chuẩn của `Draft_Duy` (Mục 3.1b-b). |
| 8 | 🟡 `Draft_Kien_Muc21_22_32.docx` *(Bảng 3, dòng 25–31)* & `IS403_ThucNghiem.xlsx` *(`C46:F56`)* | Ghi `0,0000` ở cột `p t-test` và `p Wilcoxon`, trộn lẫn với `< 0,0001` và `1,45e-05`. | Không viết `p = 0,0000`; thống nhất ghi **`< 0,0001`** (hoặc ký hiệu mũ khoa học đồng bộ cho cả 7 dòng). | Trong Bảng 3 trên Word, đổi toàn bộ các ô `0,0000` thành **`< 0,0001`** (riêng dòng `GRU vs LSTM` ghi `1,45 × 10⁻⁵` cho t-test/Holm-t và `< 0,0001` hoặc `4,75 × 10⁻⁹` cho Wilcoxon/Holm-W) kèm chú thích dưới bảng: *"Mọi p-value nhỏ hơn $10^{-4}$ được ký hiệu là `< 0,0001`."* |
| 9 | 🟡 Mục 2.2 / 2.3 khi hợp nhất báo cáo *(cầu nối chiều đặc trưng & chính tả)* | Chưa giải thích vì sao Parquet có `66` cột, LR/XGB dùng `64`, DL dùng `d = 62` và `d = 61`; lỗi `"kếts quả"` (`Draft_Kiet` dòng 38). | Giải thích rõ phép lọc cột cho từng họ mô hình; sửa `"kếts quả"` → `"kết quả"`, chuẩn hóa tên tập `Train-80% (Learn)` / `Validation-20%` và đánh số lại `Bảng 1..11`, `Hình 1..9`. | Thêm vào đầu Mục 2.3: *"Từ tệp đặc trưng 66 cột, hai mô hình dạng bảng (LR, XGBoost) loại bỏ `date` và nhãn `sales` để sử dụng **64 đặc trưng**; bốn mạng học sâu loại bỏ thêm các mã định danh tĩnh (`store, item, year`) nhưng đưa chuỗi `sales` quá khứ ($t-29 \dots t-1$) vào cửa sổ trượt 3D nên có **d = 62** chiều đầu vào (riêng kịch bản đa bước của CNN và CNN-LSTM loại bỏ cột `sales` để còn **d = 61**, tránh rò rỉ ở $h > 1$)."* |


---

## PHẦN 5: NGHIỆM THU TOÀN BỘ BIỂU ĐỒ H1–H9 (KỸ THUẬT 300 DPI & SOI LỖI TRỰC QUAN)

Kiểm toán viên đã chạy kiểm tra kỹ thuật bằng Python (đọc kích thước pixel, dung lượng, siêu dữ liệu `PIL DPI` + chunk `pHYs` của PNG và mã băm `MD5`) trên toàn bộ **9 biểu đồ trong `figs/`** và **8 ảnh nhúng bên trong toàn bộ các tệp `.docx`/`.docm`** *(bao gồm 2 ảnh 300 DPI mới cập nhật trong `docs/BaoCao_IS403_Draft.docm` và 6 ảnh trong 4 bản Draft Tuần 3)*, đồng thời mở xem trực quan lần lượt từng biểu đồ để đối chiếu từng con số với `_audit_tmp/ground_truth_numbers.txt`.

### 5.1. Kiểm tra thông số kỹ thuật (Pixel, Dung lượng, DPI & Đối chiếu MD5 với tệp Word)

#### A. Bảng kiểm tra kỹ thuật 9 biểu đồ gốc trong thư mục `figs/`

| Mã hình | Tên tệp trong `figs/` | Kích thước (px) | Khổ in ở 300 DPI | Dung lượng | Metadata DPI (`pHYs`) | Trạng thái nhúng trong Word (`docs/`) | Đánh giá kỹ thuật |
|---|---|---:|---:|---:|---|---|---|
| **H1** | `H1_rmse_bar.png` | `2489 × 1394` | `8,30 × 4,65 in` | `123,00 KB` | `300 × 300` | 🔴 **Chưa nhúng vào bất kỳ file Word nào** | 🟢 Đạt chuẩn in 300 DPI |
| **H2** | `H2_monthly_rmse.png` | `2181 × 1261` | `7,27 × 4,20 in` | `289,06 KB` | `300 × 300` | 🟡 Nhúng trong `Draft_Duy` *(khác MD5)* | 🟢 Đạt chuẩn in 300 DPI |
| **H3** | `H3_horizon_degradation.png` | `2190 × 1269` | `7,30 × 4,23 in` | `183,19 KB` | `300 × 300` | 🟡 Nhúng trong `Draft_Duy` *(khác MD5)* | 🟢 Đạt chuẩn in 300 DPI |
| **H4** | `H4_actual_vs_pred.png` | **`1024 × 827`** | **`3,41 × 2,76 in`** | `165,68 KB` | `300 × 300` | 🔴 Nhúng trong `Draft_Khanh` *(tụt còn 150 DPI!)* | 🟡 **Khổ pixel hẹp** *(kéo rộng A4 chỉ còn ~162 DPI)* |
| **H5** | `H5_inventory_cost.png` | `2268 × 1333` | `7,56 × 4,44 in` | `175,81 KB` | `300 × 300` | 🟢 **Đã nhúng bản nâng cấp 300 DPI trong `BaoCao_IS403_Draft.docm`** *(khác MD5: `hinh1_chi_phi_ton_kho.png`, `1440×930 px`)* | 🟢 Đạt 300 DPI *(khuyên xuất bản `.docm` thay bản cũ trong `figs/`)* |
| **H6** | `H6_cost_sensitivity.png` | `3344 × 1332` | `11,15 × 4,44 in` | `310,17 KB` | `300 × 300` | 🟢 **Đã nhúng bản nâng cấp 300 DPI trong `BaoCao_IS403_Draft.docm`** *(khác MD5: `hinh2_do_nhay_va_toi_uu_z.png`, `1440×1770 px`, **đã bỏ `(N22)`**)* | 🟢 Đạt 300 DPI *(khuyên xuất bản `.docm` thay bản cũ dính `(N22)` ở `figs/`)* |
| **H7** | `H7_efficiency_stability.png` | **`936 × 831`** | **`3,12 × 2,77 in`** | `90,25 KB` | `300 × 300` | 🔴 Nhúng trong `Draft_Khanh` *(khác MD5, cùng sai số CV%)* | 🔴 **Khổ pixel quá nhỏ** *(kéo rộng A4 còn ~148 DPI)* + sai số |
| **H8** | `H8_rossmann_fi.png` | `2968 × 2068` | `9,89 × 6,89 in` | `176,06 KB` | `300 × 300` | 🔴 Nhúng trong `Draft_Kiet` *(bị nén, mất DPI!)* | 🟢 Bản `figs/` đạt chuẩn 300 DPI |
| **H9** | `H9_stat_tests.png` | `3154 × 1770` | `10,51 × 5,90 in` | `253,82 KB` | `300 × 300` | 🟢 Nhúng trong `Draft_Kien` ***(khớp MD5 100%)*** | 🟢 Đạt chuẩn in 300 DPI |

#### B. Đối chiếu toàn bộ ảnh nhúng trong các tệp Word (`docs/`) với bản gốc `figs/`

*Giải thích dễ hiểu:* Một ảnh có metadata ghi "300 DPI" nhưng chiều ngang chỉ rộng ~900–1.000 pixel (tức khổ gốc chỉ bằng ~8 cm) khi kéo rộng ra hết chiều ngang trang A4 (~16 cm) hoặc chiếu lên slide 16:9 sẽ bị giãn gấp đôi, làm mật độ điểm ảnh thực tế tụt xuống dưới 150 DPI và bị mờ răng cưa. Ngoài ra, nếu copy-paste ảnh qua Google Docs/Colab thay vì chèn trực tiếp file gốc từ `figs/`, Word thường tự nén ảnh và làm mất chuẩn 300 DPI.

| Tệp Word (`.docx` / `.docm`) | Ảnh nhúng (`word/media/`) | Kích thước & DPI trong Word | So sánh MD5 với `figs/` | Phát hiện cụ thể khi soi trực quan 2 bản |
|---|---|---|---|---|
| `docs/BaoCao_IS403_Draft.docm` *(bản cập nhật mới)* | `image1.png` *(`hinh1_chi_phi_ton_kho.png`)*<br>`image2.png` *(`hinh2_do_nhay_va_toi_uu_z.png`)* | `1440 × 930 px` · **`300 DPI`** · `129,21 KB`<br>`1440 × 1770 px` · **`300 DPI`** · `211,79 KB` | 🟢 **Bản nâng cấp 300 DPI** *(khác MD5, vượt trội bản cũ `figs/H5, H6`)* | **Đạt chuẩn xuất bản tạp chí (khổ 1 cột `4,80 in ≈ 12,2 cm` tại đúng 300 DPI):** khớp 100% số liệu, sạch tuyệt đối lỗi đè chữ, dùng trọn vẹn dấu phẩy thập phân `,` tiếng Việt, bỏ tiêu đề lặp trong ảnh và **đã gỡ sạch mã nội bộ `(N22)`** ở Hình 2! Khuyến nghị xuất 2 tệp này thay thế bản cũ trong `figs/H5` và `figs/H6`. *(Lưu ý: tệp cũ `Tom_tat_chi_phi_ton_kho.docx` vẫn có 0 ảnh và duy nhất `H1_rmse_bar.png` chưa được nhúng vào bất kỳ tệp Word nào).* |
| `docs/Tuần 3/Draft_Kien_Muc21_22_32.docx` | `image1.png` *(H9)* | `3154 × 1770 px` · `300 DPI` · `253,82 KB` | 🟢 **Khớp MD5 100%** (`eebe5437...`) | Ảnh nhúng là bản gốc chuẩn từ `figs/H9_stat_tests.png`. |
| `docs/Tuần 3/Draft_Duy_Muc232_31b.docx` | `image1.png` *(H2)*<br>`image2.png` *(H3)* | `2149 × 1200 px` · `300 DPI` · `264,43 KB`<br>`2183 × 1208 px` · `300 DPI` · `180,04 KB` | 🟡 **Khác MD5** *(cả H2 & H3)* | Số liệu giống hệt bản `figs/`, nhưng là bản xuất cũ hơn: trên `H2` trong Word trục Y chia bước `0,5` (`7.0–8.5`) còn `figs/H2` chia mịn bước `0,25` (`7.00–8.75`); `H3` trong Word hơi dẹt hơn (`1208` vs `1269 px`). Nên thay bằng bản mới nhất trong `figs/` khi ghép báo cáo. |
| `docs/Tuần 3/Draft_Khanh_Muc233_31c.docx` | `image1.png` *(H4)*<br>`image2.png` *(H7)* | **`514 × 416 px` · `150,01 DPI`** · `73,51 KB`<br>`936 × 858 px` · `300 DPI` · `92,14 KB` | 🔴 **Khác MD5 & Không đạt 300 DPI (H4)** | **(1) H4 trong Word bị vỡ nét nghiêm trọng:** chỉ còn `514 × 416 px` và `150 DPI` (mất 75% số điểm ảnh so với `figs/H4`), nhiều khả năng do lưu ảnh xem trước trực tiếp trên Colab.<br>**(2) H7 lệch bản:** Bản H7 trong Word (`936 × 858 px`, ngày 28/11) có hộp nền trắng sau nhãn CV%, còn bản `figs/H7` (`936 × 831 px`, ngày 30/11) lại bị mất hộp nền trắng làm đường kẻ cam gạch ngang chữ xấu hơn — và **cả hai bản đều sai số CV% so với Bảng 6**! |
| `docs/Tuần 3/Draft_Kiet_Muc231_31a_34.docx` | `image1.png` *(H8)* | `2047 × 1426 px` · **`DPI = None`** · `87,29 KB` | 🔴 **Khác MD5 & Mất metadata DPI** | Bản nhúng bị giảm kích thước từ `2968 × 2068 px` xuống `2047 × 1426 px`, giảm một nửa dung lượng (`87,29 KB` vs `176,06 KB`) và **bị xóa sạch thông tin DPI**. Khi ghép báo cáo chính thức bắt buộc phải chèn lại từ `figs/H8_rossmann_fi.png`. |

---

### 5.2. Soi trực quan & đối chiếu số liệu chi tiết từng biểu đồ (H1–H9)

1. **`H1_rmse_bar.png` — So sánh RMSE: Bài báo vs Nhóm (Bảng 1)**
   - **Kiểm tra số liệu:** 🟢 **Khớp 100% với `ground_truth_numbers.txt`:** LR (`9.33` vs `8.49`, `+0.0%`), XGBoost (`7.95` vs `7.83`, `+7.8%`), CNN (`8.08` vs `8.04`, `+5.3%`), LSTM (`8.64` vs `8.30`, `+2.2%`), GRU (`8.02` vs `8.33`, `+1.9%`), CNN-LSTM (`8.56` vs `8.11`, `+4.5%`).
   - **Soi trực quan:** 🟢 Rất sắc nét, khoảng trống thoáng, hoàn toàn không bị đè chữ hay cắt nhãn; bảng màu xanh nhạt/xanh đậm tương phản tốt khi in đen trắng lẫn chiếu slide.
   - **Điểm cần chỉnh nhỏ:** 🟡 Tiêu đề trên hình có tiền tố nội bộ `"H1 — "` (nên bỏ để đồng nhất với tên hình đặt ở chú thích Word); chưa được chèn vào bản Word nào.

2. **`H2_monthly_rmse.png` — Biến động RMSE theo 5 tháng Test (Bảng 4)**
   - **Kiểm tra số liệu:** 🟢 **Khớp 100% với Excel Bảng 4:** 30 điểm tháng 08–12/2017 và chú thích `TB`/`SD` khớp hoàn toàn Excel (`LR: 8.49 / 0.32`, `XGBoost: 7.81 / 0.53`, `CNN: 8.03 / 0.56`, `LSTM: 8.30 / 0.18`, `GRU: 8.32 / 0.49`, `CNN-LSTM: 8.11 / 0.29`). *(Lưu ý nhỏ đã nêu ở Chặng 1: `SD` từ Parquet chưa làm tròn của LR là `0,33` và CNN-LSTM là `0,30`, chênh `0,01` so với Excel `0,32` và `0,29`).*
   - **Soi trực quan:** 🟢 Bố cục đẹp, sắc nét, ký hiệu điểm (`vuông, tròn, tam giác, thoi, tam giác ngược, dấu cộng`) giúp phân biệt tốt ngay cả khi 4 đường tụ sát nhau ở tháng `08/2017` và `11/2017`. Chú thích đặt ngoài phía dưới rất thoáng.

3. **`H3_horizon_degradation.png` — Biến động RMSE theo chân trời đa bước `h = 1, 7, 14, 30` (Bảng 5)**
   - **Kiểm tra số liệu:** 🟢 **Khớp 100% với Excel Bảng 5:** Cả 24 điểm và 6 chỉ số suy giảm ở chú thích (`LR +2.71%`, `XGBoost 0.00%`, `CNN +2.04%`, `LSTM +0.01%`, `GRU +1.40%`, `CNN-LSTM -0.06%`) đều khớp đúng Excel. *(Nếu nhóm đồng nhất nhập 4 chữ số thập phân cho LR và XGBoost trên Excel như khuyến nghị Chặng 1 thì LR là `+2,76%` và XGBoost là `-0,01%`).*
   - **Soi trực quan:** 🟢 Xuất sắc! Các đường tách bạch rõ ràng, trục ngang chia đúng tỷ lệ số học `h = 1, 7, 14, 30`, không có bất kỳ lỗi đè chữ hay cắt lề nào.

4. **`H4_actual_vs_pred.png` — Doanh số thực tế và dự báo (`Store 1 – Item 1`, Test 2017)**
   - **Kiểm tra số liệu:** 🟢 **Khớp dữ liệu gốc `preds/B02_xgb_preds.parquet`:** Chuỗi `Store 1 – Item 1` tập Test gồm 153 ngày, doanh số thực tế dao động trong khoảng `6–38` sản phẩm/ngày và dự báo XGBoost trong khoảng `12,79–30,26`, hoàn toàn khớp với đường vẽ.
   - **Soi trực quan:** 🔴 **`[LỖI TRỰC QUAN NGHIÊM TRỌNG - BẮT BUỘC VẼ LẠI]`**
     1. **Đè chữ vào đồ thị:** Chú thích (`Thực tế, XGBoost, GRU, CNN`) đặt ngay bên trong vùng vẽ với nền trong suốt, khiến các đỉnh doanh số màu đen tháng 09/2017 (`y = 37`) cắt ngang chữ `"Thực tế"` và đỉnh tháng 11/2017 (`y = 34`) đè thẳng lên ký hiệu đường xanh của `"CNN"`.
     2. **Rối mắt, không phân biệt được 3 mô hình:** Dồn cả 153 ngày vào khung ngang hẹp chỉ `3,41 inch` (`1024 × 827 px`) làm 3 đường dự báo (XGBoost, GRU, CNN) chập vào nhau và bị đường đen dày che khuất.
     3. **Lỗi nhãn trục & độ phân giải bản Word:** Trục ngang ghi `"Tháng (2017)"` nhưng mốc ngoài cùng lại là `01/2018`; bản nhúng trong `Draft_Khanh` bị tụt xuống `150 DPI` (`514 × 416 px`).
   - *Cách sửa:* Vẽ lại với kích thước rộng `figsize=(10, 4.2)` ở `300 DPI` (~`3000 × 1260 px`), đưa chú thích lên phía trên ngoài khung vẽ (`bbox_to_anchor`), giảm độ dày nét `Thực tế` hoặc chọn hiển thị phóng to 60 ngày cuối (hoặc 2 khung: toàn kỳ + phóng to 1 tháng) để thấy rõ độ bám của từng mô hình.

5. **`H5_inventory_cost.png` & bản nâng cấp trong `.docm` (`hinh1_chi_phi_ton_kho.png`) — So sánh chi phí giữ hàng & thiếu hàng ở tỷ lệ `10:1, z = 1,65` (Bảng 7)**
   - **Kiểm tra số liệu:** 🟢 **Khớp 100% với `runs/NB05_out/k2_bang7_mophong.csv` và Excel Bảng 7** trên cả hai phiên bản:
     - `XGBoost`: Giữ `491,0k` (`491.008`), Thiếu `97,0k` (`97.015`), Tổng `588,0k` (`588.023`), Tỷ trọng thiếu `16,5%`.
     - `CNN`: Giữ `486,2k` (`486.160`), Thiếu `109,7k` (`109.724`), Tổng `595,9k` (`595.884`), Tỷ trọng thiếu `18,4%`.
     - `GRU`: Giữ `492,6k` (`492.612`), Thiếu `111,3k` (`111.261`), Tổng `603,9k` (`603.873`), Tỷ trọng thiếu `18,4%`.
     - `CNN-LSTM`: Giữ `508,0k` (`508.019`), Thiếu `100,3k` (`100.298`), Tổng `608,3k` (`608.317`), Tỷ trọng thiếu `16,5%`.
     - `LSTM`: Giữ `504,1k` (`504.089`), Thiếu `104,4k` (`104.408`), Tổng `608,5k` (`608.497`), Tỷ trọng thiếu `17,2%`.
     - `LR`: Giữ `574,1k` (`574.103`), Thiếu `99,9k` (`99.937`), Tổng `674,0k` (`674.040`), Tỷ trọng thiếu `14,8%`.
   - **Soi trực quan bản mới trong `BaoCao_IS403_Draft.docm` (`hinh1_chi_phi_ton_kho.png`, `1440 × 930 px`, `300 DPI`):** 🟢 **Đạt chuẩn xuất bản tạp chí — VƯỢT TRỘI bản cũ `figs/H5`!** Ảnh mới đã bỏ tiêu đề lặp trong hình (chỉ dùng caption Word chuẩn học thuật), chuyển toàn bộ số sang **dấu phẩy `,` tiếng Việt** (`0,50 USD`, `5,00 USD`, `588,0k`, `16,5%`), và đưa phần trăm tỷ trọng thiếu hàng vào ngay bên trong thanh màu cam dưới dòng giá trị nên khoảng trống phía trên đỉnh cột cực kỳ thoáng (khắc phục hoàn toàn lỗi dòng chữ `(Thiếu 14.8%)` đè lên đường lưới ngang `700` của bản cũ).
   - **Đề xuất đồng bộ:** 🟢 Xuất `hinh1_chi_phi_ton_kho.png` từ `.docm` ghi đè thay cho `figs/H5_inventory_cost.png` để đồng nhất Word và thư mục `figs/` *(khổ `4,80 × 3,10 in` rất vừa vặn khổ cột chữ bài báo A4/LNCS)*.

6. **`H6_cost_sensitivity.png` & bản nâng cấp trong `.docm` (`hinh2_do_nhay_va_toi_uu_z.png`) — Độ nhạy tổng chi phí theo $C_s/C_h$ & Hiệu quả tối ưu $z^*$ Newsvendor (Bảng 8)**
   - **Kiểm tra số liệu:** 🟢 **Khớp 100% với `k2_bang8_mophong.csv`, `k4_z_toi_uu.csv`, `z_newsvendor.csv`** trên cả hai phiên bản:
     - Khung (a): Đường chi phí 6 mô hình tại `3:1`, `10:1`, `20:1` khớp chính xác Bảng 8.
     - Khung (b): Các mốc `z*` (`0,6745`, `1,3352`, `1,6684` — bản `.docm` hiển thị đủ 4 chữ số khớp tuyệt đối Bảng 2 & Bảng 6!) và toàn bộ 12 nhãn phần trăm giảm chi phí (`3:1`: `26,7`, `24,9`, `24,4`, `26,8`, `25,8`, `29,0`; `10:1`: `2,9`, `1,7`, `1,6`, `3,0`, `2,4`, `4,4`) khớp 100% với `k4_z_toi_uu.csv`.
   - **Soi trực quan bản mới trong `BaoCao_IS403_Draft.docm` (`hinh2_do_nhay_va_toi_uu_z.png`, `1440 × 1770 px`, `300 DPI`):** 🟢 **ĐÃ SỬA TRIỆT ĐỂ LỖI CŨ & ĐẠT CHUẨN 10/10!**
     1. **Đã xóa sạch mã nội bộ `"(N22)"`**: Tiêu đề khung (b) hiện là **`(b) Hiệu quả của hệ số tối ưu z* so với z = 1,65`** rất trang trọng, chuẩn học thuật.
     2. **Xếp dọc `(a)` trên `(b)` tối ưu cho báo cáo A4**, chữ trục ngang đặt nằm ngang dễ đọc (không xoay nghiêng như bản cũ), dùng **100% dấu phẩy `,` tiếng Việt**, không còn lỗi nhãn `29,0` chạm đường lưới ngang `30` như `figs/H6` cũ; phần văn bản Mục 3.3 (`P074`) cũng đã giải thích rõ lý do các cột đỏ `20:1` rất mảnh (`−0,04%` đến `−0,25%`).
   - **Đề xuất đồng bộ:** 🟢 Dùng ngay `hinh2_do_nhay_va_toi_uu_z.png` thay thế cho `figs/H6_cost_sensitivity.png` để xóa triệt để bản cũ còn mã `(N22)` *(khi làm Slide 16:9 ngang có thể đặt ảnh này bên nửa phải slide hoặc tách khung `(a)` và `(b)` sang 2 slide)*.

7. **`H7_efficiency_stability.png` — Thời gian huấn luyện và Độ ổn định `CV 5 tháng (%)` (Bảng 6)**
   - **Kiểm tra số liệu — PHÁT HIỆN LỆCH NHÃN `CV%` NGHIÊM TRỌNG:** 🔴 **`[LỖI NGHIÊM TRỌNG - BẮT BUỘC SỬA & VẼ LẠI]`**
     - Cột thời gian huấn luyện (`0.1`, `1.1`, `19.1`, `24.9`, `14.6`, `23.9` phút) khớp với Bảng 6.
     - **Tuy nhiên, 5/6 nhãn `CV%` in trực tiếp trên biểu đồ H7 ĐANG LỆCH SO VỚI EXCEL BẢNG 6 & PARQUET GỐC:**

     | Mô hình | Nhãn `CV%` đang in trên Hình H7 (`W3_h7_*.csv` & `runs/B0x.json`) | `CV%` chuẩn trên Excel Bảng 6 (`STDEV.S / AVERAGE` từ 5 tháng) | `CV%` tính trực tiếp từ Parquet gốc (`ddof=1`, chưa làm tròn) | Độ lệch (H7 − Excel) |
     |---|---:|---:|---:|---:|
     | **LR** | **`3.89%`** | `3,83%` | `3,83%` (`3,8346%`) | **`+0,06%`** |
     | **XGBoost** | **`6.79%`** | `6,75%` | `6,75%` (`6,7539%`) | **`+0,04%`** |
     | **CNN** | `6.97%` | `6,97%` | `6,96%` (`6,9624%`) | `0,00%` |
     | **LSTM** | **`2.17%`** | **`2,12%`** | **`2,12%`** (`2,1210%`) | **`+0,05%`** |
     | **GRU** | **`5.89%`** | `5,88%` | `5,84%` (`5,8441%`) | **`+0,01%`** *(+0,05% vs Parquet)* |
     | **CNN-LSTM** | **`3.70%`** | **`3,61%`** | **`3,64%`** (`3,6398%`) | **`+0,09%`** |

     - *Nguyên nhân gốc:* Mã vẽ H7 đọc từ `runs/W3_h7_efficiency_stability.csv` vốn chép lại trường `CV_pct` trong `runs/B01..B06.json`. Trong `utils.py`, `CV_pct` bị tính bằng cách lấy `Std_5M` và `Mean_5M` **đã làm tròn 2 chữ số** chia cho nhau (ví dụ LSTM: `0,18 / 8,30 = 2,17%`; CNN-LSTM: `0,30 / 8,11 = 3,70%`), gây sai số làm tròn tích lũy lên tới `+0,09` điểm phần trăm và làm Hình H7 **tự mâu thuẫn với Bảng 6** trong cùng báo cáo!
   - **Soi trực quan:** 🔴 **`[LỖI ĐÈ CHỮ NGHIÊM TRỌNG]`**
     1. Trên bản `figs/H7_efficiency_stability.png`, đường gấp khúc màu cam **cắt ngang trực tiếp** qua 4 nhãn số: **`3.89%`** (gạch qua `%`), **`2.17%`** (đè giữa cột xanh và đỉnh góc nhọn cam), **`14.6`** (đường cam cắt giữa số), và **`3.70%`** (chữ đen nằm lọt giữa cột xanh đậm bị đường cam gạch qua, rất khó đọc!).
     2. Khung ảnh quá bé (`936 × 831 px`, `3,12 × 2,77 in`), nhỏ nhất trong 9 hình; khi đưa lên báo cáo hoặc slide sẽ bị mờ hoặc quá chật.
     3. Không nhất quán nhãn: chú thích ghi `"CV tháng (%)"` còn trục phải ghi `"CV 5 tháng (%)"`; tiêu đề mang tiền tố `"H7."`.
   - *Cách sửa:* Cập nhật bộ số `CV%` trong `W3_h7_efficiency_stability.csv` về đúng chuẩn Bảng 6 (`3,83%`, `6,75%`, `6,97%`, `2,12%`, `5,88%`, `3,61%` — hoặc bộ Parquet gốc `3,83%`, `6,75%`, `6,96%`, `2,12%`, `5,84%`, `3,64%`), tăng khung lên `figsize=(8, 4.8)` ở `300 DPI` (~`2400 × 1440 px`), và dùng nền nhãn trắng (`bbox`) kèm dịch chuyển offset cho từng điểm (đặc biệt đẩy `2,12%` xuống dưới điểm tròn và tách `3,61%` ra khỏi cột xanh) để hoàn toàn không bị đè nét.

8. **`H8_rossmann_fi.png` — Top 20 đặc trưng quan trọng trên bộ dữ liệu Rossmann (`XGBoost + ngoại sinh`)**
   - **Kiểm tra số liệu:** 🟢 **Khớp 100% với Cell 9 của `NB06_rossmann_xgboost.ipynb`:** Đứng đầu là `lag_14` (~`0,242`), `roll_mean_28` (~`0,230`), `Promo` (~`0,132`), `roll_mean_14` (~`0,126`), `lag_28` (~`0,059`), khẳng định vai trò cốt lõi của trễ 2 tuần, xu hướng tháng và biến khuyến mãi ngoại sinh `Promo`.
   - **Soi trực quan:** 🟢 Rất sắc nét (`2968 × 2068 px`), không bị cắt chữ hay đè nhãn.
   - **Điểm cần chỉnh nhỏ:** 🟡 (1) Nên in thêm giá trị số nhỏ cuối mỗi thanh ngang để dễ đọc 10 biến phía dưới; (2) Tên cột `PromoInterval_nan` và `StateHoliday_0` còn mang nguyên dạng tên biến mã hóa thô từ Pandas (`get_dummies`), nên Việt hóa hoặc chú thích rõ trong caption là *"Không có lịch khuyến mãi định kỳ (`PromoInterval = NaN`)"* và *"Ngày thường không nghỉ lễ (`StateHoliday = 0`)"*; (3) Thay bản ảnh bị nén mất DPI trong `Draft_Kiet` bằng bản gốc `figs/H8_rossmann_fi.png`.

9. **`H9_stat_tests.png` — Biểu đồ Forest Plot kiểm định thống kê & Cohen's d (Bảng 3, `n = 500` chuỗi)**
   - **Kiểm tra số liệu:** 🟢 **Khớp tuyệt đối 100% đến 4 chữ số thập phân** với `runs/bang3_kiem_dinh_2111.csv` và `ground_truth_numbers.txt` trên cả 7 cặp (`XGB vs LR: -1,4339 [-1,5587; -1,3090]`, `XGB vs CNN: -1,0564 [-1,1658; -0,9470]`, `XGB vs LSTM: -1,2803 [-1,3985; -1,1620]`, `XGB vs GRU: -1,5037 [-1,6317; -1,3758]`, `XGB vs CNN-LSTM: -1,0729 [-1,1829; -0,9628]`, `GRU vs CNN: 1,0578 [0,9483; 1,1673]`, `GRU vs LSTM: 0,1959 [0,1074; 0,2844]`).
   - **Soi trực quan:** 🟡 **`[CẢNH BÁO NHỎ - NÊN CHỈNH]`**
     1. **Đường nét đứt mốc `0` gạch ngang qua chữ của 5/7 dòng:** Toàn bộ 5 nhãn chữ của 5 cặp có XGBoost (nằm bên trái trục `0`) đều kéo dài sang phải và bị đường thẳng đứng nét đứt `x = 0` cắt trực tiếp qua các chữ số (`CI:`, `-1,3985`, `-1,3758`).
     2. **Khoảng trắng thừa lớn bên phải:** Trục ngang kéo dài tận tới `+3` dù điểm lớn nhất chỉ là `1,1673`, khiến phần biểu đồ bị lệch sang trái. Nếu đặt cột nhãn số căn thẳng hàng ở lề phải hoặc thêm hộp nền trắng cho nhãn và thu gọn `xlim` về `[-1,8; +2,0]`, biểu đồ sẽ đẹp và cân đối hơn rất nhiều.

### 5.3. Tổng kết lỗi nhất quán xuyên suốt bộ 9 biểu đồ (Ngôn ngữ, Dấu thập phân & Quy ước đặt tên)

| Tiêu chí đồng bộ | Thực trạng hiện tại trên bộ `H1–H9` | Khuyến nghị chuẩn hóa cho bản nộp cuối |
|---|---|---|
| **Dấu thập phân** | 🟡 **Chưa đồng nhất trên toàn bộ 9 hình:** 2 ảnh tồn kho bản nâng cấp trong `.docm` (`H5, H6` mới) và `H9` đã dùng chuẩn **dấu phẩy `,`** tiếng Việt, trong khi `H1–H4`, `H7`, `H8` (và bản cũ `figs/H5, H6`) vẫn dùng **dấu chấm `.`**. | Đồng bộ 2 ảnh dấu phẩy `,` từ `.docm` sang `figs/H5, H6`; khi vẽ lại `H4, H7` và chỉnh nhẹ `H1, H9`, ưu tiên đồng nhất về 1 chuẩn dấu thập phân duy nhất (hoặc ghi 1 câu quy ước chung). |
| **Tiền tố tiêu đề hình** | 🟡 **Lẫn lộn tiền tố nội bộ:** `H1 — ...`, `H4. ...` / `H7. ...` / `H9. ...`; bản cũ `figs/H6` còn dính mã `(N22)` *(bản mới trong `.docm` đã gỡ sạch `(N22)` và bỏ tiêu đề lặp rất chuẩn!)*. | Ghi đè `figs/H5, H6` bằng bản sạch từ `.docm`, đồng thời **bỏ toàn bộ tiền tố `H1 — / H4. / H7. / H9.`** khỏi tiêu đề ảnh và chỉ đánh số chuẩn `Hình 1` → `Hình 9` bằng caption Word. |
| **Đơn vị & Ngôn ngữ** | 🟡 Đơn vị trục Y doanh số dùng 3 cách viết khác nhau: `sản phẩm/ngày` (H1), `đơn vị sản phẩm` (H2, H3), `sp/ngày` (H4). H8 dùng tên biến tiếng Anh thô (`PromoInterval_nan`). | Thống nhất đơn vị `sản phẩm/ngày` (hoặc `đơn vị sản phẩm`) trên H1–H4; giải thích rõ tên biến tiếng Anh của H8 ngay dưới chú thích hình. |

---

## PHẦN 6: RÀ SOÁT CÂY THƯ MỤC & DANH SÁCH FILE THỪA CẦN DỌN TRƯỚC KHI NỘP

Toàn bộ dự án hiện tại gồm **148 tệp** được lập chỉ mục trong `_audit_tmp/file_tree.txt` (`298,04 MB`), cộng thêm **51 tệp hệ thống/kiểm toán** bên ngoài chỉ mục (`_audit_tmp/` 48 tệp, `notebooks/__pycache__/` 2 tệp, `BAO_CAO_KIEM_TOAN_IS403.md` 1 tệp), tổng cộng **199 tệp (~299,3 MB)**.

Dưới đây là phân loại trọn vẹn 100% tệp trong dự án thành 3 nhóm để nhóm dọn dẹp gọn gàng, chuyên nghiệp trước khi nén nộp cho giảng viên (và lưu ý **tuyệt đối không xóa nhầm** các tệp đang được notebook gọi trực tiếp như `feat_base_v1.parquet`):

### 6.1. 🟢 NHÓM 1 — BẮT BUỘC GIỮ ĐỂ NỘP (Cốt lõi chấm điểm & tái lập thực nghiệm)

| Thư mục / Tệp cụ thể | Số tệp | Dung lượng | Lý do bắt buộc giữ |
|---|---:|---:|---|
| **`notebooks/utils.py`** + **7 Notebook chính thức:**<br>`NB01_du_lieu_dac_trung.ipynb`, `NB02_mo_hinh_co_dien.ipynb`, `NB03_cnn_cnnlstm.ipynb`, `NB03_lstm_gru.ipynb`, `NB04_kiem_dinh_thong_ke.ipynb`, `NB05_chi_phi_ton_kho.ipynb`, `NB06_rossmann_xgboost.ipynb` | **8** | `2,28 MB` | Toàn bộ mã nguồn tái hiện, kiểm định, mô phỏng tồn kho và mở rộng Rossmann từ đầu đến cuối; yêu cầu bắt buộc nộp Source code theo `Note buổi 1.docx`. |
| **`figs/H1_rmse_bar.png` .. `figs/H9_stat_tests.png`** | **9** | `1,73 MB` | Bộ 9 biểu đồ 300 DPI minh họa báo cáo & slide *(cần xuất lại H4, H7; đồng bộ 2 ảnh nâng cấp từ `.docm` sang H5, H6; chỉnh nhẹ H9 trước khi nộp)*. |
| **`docs/IS403_ThucNghiem.xlsx`** | **1** | `0,04 MB` | Bảng tổng hợp và đối chiếu tự động toàn bộ Bảng 1–9 với bài báo gốc *(cập nhật 3 ô thời gian Rossmann và định dạng `C21`, `p-value` trước khi nộp)*. |
| **`preds/B01..B06_*_preds.parquet`** (6 tệp Test) & **`preds/V01..V06_*_val_preds.parquet`** (6 tệp Val80) | **12** | `12,85 MB` | Bằng chứng dự báo gốc (`76.500` dòng Test & `167.500` dòng Val80 mỗi mô hình) để giảng viên có thể chạy ngay `NB04` (kiểm định) và `NB05` (tồn kho) trong vài giây mà không cần huấn luyện lại mạng học sâu mất hàng giờ. |
| **`runs/` — Bộ nhật ký kết quả chốt (33 tệp):**<br>• `B01_lr.json`..`B06_cnnlstm.json` (6), `V03..V06_*_val.json` (4), `B04/B05_*_history.json` (2)<br>• `bang3_kiem_dinh_2111.csv` (1)<br>• Toàn bộ 7 file CSV trong `runs/NB05_out/` (`k1..k4`, `z_newsvendor`)<br>• `W3_bang5_details.csv`, `W3_bang5_lstm_gru.csv`, `multistep_cnn_cnnlstm.json`, `W3_h7_efficiency_stability.csv` *(sửa CV%)* (4)<br>• `N3_so_sanh_ro_ri.csv`, `N10_early_stopping.csv`, `n4_window_29_vs_30.json`, `RMSE_theo_thang_B01_B02.csv`, `lstm_gru_bang1/4/6.csv`, `lstm_gru_memory.csv`, `lstm_gru_tuning_fold3.json` (9) | **33** | `0,04 MB` | Tổng dung lượng cực nhỏ (`40 KB`) nhưng lưu đủ toàn bộ nhật ký thực nghiệm, tham số, thời gian chạy và đối chứng khoa học cho mọi bảng số trong báo cáo. |
| **`data/storeitem/train.csv`** (`16,53 MB`), **`data/rossmann/train.csv`** (`36,30 MB`), **`data/rossmann/store.csv`** (`0,04 MB`) | **3** | `52,87 MB` | Hai bộ dữ liệu gốc từ Kaggle dùng làm đầu vào cho `NB01` và `NB06` *(nếu cổng nộp LMS giới hạn dung lượng < 50 MB thì giữ trên Google Drive và ghi link tải Kaggle trong `README.md`)*. |
| **Bản báo cáo & Slide hoàn chỉnh *(CẦN TẠO MỚI / HỢP NHẤT)***:<br>• `docs/BaoCao_IS403.docx` + `docs/BaoCao_IS403.pdf` *(hợp nhất từ `BaoCao_IS403_Draft.docm` [đã hoàn thiện Mục 3.3 + 2 ảnh tồn kho 300 DPI] + 4 bản Draft Tuần 3 + bổ sung Chương 4 Kết luận, bỏ định dạng macro `.docm`, giữ chuẩn 12–15 trang A4)*<br>• `docs/Slide_IS403.pptx` + `docs/Slide_IS403.pdf` *(tối đa 30 slide)*<br>• **1 bản duy nhất** bài báo gốc `docs/TaiLieuThamKhao/Alsaif_2026_BaiBaoGoc.pdf` *(chọn từ `Bài báo.pdf`, bỏ bản trùng)* | **5** *(chốt)* | `~5 MB` | Sản phẩm chấm điểm trực tiếp theo đúng quy định `Note buổi 1.docx` (báo cáo `.docx` + `.pdf`, slide $\le 30$ trang, kèm đúng 1 bản bài báo gốc để giảng viên đối chiếu). |

---

### 6.2. 🟡 NHÓM 2 — CÂN NHẮC GIỮ HOẶC GỘP GỌN (Hữu ích nhưng chiếm dung lượng hoặc có thể tái tạo)

| Thư mục / Tệp cụ thể | Số tệp | Dung lượng | Khuyến nghị xử lý cụ thể |
|---|---:|---:|---|
| **`data/features/*.parquet`** (4 tệp):<br>`feat_base_v1.parquet` (`44,94 MB`), `feat_full_v2.parquet` (`53,24 MB`), `feat_val80_v2.parquet` (`53,24 MB`), `feat_leak_n3.parquet` (`53,24 MB`) | **4** | **`204,65 MB`** | **Lưu ý quan trọng:** Kiểm tra mã nguồn xác nhận cả 4 tệp (kể cả `feat_base_v1.parquet` dùng để tính đặc trưng Fold 3) đều đang được `NB01–NB03` đọc trực tiếp. Tuy nhiên chúng chiếm tới **68,7% dung lượng toàn dự án** và có thể tạo lại 100% bằng cách chạy `NB01`.<br>→ **Nếu nộp qua link Google Drive:** **GIỮ** cả 4 tệp để chạy ngay `NB02–NB06`.<br>→ **Nếu nén `.zip` nộp lên LMS:** **BỎ** 4 tệp này để giảm gói nộp từ ~290 MB xuống ~30–80 MB và ghi rõ trong `README.md`: *"Chạy `NB01` để tự sinh `data/features/`"*. |
| **7 bản `.html` xuất từ Notebook:**<br>`NB01..NB06` (`NB01`, `NB02`, `NB03_cnn_cnnlstm`, `NB03_lstm_gru`, `NB04`, `NB05`, `NB06`) | **7** | `5,26 MB` | **NÊN GIỮ & GỘP GỌN** vào thư mục con `notebooks/html_preview/` (nhớ xuất lại `.html` cho notebook nào có sửa code vẽ H4/H7). Giúp giảng viên mở xem nhanh toàn bộ code + bảng + biểu đồ ngay bằng trình duyệt mà không cần mở Colab. |
| **`notebooks/NB00_nhat_ky_sua_loi_va_bao_tri.ipynb`** | **1** | `0,07 MB` | Nhật ký sửa lỗi/bảo trì nội bộ (hiện 10 cell không có output). Nếu không cần chứng minh lịch sử sửa lỗi cho giảng viên thì có thể **xóa** để thư mục `notebooks/` chỉ còn đúng chuỗi sạch `NB01 → NB06`; nếu giữ thì chuyển vào thư mục `notebooks/appendix/`. |
| **`runs/` — Trọng số mô hình `.keras` & bằng chứng đa bước (28 tệp):**<br>• 4 mô hình chính `B03_cnn_best.keras`, `B04_lstm_best.keras`, `B05_gru_best.keras`, `B06_cnn_lstm_best.keras` (`1,91 MB`)<br>• 8 mô hình đa bước `W3_{lstm,gru}_h*_model.keras` (`1,91 MB`) + 8 `W3_*_history.json` (`0,02 MB`) + 8 `W3_*_preds.parquet` (`6,51 MB`) | **28** | `10,35 MB` | **Gộp gọn** vào thư mục con `runs/models/` và `runs/multistep/` (tránh để dàn trải 69 file lộn xộn ngay ngoài `runs/`). 4 tệp `B0x_*_best.keras` (`1,91 MB`) rất nhẹ nên giữ; 24 tệp đa bước `W3_*` giữ trên Drive hoặc có thể lược bớt 8 tệp `.keras`/`.parquet` phụ nếu cần nén cực nhẹ. |
| **`runs/XGB_10_configs_3fold.csv`**, **`XGB_ket_qua_do_tham_so.csv`**, **`xgb_tuning_3folds.json`** | **3** | `0,01 MB` | Như đã phát hiện ở Chặng 2, 3 tệp này lưu kết quả dò tham số **trước khi vá Causal STL** (`RMSE = 7,2382`). Chỉ nên giữ nếu nhóm **chạy lại 30 lượt trên `feat_full_v2`** (hoặc ghi chú rõ trong báo cáo là khảo sát sơ bộ v1); nếu không chạy lại và bỏ đoạn số `7,2382` khỏi báo cáo thì nên **xóa** để tránh mâu thuẫn. |

---

### 6.3. 🔴 NHÓM 3 — FILE THỪA / TÀI LIỆU NỘI BỘ / FILE RÁC — BẮT BUỘC XÓA TRƯỚC KHI NỘP

| Nhóm file cần xóa | Danh sách đường dẫn cụ thể | Số tệp | Dung lượng | Lý do nên xóa trước khi nộp thầy |
|---|---|---:|---:|---|
| **1. Tài liệu hướng dẫn làm bài & phân công nội bộ** | • `docs/Tổng hợp tài liệu/01_Tóm tắt đề tài và phạm vi.pdf`<br>• `docs/Tổng hợp tài liệu/02_Sổ đọc hiểu bài báo.pdf`<br>• `docs/Tổng hợp tài liệu/03_Bảng thông số tái hiện.docx`<br>• `docs/Tổng hợp tài liệu/04_Sổ nghi vấn và lời bài gốc.docx`<br>• `docs/Tổng hợp tài liệu/05_Từ điển dữ liệu và quy ước tiền xử lý.docx`<br>• `docs/Tổng hợp tài liệu/09_Hướng dẫn công cụ và code mẫu.docx`<br>• `docs/Tổng hợp tài liệu/Giới thiệu tổng quan bài báo.pdf`<br>• `docs/Tổng hợp tài liệu/Sổ tay kiến thức nền.pdf`<br>• `docs/Tuần 1/07_Phân công tuần 1.docx`<br>• `docs/Tuần 2/07_Phân công tuần 2.docx`<br>• `docs/Tuần 3/07_Phân công tuần 3.docx`<br>• `_ref_docs/Note buổi 1.docx` | **12** | `1,78 MB` | Đây là sổ tay nội bộ, đề cương hướng dẫn code mẫu, sổ ghi chép học môn và bảng chia việc nội bộ của nhóm — **tuyệt đối không nộp cho giảng viên**, vừa thiếu chuyên nghiệp vừa dễ lộ các thông số/kịch bản cũ khác với bản chốt cuối cùng. |
| **2. Các bản nháp Word & ghi chú rời (xóa ngay sau khi hợp nhất xong `BaoCao_IS403.docx`)** | • `docs/BaoCao_IS403_Draft.docm` *(chứa đuôi macro `.docm` dễ bị cảnh báo bảo mật!)*<br>• `docs/Tuần 3/Draft_Duy_Muc232_31b.docx`<br>• `docs/Tuần 3/Draft_Khanh_Muc233_31c.docx`<br>• `docs/Tuần 3/Draft_Kien_Muc21_22_32.docx`<br>• `docs/Tuần 3/Draft_Kiet_Muc231_31a_34.docx`<br>• `docs/Tuần 3/W3_bang5_so_lieu_thuc_Khanh.md`<br>• `docs/Tom_tat_chi_phi_ton_kho.docx` | **7** | `1,08 MB` | Là các mảnh ghép rời rạc theo tên từng thành viên và tóm tắt nháp đầu tháng 11 (chứa nhiều lỗi số liệu cũ & đánh số bảng trùng lặp). Sau khi ghép hoàn chỉnh vào `BaoCao_IS403.docx` + `.pdf`, bắt buộc xóa sạch các thư mục `Tuần 1`, `Tuần 2`, `Tuần 3`. |
| **3. Bản sao trùng lặp & tệp nháp code / backup `utils.py`** | • `_ref_docs/Bài báo.pdf` *(trùng 100% MD5 với bản trong `docs/` — chỉ giữ 1 bản, xóa cả thư mục `_ref_docs/`)*<br>• `notebooks/utils_backup_20261118_055458.py`<br>• `notebooks/utils_backup_before_stl_fix.py`<br>• `notebooks/utils_backup_tuan2.py`<br>• `notebooks/utils_v2_base.py`<br>• `notebooks/utils_nang_cap_v2.ipynb`<br>• `notebooks/kien_block.py` *(đã gộp xong vào `utils.py`)*<br>• `notebooks/KHO_kiem_tra_nhap.ipynb` *(nháp Tuần 1, đã thay bởi `NB01`)* | **8** | `0,67 MB` | Gây nhiễu lớn cho giảng viên khi chấm mã nguồn (nhiều tệp `utils_*.py` giống tên nhau, có bản chứa code STL rò rỉ cũ trước khi vá!). Chỉ giữ duy nhất 1 tệp `notebooks/utils.py`. |
| **4. Kết quả chạy thử Tuần 1 & tệp trùng lặp trong `preds/`, `runs/`** | • Toàn bộ thư mục `preds/archive_tuan1/` (4 tệp: `thu_B01_lr.*`, `thu_B02_xgb.*`, `2,98 MB`)<br>• `runs/thu_B01_lr.json`, `runs/thu_B02_xgb.json`<br>• `runs/W3_bang5_lstm_gru_partial.csv` *(trùng 100% từng byte với `W3_bang5_details.csv`)*<br>• `runs/B04_lstm_model.keras`, `runs/B05_gru_model.keras` *(bản lưu thừa bên cạnh `*_best.keras`)* | **9** | `3,46 MB` | Dữ liệu chạy thử Tuần 1 mang số liệu sai cũ (`LR RMSE = 9,09`, `XGB RMSE = 7,94`), tệp `partial.csv` và `*_model.keras` trùng lặp dư thừa gây hiểu nhầm khi kiểm tra thư mục kết quả. |
| **5. File rác hệ thống, công cụ AI & thư mục kiểm toán nội bộ** | • `IS403_DoAn.html` *(file shortcut bookmark Google Drive tải nhầm)*<br>• `.antigravityignore` *(cấu hình công cụ AI)*<br>• `notebooks/__pycache__/` *(2 tệp `.pyc` biên dịch tạm)*<br>• Toàn bộ thư mục `_audit_tmp/` *(48 tệp phục vụ kiểm toán)*<br>• `BAO_CAO_KIEM_TOAN_IS403.md` *(báo cáo kiểm toán nội bộ — lưu bản riêng ngoài thư mục nộp!)* | **53** | `1,25 MB` | Hoàn toàn là file rác kỹ thuật và hồ sơ kiểm toán nội bộ; **tuyệt đối không được để sót** trong gói nộp gửi giảng viên. |
| **TỔNG NHÓM 3 CẦN DỌN** | *(Toàn bộ tệp rác, nháp, trùng lặp & nội bộ)* | **89 tệp** | **`8,24 MB`** | Dọn xong giúp cấu trúc dự án giảm gần một nửa số lượng tệp (từ `199` tệp lộn xộn xuống còn bộ hồ sơ cực kỳ tinh gọn, không còn bất kỳ tệp gây nhiễu nào). |

---

### 6.4. Đề xuất cấu trúc thư mục nộp cuối cùng (Gọn – Sạch – Chuẩn học thuật)

```text
IS403_NhomX_DuBaoNhuCauBanLe/
├── README.md                          # (Tạo mới: hướng dẫn chạy NB01->NB06, link Kaggle nếu bỏ data/features/)
├── docs/
│   ├── BaoCao_IS403.docx              # Báo cáo khoa học 12–15 trang A4 (đã hợp nhất & sửa toàn bộ lỗi)
│   ├── BaoCao_IS403.pdf               # Bản PDF xuất từ BaoCao_IS403.docx
│   ├── Slide_IS403.pptx               # Slide thuyết trình (≤ 30 trang)
│   ├── Slide_IS403.pdf                # Bản PDF xuất từ Slide
│   ├── IS403_ThucNghiem.xlsx          # Bảng đối chiếu tự động đã đồng bộ 100% số liệu
│   └── Alsaif_2026_BaiBaoGoc.pdf      # 1 bản duy nhất bài báo gốc để giảng viên đối chiếu
├── figs/                              # Đủ 9 biểu đồ H1–H9 chuẩn 300 DPI (đã vẽ lại H4, H7; đồng bộ H5, H6 từ .docm; chỉnh H9)
├── notebooks/
│   ├── utils.py                       # 1 bản duy nhất hàm dùng chung (chống rò rỉ v2)
│   ├── NB01_du_lieu_dac_trung.ipynb
│   ├── NB02_mo_hinh_co_dien.ipynb
│   ├── NB03_cnn_cnnlstm.ipynb
│   ├── NB03_lstm_gru.ipynb
│   ├── NB04_kiem_dinh_thong_ke.ipynb
│   ├── NB05_chi_phi_ton_kho.ipynb
│   ├── NB06_rossmann_xgboost.ipynb
│   └── html_preview/                  # 7 bản .html xuất từ NB01–NB06 để xem nhanh không cần Colab
├── preds/                             # 12 tệp dự báo chốt (B01..B06 Test & V01..V06 Val80)
├── runs/                              # 33 tệp nhật ký JSON/CSV chốt (+ thư mục con models/ & multistep/)
└── data/
    ├── storeitem/train.csv            # Dữ liệu gốc 1 (hoặc kèm link tải nếu giới hạn dung lượng zip)
    ├── rossmann/{train,store}.csv     # Dữ liệu gốc 2
    └── features/                      # (Giữ trên Drive để chạy nhanh; bỏ khi nén zip nhẹ vì NB01 tự sinh lại)
```

---

## PHẦN 7: BỘ LỖI TIỀM ẨN & CÂU HỎI THẦY CÓ THỂ HỎI XOÁY KHI BÁO CÁO (15–20 PHÚT)

### 7.1. Năm "bẫy mất điểm" tiềm ẩn sát sườn theo đúng quy chế của Giảng viên (`Note buổi 1.docx`)

Trước khi bước vào phần hỏi đáp, với tư cách giảng viên phản biện chấm bảo vệ trong khung thời gian vỏn vẹn **15–20 phút/nhóm**, có **5 lỗi trình bày & quy chế** dễ khiến nhóm bị trừ điểm oan ngay từ phút đầu nếu không xử lý trước hạn nộp 2 ngày:

1. 🔴 **Vi phạm tiêu chí *"Ít chữ nhiều hình, chuẩn bài báo 12–15 trang A4"*:** Sau khi bổ sung Mục 3.3 rất chi tiết vào `BaoCao_IS403_Draft.docm`, tổng lượng chữ thô của 5 tệp Word đã lên tới **~10.500 từ (~61.000 ký tự)**; dù 2 ảnh tồn kho 300 DPI trong `.docm` đã rất đẹp, toàn bộ bộ Word vẫn còn thiếu `H1`, vỡ nét `H4` (150 DPI) và đè chữ trên `H4, H7`. Nếu ghép cơ học mà không cắt gọt văn xuôi trùng lặp ở Bảng 5, báo cáo chắc chắn vượt mốc 15 trang và rơi đúng vào lỗi *"nhiều chữ ít hình"* thầy đã cảnh báo từ buổi 1.
2. 🔴 **Bất nhất số liệu ngay giữa Slide/Hình với Bảng biểu trong cùng báo cáo:** Giảng viên phản biện rất hay đối chiếu nhanh con số trên hình chiếu với bảng số liệu; chỉ cần thấy `CV%` của LSTM trên Hình H7 ghi `2,17%` còn Bảng 6 ghi `2,12%`, hoặc thời gian chạy Rossmann trong báo cáo ghi `0,56 phút` còn mở `NB06` thấy `0,65 phút`, thầy sẽ lập tức nghi ngờ độ tin cậy của toàn bộ thực nghiệm.
3. 🔴 **Lộ ký hiệu nháp nội bộ & thuật ngữ gây hiểu nhầm là rò rỉ dữ liệu:** Nếu sơ ý lấy nhầm bản cũ `figs/H6` còn mã nội bộ `(N22)` (thay vì bản mới sạch trong `.docm`), để sót tiền tố `H1/H4/H7/H9` không đồng nhất, viết nhầm `"Lag 1..30"` (thực tế chỉ có `lag_1..lag_28`), hoặc dùng chữ *"biến độ trễ đích"* trong phần đa bước rất dễ làm giảng viên bắt bẻ nhóm mắc lỗi rò rỉ dữ liệu hoặc dùng AI viết văn bản mà không kiểm tra lại code.
4. 🟡 **Chưa làm nổi bật ranh giới *"Thuật toán đã học trong môn"* vs *"Thuật toán mới ngoài chương trình"*:** Theo `Note buổi 1`, thầy bắt buộc đồ án phải kết hợp cả hai nhóm này (tối thiểu 6 phương pháp). Khi mở đầu slide phương pháp, nhóm cần chỉ rõ ngay trên 1 sơ đồ: nhóm nền tảng trong môn (*Linear Regression, phân rã chuỗi STL, kiểm định t-test/Wilcoxon*) và nhóm mở rộng ngoài chương trình (*XGBoost, 1D-CNN, LSTM, GRU, CNN-LSTM, tối ưu tồn kho Newsvendor*).
5. 🟡 **Phân bổ thời gian 15–20 phút thiếu trọng tâm:** Đừng mất 10 phút đầu chỉ để đọc lại lý thuyết LSTM/CNN sách giáo khoa (thầy sẽ ngắt lời ngay!). Hãy dành 3 phút cho bài toán & chống rò rỉ dữ liệu, 6 phút cho kết quả 6 mô hình + mở rộng Rossmann, và **6–8 phút vàng** cho phần *Phản biện lỗi toán học bài báo gốc & Tối ưu chi phí tồn kho thực tế* — đây chính là điểm ăn điểm xuất sắc nhất của đồ án.

---

### 7.2. Bộ 15 câu hỏi xoáy sắc bén nhất chia theo 4 nhóm & Kịch bản trả lời mẫu (3–4 câu/ý)

#### Nhóm (a) — Câu hỏi xoáy về Dữ liệu & Quy trình chống rò rỉ (Data Leakage)

##### Câu 1: *"Tại sao các em lại cắt tập dừng sớm của Học sâu đúng vào ngày 30/08/2016 mà không dùng hàm `train_test_split` chia ngẫu nhiên 80/20 như các bài thực hành thông thường?"*
- **Thầy đang muốn kiểm tra điều gì?** Kiểm tra xem nhóm có hiểu nguyên tắc tối kỵ của dữ liệu chuỗi thời gian (không được đảo thứ tự thời gian) và nguồn gốc chính xác của con số `30/08/2016` trong code hay chỉ chép thông số có sẵn.
- **Cách trả lời chuẩn, ngắn gọn (3–4 câu):**
  Dạ thưa thầy, với dữ liệu chuỗi thời gian bán lẻ, nếu chia ngẫu nhiên 80/20 thì mô hình sẽ lấy doanh số của năm 2017 để đoán ngược lại năm 2014–2015, tức là "nhìn trộm tương lai" gây rò rỉ dữ liệu nghiêm trọng. Tập huấn luyện gốc của nhóm từ `01/01/2013` đến `31/07/2017` có tổng cộng `1.673` ngày (`836.500` dòng), nên khi cắt 80% theo đúng trục thời gian thì $\lfloor 1.673 \times 0,8 \rfloor = 1.338$ ngày đầu tiên sẽ dừng chính xác tại mốc **`30/08/2016`** (`669.000` dòng học trọng số), để dành `335` ngày kế tiếp (`31/08/2016–31/07/2017`, `167.500` dòng) làm tập kiểm định dừng sớm (**Bảng 2**). Toàn bộ bộ chuẩn hóa `StandardScaler` và 7 đặc trưng thống kê học từ dữ liệu trong tệp `feat_val80_v2.parquet` cũng đều được khóa cứng chỉ tính đến hết ngày `30/08/2016` để tập dừng sớm hoàn toàn sạch nhiễu tương lai.

##### Câu 2: *"Phân rã chuỗi thời gian STL truyền thống khác gì với 'Causal STL một phía' mà nhóm tự viết trong `utils.py`? Nếu cứ dùng hàm STL có sẵn của thư viện Python trên toàn chuỗi thì sao?"*
- **Thầy đang muốn kiểm tra điều gì?** Kiểm tra xem nhóm có thực sự hiểu cơ chế toán học bên dưới hàm `STL` và lý do phải tự thiết kế lại thuật toán thay vì gọi thư viện một cách máy móc hay không.
- **Cách trả lời chuẩn, ngắn gọn (3–4 câu):**
  Dạ STL truyền thống dùng bộ lọc trượt đối xứng hai phía — nghĩa là để tách xu hướng tại ngày hôm nay, thuật toán lấy trung bình của cả những ngày quá khứ lẫn những ngày tương lai sắp tới. Thực tế ở giai đoạn đầu (`NB02`), khi chạy thử STL hai phía truyền thống, nhóm phát hiện sai số RMSE trên tập Test tụt xuống mức đẹp giả tạo là `7,32` cho XGBoost và `7,75` cho Hồi quy tuyến tính do bị lộ thông tin tương lai. Vì vậy, nhóm đã thiết kế lại **Causal STL một phía**: chỉ học mẫu mùa vụ tuần (`period = 7`) trên tập Train, tính xu hướng bằng trung bình trượt mũ một phía `EWM(span = 14)` chỉ nhìn về quá khứ, rồi dịch lùi `.shift(1)` sao cho tổng 3 thành phần (`stl_trend + stl_seasonal + stl_resid`) khớp đúng bằng doanh số ngày hôm qua (`lag_1`). Nhờ sửa triệt để lỗi này, RMSE trở về mức trung thực là **`7,83`** (XGBoost) và **`8,49`** (LR) tại **Bảng 1**.

##### Câu 3: *"Ở thí nghiệm đối chứng N3, nhóm nói cột trung bình tháng `monthlyavg` của bài báo gốc có nguy cơ rò rỉ dữ liệu, nhưng khi chạy thử lại chỉ lệch `-0,17%` RMSE (`7,8255` xuống `7,8119`). Lệch nhỏ vậy có đáng gọi là rò rỉ không?"*
- **Thầy đang muốn kiểm tra điều gì?** Thử thách tư duy định lượng của nhóm: phân biệt giữa *"sai về nguyên tắc phương pháp luận"* và *"mức độ tác động thực tế trên từng loại đặc trưng"*.
- **Cách trả lời chuẩn, ngắn gọn (3–4 câu):**
  Dạ về mặt nguyên tắc khoa học thì lấy cả 5 tháng tập Test cuối năm 2017 gộp vào tính trung bình tháng chắc chắn là lỗi rò rỉ dữ liệu, nên nhóm bắt buộc phải tách riêng `feat_leak_n3.parquet` (chỉ khác đúng 1 cột `monthlyavg` trên tổng số 66 cột) để đo lường khách quan chứ không suy đoán cảm tính. Sở dĩ RMSE của XGBoost chỉ giảm nhẹ **`-0,17%`** (từ `7,8255` xuống `7,8119` theo bảng đối chứng `N3_so_sanh_ro_ri.csv`) là vì quy luật mùa vụ các tháng của bộ Store Item lặp lại rất ổn định suốt 4,5 năm đầu, nên gộp thêm 5 tháng cuối chỉ làm giá trị trung bình tháng xê dịch nhẹ và bị lu mờ trước 28 biến trễ ngắn hạn `lag_1..lag_28`. Ngược lại, như em vừa trình bày ở Câu 2, cùng là rò rỉ nhưng nếu rò rỉ xu hướng ngắn hạn qua STL hai phía thì RMSE bị bóp méo tới hơn **`6%`** (`7,32` so với `7,83`), chứng tỏ việc kiểm chứng định lượng từng nguồn rò rỉ giúp nhóm hiểu rất rõ biến nào mới thực sự nguy hiểm.

##### Câu 4: *"Sang bộ dữ liệu mở rộng Rossmann hơn 1 triệu dòng, tại sao nhóm lại tự ý xóa cột số lượng khách hàng `Customers` và bỏ hết các ngày đóng cửa? Giữ lại cột `Customers` chắc chắn `R²` sẽ cao hơn nhiều chứ?"*
- **Thầy đang muốn kiểm tra điều gì?** Kiểm tra tư duy gắn mô hình dữ liệu với **nghiệp vụ kinh doanh thực tế** (Business Analytics) — điểm cốt lõi nhất của môn IS403.
- **Cách trả lời chuẩn, ngắn gọn (3–4 câu):**
  Dạ đúng là nếu giữ cột `Customers` thì `R²` sẽ vọt lên gần `0,98` ngay, nhưng mô hình đó hoàn toàn vô dụng ngoài đời thực vì khi giám đốc cửa hàng ngồi hôm nay để dự báo doanh số tuần sau nhằm đặt hàng, họ không thể nào biết trước tuần sau có bao nhiêu khách bước vào tiệm! Trong `NB06`, nhóm đã đặt câu lệnh kiểm tra cứng loại bỏ `Customers` để chống rò rỉ biến đồng thời, đồng thời lọc bỏ các ngày cửa hàng đóng cửa (`Open = 0`, giữ lại `844.338` dòng mở cửa của `1.115` cửa hàng) vì ngày đóng cửa doanh số hiển nhiên bằng 0, đưa vào chỉ làm loãng sai số một cách giả tạo. Ngay cả khi tuân thủ nghiêm ngặt điều kiện thực tế đó, việc bổ sung các biến ngoại sinh hợp lệ biết trước như lịch khuyến mãi `Promo` và ngày lễ (**Hình H8**) vẫn giúp XGBoost kéo giảm **`33,44%`** RMSE so với mô hình tuyến tính (`1.262,17` xuống **`840,16`** tại **Bảng 9**), khớp sát `99,88%` với mốc tham chiếu `841,20` của bài báo gốc.

---

#### Nhóm (b) — Câu hỏi xoáy về Mô hình, Siêu tham số & Hiện tượng huấn luyện

##### Câu 5: *"Người ta thường nghĩ Học sâu (Deep Learning) như LSTM, CNN-LSTM phải mạnh hơn học máy cổ điển. Tại sao trong bài của nhóm, XGBoost lại thắng sạch cả 4 mạng học sâu mà thời gian chạy chỉ mất 1 phút?"*
- **Thầy đang muốn kiểm tra điều gì?** Kiểm tra xem nhóm có hiểu bản chất ưu thế của mô hình cây (Gradient Boosted Trees) trên dữ liệu dạng bảng (Tabular Data) và vai trò của bước tạo đặc trưng (Feature Engineering) hay không.
- **Cách trả lời chuẩn, ngắn gọn (3–4 câu):**
  Dạ mạng Học sâu phát huy sức mạnh vượt trội trên dữ liệu phi cấu trúc như ảnh, âm thanh hay văn bản thô, còn với dữ liệu kinh doanh dạng bảng khi nhóm đã trích xuất sẵn `64` đặc trưng rất giàu quy luật (28 biến trễ `lag_1..lag_28`, trung bình trượt, phân rã mùa vụ Causal STL và mã phân cấp cửa hàng/mặt hàng), các cây quyết định của XGBoost chia cắt ngưỡng phi tuyến trực tiếp và sắc bén hơn nhiều. Trong khi đó, 4 mạng Học sâu phải học lại trên cửa sổ trượt 3 chiều đã chuẩn hóa (`29 ngày × 62 chiều`), lại chịu tác động làm mượt của hàm mất mát MSE và Dropout nên thường dự báo thấp hơn các đỉnh mua sắm cuối tuần. Kết quả tại **Bảng 1 (Hình H1)** và kiểm định **Bảng 3 (Hình H9)** khẳng định XGBoost đứng Hạng 1 tuyệt đối (`RMSE = 7,83`, `R² = 0,9332`, bỏ xa mô hình hạng nhì CNN `8,04` với $p_{\text{Holm}} < 0,0001$), trong khi chỉ cần **`1,05 phút`** trên CPU so với `14,6–24,9 phút` trên GPU của các mạng Học sâu (**Bảng 6**).

##### Câu 6: *"Trong Bảng 6, thầy thấy các em cài đặt tối đa 100 epoch nhưng GRU dừng tốt nhất ngay ở epoch thứ 2, CNN-LSTM ở epoch 4, CNN ở epoch 5 và LSTM ở epoch 10. Mạng mới học 2 vòng đã dừng thì có bị 'chưa kịp học' (underfitting) không?"*
- **Thầy đang muốn kiểm tra điều gì?** Kiểm tra xem sinh viên có hiểu mối quan hệ giữa kích thước tập dữ liệu lớn (`669.000` mẫu), `batch_size = 64` (số bước cập nhật trọng số mỗi epoch) và cơ chế dừng sớm `EarlyStopping` hay không.
- **Cách trả lời chuẩn, ngắn gọn (3–4 câu):**
  Dạ thưa thầy, tuy gọi là 1 epoch nhưng tập học `Learn 80%` của nhóm lớn tới `669.000` mẫu với `batch_size = 64`, nghĩa là chỉ **1 epoch mạng đã thực hiện hơn `10.450` bước cập nhật trọng số (gradient updates)** — tương đương hàng trăm epoch trên các bộ dữ liệu nhỏ vài nghìn dòng! Do 500 chuỗi bán lẻ có quy luật chu kỳ tuần rất đồng nhất, chỉ sau 2 đến 10 vòng (tức `20.000–100.000` bước cập nhật) là hàm mất mát trên tập kiểm định đã chạm đáy và bắt đầu có dấu hiệu học vẹt nếu chạy tiếp. Tuy nhiên, đúng như thầy nhận xét, riêng mô hình **GRU** dùng `64 units` (`24.641` tham số, gấp đôi `12.193` tham số của LSTM `32 units`) nên khớp quá nhanh vào mặt bằng doanh số thấp giai đoạn 2013–2016 ngay tại **`best_epoch = 2`**, khiến khi sang tập Test cuối năm 2017 có xu hướng tăng trưởng thì GRU bị hụt biên độ mạnh nhất (`Bias = -1,16`, `RMSE = 8,33`) và tụt từ Hạng 2 của bài báo xuống Hạng 5 của nhóm (**Bảng 1**).

##### Câu 7: *"Hãy nhìn vào Bảng 5 (dự báo đa bước): ở dòng dự báo trước `1 ngày (h = 1)`, tại sao LR (`8,49`) và XGBoost (`7,83`) giống hệt Bảng 1, còn cả 4 mạng Học sâu (`CNN = 7,99`, `LSTM = 8,18`, `GRU = 8,30`, `CNN-LSTM = 7,96`) lại khác và thấp hơn Bảng 1? Nhóm chép nhầm số từ hai bản chạy khác nhau phải không?"*
- **Thầy đang muốn kiểm tra điều gì?** Đây là câu hỏi xoáy cực gắt để bắt lỗi nhất quán giữa các bảng biểu và kiểm tra xem nhóm có nắm rõ từng thiết lập chạy thực nghiệm trong `NB03` hay không.
- **Cách trả lời chuẩn, ngắn gọn (3–4 câu):**
  Dạ nhóm hoàn toàn không chép nhầm mà đây là chủ đích thiết kế thực nghiệm công bằng cho bài toán đa bước ở **Bảng 5** ạ. Với LR và XGBoost, dự báo `h = 1` ngày dùng lại đúng ma trận đặc trưng 2D của **Bảng 1** nên kết quả giữ nguyên tuyệt đối (`8,49` và `7,83`). Riêng với 4 mạng Học sâu, vì phải huấn luyện mới toàn bộ `16` mô hình cho 4 mốc `h = 1, 7, 14, 30` trong giới hạn GPU Colab, nhóm đã áp dụng chung một cấu hình đa bước thống nhất (`batch_size` tăng từ `64` lên `128`, `patience = 5`, tối đa `20` epoch, và ở CNN/CNN-LSTM loại bỏ cột `sales` để còn `d = 61` chiều đồng nhất với `h > 1`). Chính nhờ `batch_size = 128` làm ước lượng đạo hàm ổn định hơn trên dữ liệu có nhiễu, sai số tại mốc `h = 1` của cả 4 mạng Học sâu ở **Bảng 5** đều giảm nhẹ `0,03–0,15` đơn vị so với **Bảng 1**, đồng thời đảm bảo khi so sánh tốc độ suy giảm từ `h = 1` đến `h = 30` thì cả 4 mốc đều đứng trên cùng một mặt bằng cấu hình.

##### Câu 8: *"Ở Bảng 5 và Hình H3, khi dự báo xa tới 30 ngày mà sai số của nhóm gần như đi ngang (tốc độ suy giảm chỉ `-0,06%` đến `+2,71%`), trong khi bài báo gốc tăng vọt `18%–27%`. Dự báo xa 1 tháng mà chính xác ngang ngửa dự báo ngày mai liệu có vô lý hay bị rò rỉ ẩn không?"*
- **Thầy đang muốn kiểm tra điều gì?** Kiểm tra khả năng bảo vệ một kết quả trái ngược hoàn toàn với bài báo gốc bằng cả chứng cứ mã nguồn (không rò rỉ) lẫn đặc thù dữ liệu.
- **Cách trả lời chuẩn, ngắn gọn (3–4 câu):**
  Dạ nhóm đã rà soát mã nguồn rất kỹ để khẳng định 100% không có rò rỉ: trong hàm tạo dữ liệu đa bước, toàn bộ `39` biến lịch sử (trễ, trung bình trượt, Causal STL) đều đã bị dịch lùi xa thêm `h - 1` ngày (tức đoán ngày thứ 30 chỉ được dùng doanh số từ ngày 0 trở về trước). Sở dĩ bài báo gốc suy giảm nặng `18%–27%` là vì họ nhiều khả năng dự báo cuốn chiếu đệ quy làm sai số ngày trước chồng lên ngày sau (thậm chí ngay ở **Bảng 5** bài báo còn tính nhầm `(9,23 − 7,23)/7,23 = 27,7%` thành `18%`!), còn nhóm dùng **Dự báo trực tiếp (Direct Multi-step)** kết hợp các biến hoàn toàn hợp lệ biết trước ở ngày đích là *thứ trong tuần, tháng trong năm* và *mức doanh số trung bình lịch sử của từng cặp cửa hàng–mặt hàng*. Vì bộ dữ liệu Store Item mang tính chu kỳ thứ–tháng cực kỳ đều đặn (giải thích sẵn trên `92%` biến thiên doanh số), nên chỉ cần nắm đúng "ngày đích rơi vào Chủ nhật tháng 11 của mặt hàng nào" là XGBoost và các mạng Học sâu đã giữ được độ chính xác gần như không suy suyển ở chân trời 30 ngày (**Hình H3**).

---

#### Nhóm (c) — Câu hỏi xoáy về Thống kê, Tài nguyên tính toán & Tối ưu tồn kho

##### Câu 9: *"Trong Bảng 3 và Hình H9, tại sao hệ số `Cohen's d` của nhóm lúc thì âm (`-1,43`, `-1,50`), lúc lại dương (`+1,06`, `+0,20`)? Và dựa vào đâu các em dám kết luận bài báo gốc tính sai toán học ở Bảng 3 (lỗi N17)?"*
- **Thầy đang muốn kiểm tra điều gì?** Kiểm tra kiến thức thống kê nền tảng về kiểm định ghép cặp (Paired test), ý nghĩa của dấu hiệu số và bản lĩnh phản biện khoa học có chứng cứ toán học.
- **Cách trả lời chuẩn, ngắn gọn (3–4 câu):**
  Dạ chỉ số `Cohen's d` ghép cặp của nhóm được tính trên `500` chuỗi sản phẩm theo hiệu số `RMSE(Mô hình đứng trước) − RMSE(Mô hình đứng sau)` chia cho độ lệch chuẩn của chính hiệu số đó (**Bảng 3, Hình H9**). Ở 5 dòng đầu do `XGBoost` đứng trước và có sai số thấp hơn hẳn mọi mô hình còn lại trên gần như cả 500 chuỗi nên hiệu số mang dấu âm (`d` từ `-1,06` đến `-1,50`, quy mô tác động rất lớn); còn ở 2 dòng cuối (`GRU vs CNN` và `GRU vs LSTM`), `GRU` đứng trước có sai số lớn hơn nên `d` mang dấu dương (`+1,06` và `+0,20`). Đặc biệt, nhóm phát hiện lỗi toán học không thể chối cãi (**N17**) ở 4/7 dòng Bảng 3 của bài báo gốc khi giá trị `Cohen's d` nằm **văng hẳn ra ngoài khoảng tin cậy 95% của chính nó** — ví dụ cặp `XGBoost vs LR`, bài báo in `d = 0,42` nhưng khoảng tin cậy lại là `[1,28; 1,48]` — do tác giả lấy nhầm công thức `d` của hai mẫu độc lập ghép chung với khoảng tin cậy của mẫu ghép cặp, trong khi ở kết quả của nhóm cả 7/7 giá trị `d` đều nằm chính xác ngay tâm khoảng tin cậy 95%.

##### Câu 10: *"Ở Bảng 6, tại sao CNN tốn `2,4 GB` bộ nhớ mà LSTM và GRU chỉ tốn có `0,16 GB` — chẳng lẽ mạng hồi quy nhẹ hơn mạng tích chập tới 15 lần? Hơn nữa vì sao số lượng tham số mạng của nhóm lệch sạch so với bài báo?"*
- **Thầy đang muốn kiểm tra điều gì?** Kiểm tra sự trung thực và hiểu biết kỹ thuật phần cứng (CPU RAM vs GPU VRAM) cũng như khả năng tính tay kiến trúc mạng nơ-ron.
- **Cách trả lời chuẩn, ngắn gọn (3–4 câu):**
  Dạ LSTM và GRU không hề nhẹ hơn 15 lần đâu ạ, mà do hai nhánh thực nghiệm đo trên hai loại bộ nhớ khác nhau đã được nhóm ghi chú rõ ở **Bảng 6**: con số `1,26–2,40 GB` của XGBoost, LR, CNN, CNN-LSTM là **tổng RAM hệ thống** của cả tiến trình Python (bao gồm cả bảng dữ liệu trong bộ nhớ), còn `0,16 GB` (`~163 MiB`) của LSTM và GRU là **đỉnh bộ nhớ riêng trên card đồ họa (`Peak GPU VRAM`)** đo bằng lệnh `nvidia-smi` khi nhân CuDNN nạp từng lô `batch_size = 64`. Về số lượng tham số lệch với bài báo (`CNN: 105.093 vs 64.293`; `LSTM: 12.193 vs 7.435`), nhóm đã kiểm chứng bằng công thức tính tay trực tiếp từ kiến trúc Bảng A1 và phát hiện con số của bài báo là bất khả thi về mặt đại số. Cụ thể, chỉ riêng một tầng kết nối đầy đủ `Flatten → Dense(50)` của CNN với cửa sổ 29 ngày đã có $29 \times 64 \times 50 + 50 = \mathbf{92.850}$ tham số (vượt xa tổng `64.293` của bài báo!), hay công thức tham số chuẩn của `LSTM(32)` là $128(d + 33) + 33 = 7.435$ giải ra số cột đầu vào lẻ thập phân $d = 57,83$, chứng minh bài báo gốc đã ghi nhầm cấu hình hoặc chép sai số tham số.

##### Câu 11: *"Thầy soi rất kỹ thấy hệ số biến thiên `CV%` đánh giá độ ổn định theo tháng có chỗ ghi LSTM là `2,12%` (Bảng 6 Excel), có chỗ trong log JSON và bản nháp cũ lại ra `2,17%` (hay XGBoost `6,75%` vs `6,79%`). Vì sao có độ lệch nhỏ này và nhóm chọn con số nào làm chuẩn chính thức?"*
- **Thầy đang muốn kiểm tra điều gì?** Kiểm tra độ tỉ mỉ trong xử lý sai số làm tròn số học (floating-point & intermediate rounding) và nguyên tắc quản trị "một nguồn sự thật duy nhất" (Single Source of Truth) khi làm phân tích dữ liệu.
- **Cách trả lời chuẩn, ngắn gọn (3–4 câu):**
  Dạ thưa thầy, độ chênh nhỏ `0,01–0,09` điểm phần trăm này sinh ra thuần túy do **thứ tự làm tròn số trung gian** chứ không phải do khác dữ liệu dự báo ạ. Cụ thể, trong hàm `monthly_rmse()` lưu ra tệp JSON ban đầu, code đã làm tròn sớm độ lệch chuẩn 5 tháng của LSTM (`0,1760 → 0,18`) và trung bình 5 tháng (`8,2977 → 8,30`) về 2 chữ số thập phân rồi mới chia tỷ lệ nên ra `0,18 / 8,30 = 2,17%` (tương tự XGBoost lấy `0,53 / 7,81 = 6,79%`). Trong khi đó, công thức `STDEV.S / AVERAGE` trên **Bảng 6** giữ nguyên độ chính xác số thực trước khi làm tròn kết quả cuối cùng nên cho giá trị **`2,12%`** cho LSTM và **`6,75%`** cho XGBoost — khớp sát tuyệt đối với kết quả tính thẳng từ tệp Parquet gốc (`2,1210%` và `6,7539%`). Tuân thủ nguyên tắc tính toán khoa học là *"không làm tròn ở bước trung gian"*, nhóm đã chốt bộ số chuẩn **Bảng 6 (`LSTM = 2,12%`, `CNN-LSTM = 3,61%`, `LR = 3,83%`, `GRU = 5,88%`, `XGBoost = 6,75%`, `CNN = 6,97%`)** làm nguồn chính thức duy nhất xuyên suốt báo cáo và biểu đồ **Hình H7**.

##### Câu 12: *"Trong phần tồn kho (thí nghiệm N6 / Kịch bản 3), tại sao đổi từ độ lệch chuẩn `sigma_Test` sang `sigma_Val` lại làm thay đổi chi phí thiếu hàng, và vì sao chi phí thiếu hàng mô phỏng của nhóm thấp hơn bài báo gốc tới gần một nửa?"*
- **Thầy đang muốn kiểm tra điều gì?** Kiểm tra xem nhóm có hiểu cầu nối từ **sai số dự báo AI** sang **quyết định nhập kho thực tế** và lý do giải tích đằng sau sự chênh lệch chi phí với bài báo hay không.
- **Cách trả lời chuẩn, ngắn gọn (3–4 câu):**
  Dạ ở thời điểm đầu tháng 08/2017 khi bắt đầu vận hành kho, doanh nghiệp chưa thể biết trước sai số tương lai (`sigma_Test`) để đặt mức tồn kho an toàn $z \cdot \sigma$, mà bắt buộc phải ước lượng từ sai số quá khứ trên tập kiểm định (`sigma_Val`). Vì doanh số cuối năm 2017 tăng cao hơn giai đoạn trước khiến `sigma_Val` thấp hơn `sigma_Test` đến `4,15%` ở các mạng học sâu, việc dùng `sigma_Val` trong Kịch bản 3 (`k3_sigma_val.csv`) làm lớp đệm an toàn mỏng đi, kéo chi phí phạt thiếu hàng của GRU tăng từ `111.261 USD` lên `125.741 USD` và làm mức phục vụ hụt nhẹ xuống `92,98%`. Còn khi đối chiếu ở **Bảng 7 (Hình H5)**, tổng chi phí mô phỏng từng ngày của nhóm thấp hơn hẳn bài báo (`XGBoost: 588.023 USD` so với `656.709 USD`) là do bài báo không hề chạy mô phỏng chuỗi ngày mà dùng công thức tính tắt nhân thẳng xác suất thiếu hàng `5%` (`0,05 × RMSE`). Về mặt toán xác suất, dưới phân phối chuẩn tại $z = 1,65$, lượng thiếu hàng kỳ vọng đúng phải tính theo hàm mất mát chuẩn tắc $L(1,65) \approx \mathbf{0,0206 \cdot \sigma}$ — nhỏ hơn **2,4 lần** con số `0,05` của bài báo, nên công thức tắt của bài báo đã thổi phồng chi phí thiếu hàng lên quá mức thực tế!

##### Câu 13: *"Đứng ở góc độ giám đốc chuỗi bán lẻ không rành toán, em hãy giải thích ngắn gọn con số `z*` Newsvendor ở Bảng 8 và Hình H6 giúp công ty tiết kiệm tiền thật như thế nào?"*
- **Thầy đang muốn kiểm tra điều gì?** Kiểm tra khả năng chuyển hóa kết quả học thuật phức tạp thành **khuyến nghị quản trị kinh doanh sắc bén** sinh lời trực tiếp cho doanh nghiệp.
- **Cách trả lời chuẩn, ngắn gọn (3–4 câu):**
  Dạ thưa thầy, hệ số `z` chính là "nút vặn mức độ lo xa" khi nhập hàng dự phòng: vặn `z` cao thì kệ luôn đầy hàng nhưng tốn tiền tồn kho, vặn `z` thấp thì nhẹ vốn nhưng dễ cháy hàng mất khách. Sai lầm của bài báo gốc (**N22**) là áp đặt cứng một mức `z = 1,65` (tức luôn đòi đáp ứng 95%) cho mọi mặt hàng bất kể lời lãi ra sao. Áp dụng công thức tối ưu **Newsvendor (`z*`)** trên **Bảng 8 và Hình H6**, nhóm chỉ ra doanh nghiệp phải vặn nút `z*` linh hoạt theo tỷ lệ phạt thiếu hàng trên phí lưu kho (`Cs/Ch`): với mặt hàng biên lợi nhuận mỏng hoặc khách dễ mua món thay thế (`Cs/Ch = 3:1`), hạ `z` từ `1,65` xuống **`z* = 0,674`** giúp mô hình XGBoost **cắt giảm ngay `26,69%` tổng chi phí** (từ `520.113 USD` xuống chỉ còn **`381.288 USD`**, tiết kiệm gần `139.000 USD` tiền ứ đọng kho!). Ngược lại, với mặt hàng chủ lực mà hết hàng là mất uy tín lớn (`Cs/Ch = 20:1`), `z* = 1,668` gần trùng với `1,65` (chỉ lệch `< 0,25%`), nghĩa là chỉ những mặt hàng thiết yếu biên lợi nhuận cao mới xứng đáng duy trì mức tồn kho an toàn 95%.

---

#### Nhóm (d) — Câu hỏi bẫy về Quy trình Code, Sử dụng AI & Tính trung thực học thuật

##### Câu 14: *"Thầy cho phép dùng AI hỗ trợ code, nhưng nếu bây giờ thầy yêu cầu mở Google Colab chạy lại trực tiếp 1 ô code ngay tại lớp — hoặc bấm máy tính tay kiểm tra 1 con số bất kỳ — thì số có ra y hệt báo cáo không?"*
- **Thầy đang muốn kiểm tra điều gì?** Đánh thẳng vào quy định cốt lõi nhất của `Note buổi 1`: sinh viên làm chủ code & hiểu rõ cơ chế tất định/ngẫu nhiên của máy tính hay chỉ chạy code AI tạo ra một cách thụ động.
- **Cách trả lời chuẩn, ngắn gọn (3–4 câu):**
  Dạ chúng em sẵn sàng mở Colab chạy ngay tại lớp ạ! Với toàn bộ nhánh chạy trên CPU gồm **Linear Regression (`B01`), XGBoost (`B02` khóa `SEED = 42`), kiểm định thống kê (`NB04`) và mô phỏng tồn kho (`NB05`)**, chạy lại trực tiếp chỉ mất từ vài giây đến **`1,05 phút`** và cho kết quả **khớp 100% đến chữ số thập phân thứ 4** (nhóm đã chạy kiểm chứng lặp 5 lần `XG1–XG5` trong `NB02` đều ra đúng một con số duy nhất). Riêng với 4 mạng Học sâu trên GPU (`NB03`), do các phép cộng song song dấu phẩy động trên nhân CUDA/CuDNN không hoàn toàn tất định giữa các đời card đồ họa Colab khác nhau nên nếu huấn luyện lại từ đầu sai số có thể nhích nhẹ `±0,01–0,03` đơn vị nhưng tuyệt đối không làm đổi thứ hạng; đồng thời nhóm đã lưu sẵn toàn bộ `12` tệp dự báo gốc trong `preds/` để thầy có thể tái kiểm chứng tức thì mọi bảng số trong 5 giây. Còn nếu thầy yêu cầu bấm máy tính tay không dùng code ngay trên bục giảng, chúng em có thể tính tay trực tiếp ngay công thức đếm `105.093` tham số CNN (**Bảng 6**), mức tồn kho bình quân `491.008 / (0,5 × 76.500) = 12,84` sản phẩm/ngày (**Bảng 7**) hay điểm tối ưu `z*` Newsvendor (**Bảng 8**)!

##### Câu 15: *"Các công thức trong báo cáo như Causal STL hay hệ số `0,9545` ở công thức tồn kho là nhóm lấy từ bài báo gốc hay nhờ AI tự bịa ra? Đâu là thuật toán đã học trên lớp và đâu là đóng góp thực sự của nhóm?"*
- **Thầy đang muốn kiểm tra điều gì?** Kiểm tra tính liêm chính học thuật (trích dẫn trung thực, không nhận vơ nhưng cũng không để "hằng số rơi từ trên trời xuống") và đối chiếu yêu cầu tối thiểu 6 phương pháp của môn học.
- **Cách trả lời chuẩn, ngắn gọn (3–4 câu):**
  Dạ bám sát yêu cầu của thầy từ buổi đầu tiên, đồ án tích hợp hơn 6 phương pháp trên 2 bộ dữ liệu bán lẻ thực tế: nhóm phương pháp **đã học trong môn** gồm *Hồi quy tuyến tính (LR), phân rã chuỗi thời gian STL, kiểm định giả thuyết t-test & Wilcoxon*, kết hợp nhóm thuật toán **mở rộng ngoài chương trình** gồm *XGBoost, 1D-CNN, LSTM, GRU, CNN-LSTM* và *tối ưu tồn kho (R, S) / Newsvendor*. Nhóm phân định rất rạch ròi nguồn gốc từng công thức: khung mô hình và tham số gốc được trích dẫn từ bài báo *Alsaif (2026)*, còn những chỗ bài báo mập mờ hoặc tính sai đều do nhóm tự chứng minh và thiết kế lại có kiểm chứng thực nghiệm. Điển hình như **Causal STL một phía** là thiết kế kỹ thuật của nhóm để vá lỗi rò rỉ tương lai, còn hằng số `0,9545` trong công thức tồn kho tính thẳng là hệ số truyền dẫn `Bias` được nhóm **giải ngược bằng đại số** từ chính Bảng 7 của bài báo gốc (khớp khít 25/25 con số của bài báo với sai số `≤ 3 USD` trong `NB05`), qua đó chứng minh bài báo gốc chỉ dùng công thức xấp xỉ tĩnh chứ chưa hề mô phỏng tồn kho từng ngày như nhóm đã thực hiện!

