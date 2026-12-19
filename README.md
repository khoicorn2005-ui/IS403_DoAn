<div align="center">

# 📊 Tái hiện & Mở rộng Khung Đánh giá Dự báo Nhu cầu Bán lẻ Gắn với Quyết định Tồn kho

**Đồ án môn học IS403 — Phân tích Dữ liệu Kinh doanh | Trường Đại học Công nghệ Thông tin (UIT – ĐHQG-HCM)**  
*Nghiên cứu tái hiện độc lập, kiểm chứng toán học và phản biện bài báo của Suleiman Ali Alsaif (2026) — Frontiers in Artificial Intelligence*

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![XGBoost](https://img.shields.io/badge/XGBoost-Histogram-EB4034?style=for-the-badge)](https://xgboost.readthedocs.io/)
[![TensorFlow](https://img.shields.io/badge/TensorFlow%20%2F%20Keras-Deep%20Learning-FF6F00?style=for-the-badge&logo=tensorflow&logoColor=white)](https://www.tensorflow.org/)
[![Google Colab](https://img.shields.io/badge/Google%20Colab-T4%20GPU-F9AB00?style=for-the-badge&logo=googlecolab&logoColor=white)](https://colab.research.google.com/)
[![Seed](https://img.shields.io/badge/Reproducible-SEED%20%3D%2042-16A34A?style=for-the-badge)](#)
[![Report](https://img.shields.io/badge/B%C3%A1o%20c%C3%A1o-Springer%20LNCS%20(DOCX)-1F4E79?style=for-the-badge)](docs/Nhom15-BaoCao.docx)
[![Slides](https://img.shields.io/badge/Slide-Thuy%E1%BA%BFt%20tr%C3%ACnh%20(PDF)-D97706?style=for-the-badge)](docs/Slide_IS403.pdf)

[🎯 Tổng quan](#-tổng-quan-dự-án) • [⚙️ Quy trình](#-kiến-trúc-pipeline-chống-rò-rỉ) • [📈 Kết quả nổi bật](#-kết-quả-thực-nghiệm-nổi-bật) • [🔍 6 Phản biện trọng tâm](#-6-phát-hiện-phản-biện-bài-báo-gốc) • [🖼️ Thư viện biểu đồ](#️-thư-viện-biểu-đồ-300-dpi) • [🚀 Hướng dẫn chạy](#-hướng-dẫn-tái-lập-thực-nghiệm) • [👥 Thành viên](#-nhóm-thực-hiện)

</div>

---

## 🎯 Tổng quan dự án

Dự án thực hiện **tái hiện độc lập 100% từ mã nguồn**, **kiểm chứng toán học** và **mở rộng định hướng quyết định vận hành** cho quy trình đánh giá chuẩn dự báo nhu cầu bán lẻ kết hợp chính sách tồn kho định kỳ $(R, S)$ của **Alsaif (2026)** trên hơn **1,75 triệu bản ghi** thuộc hai bộ dữ liệu bán lẻ thực tế từ Kaggle:

* 🛒 **Store Item Demand Forecasting (Bộ chính):** `913.000` quan trắc (`10 cửa hàng × 50 mặt hàng = 500 chuỗi`, đủ `1.826 ngày` từ `01/01/2013` đến `31/12/2017`) — so sánh có kiểm soát **6 mô hình** (`LR`, `XGBoost`, `1D-CNN`, `LSTM`, `GRU`, `CNN-LSTM`), kiểm định thống kê ghép cặp và mô phỏng chi phí tồn kho.
* 🏪 **Rossmann Store Sales (Bộ mở rộng):** `1.115 cửa hàng`, `844.338` bản ghi mở cửa hợp lệ (`Open = 1, Sales > 0`, loại bỏ cứng biến rò rỉ `Customers`) — kiểm chứng khả năng mở rộng quy mô và vai trò của biến ngoại sinh (`Promo`, lịch lễ, loại cửa hàng).

> 💡 **Điểm sáng cốt lõi:** Không chỉ tái hiện sát sao kết luận thực nghiệm (**XGBoost giữ vững Hạng 1** với `RMSE = 7,8255` trên Store Item và `840,16` trên Rossmann, huấn luyện chỉ `~1 phút`), nhóm còn **chứng minh bằng đại số và khắc phục 6 điểm bất nhất phương pháp luận** của bài báo gốc — đặc biệt tối ưu hóa hệ số an toàn $z^*$ theo định lý **Newsvendor**, giúp **giảm tới 26,69% chi phí tồn kho** (tiết kiệm `138.825 USD` ở tỷ lệ $C_s/C_h = 3:1$) và khôi phục hoàn toàn tính nhất quán thứ hạng mô hình.

---

## ⚙️ Kiến trúc Pipeline chống rò rỉ

Toàn bộ hạ tầng tiền xử lý được chuẩn hóa trong [`notebooks/utils.py`](notebooks/utils.py) với cơ chế chống rò rỉ dữ liệu (*Data Leakage*) nghiêm ngặt theo trục thời gian:

```mermaid
flowchart LR
    A["📂 Dữ liệu gốc<br/>Store Item (913k)<br/>Rossmann (844k)"] --> B["🛡️ Tiền xử lý chống rò rỉ<br/>Sắp xếp chuỗi · .shift(1)<br/>Train-only fit · Causal STL 1 phía"]
    B --> C["🤖 6 Mô hình dự báo<br/>Cổ điển: LR, XGBoost (64 đt)<br/>Học sâu: CNN, LSTM, GRU, CNN-LSTM (T=29)"]
    C --> D["📐 Kiểm định & Đa bước<br/>t-test · Wilcoxon · Holm (m=7)<br/>Direct Multi-step h = 1, 7, 14, 30"]
    D --> E["📦 Quyết định Tồn kho (R, S)<br/>Mô phỏng từng chuỗi-ngày<br/>Ước lượng σ_val · Tối ưu z* Newsvendor"]
```

* **Causal STL một phía:** Khớp mùa vụ tuần `STL(period=7, robust=True)` chỉ trên `date <= train_end`, ước lượng xu hướng bằng trung bình trượt mũ một phía `EWM(span=14)` và dịch lùi `.shift(1)` — tổng 3 thành phần khớp đúng `lag_1` (sai số `< 1,6e-5`), loại bỏ triệt để hiện tượng giảm sai số ảo của STL hai phía (`7,3235` → `7,8255`).
* **Khóa mốc cắt thời gian:** Tập kiểm thử giữ kín 5 tháng cuối `08–12/2017` (`76.500` dòng); 4 mạng học sâu tách 20% cuối của tập huấn luyện từ `31/08/2016` (`167.500` dòng) làm tập dừng sớm và chỉ khớp `StandardScaler` trên 80% dữ liệu học đầu (`669.000` dòng).

---

## 📈 Kết quả thực nghiệm nổi bật

### 1. Hiệu năng 6 mô hình trên Store Item Demand (`N = 76.500`)

| Hạng | Mô hình | RMSE (Nhóm) | RMSE (Bài báo) | MAE | $R^2$ | Bias | CV 5 tháng | Thời gian |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 🥇 **1** | **XGBoost** | **7,8255** | 7,95 (1) | **6,0305** | **0,9332** | **−0,3288** | 6,75% | **1,05 phút** |
| 🥈 **2** | **1D-CNN** | 8,0406 | 8,08 (3) | 6,1660 | 0,9295 | −0,8438 | 6,97% | 19,08 phút |
| 🥉 **3** | **CNN-LSTM** | 8,1082 | 8,56 (4) | 6,2177 | 0,9283 | −0,3592 | 3,61% | 23,85 phút |
| 4 | **LSTM** | 8,2998 | 8,64 (5) | 6,3194 | 0,9249 | −0,7888 | **2,12%** *(ổn định nhất)* | 24,93 phút |
| 5 | **GRU** | 8,3301 | 8,02 (2) | 6,3752 | 0,9243 | −1,1568 | 5,88% | 14,60 phút |
| 6 | **Linear Regression** | 8,4899 | 9,33 (6) | 6,6243 | 0,9214 | +0,7396 | 3,83% | 0,11 phút |

### 2. Chi phí tồn kho & Tối ưu Newsvendor (`NB05`)
* **Tại tỷ lệ cơ sở $C_s/C_h = 10:1$ ($z = 1,65$):** **XGBoost** đạt tổng chi phí mô phỏng thấp nhất là **`588.023 USD`**, tiết kiệm **`86.017 USD` (−12,76%)** so với LR cơ sở (`674.040 USD`) và **`20.474 USD` (−3,36%)** so với LSTM (`608.497 USD`).
* **Tối ưu hóa hệ số an toàn $z^* = \Phi^{-1}(C_s/(C_s+C_h))$:** Khi chuyển từ $z = 1,65$ cố định sang $z^* = 0,6745$ (ở tỷ lệ `3:1`), tổng chi phí của XGBoost giảm mạnh **−26,69%** (từ `520.113 USD` xuống **`381.288 USD`**, tiết kiệm **`138.825 USD`**), đồng thời đưa thứ hạng cả 6 mô hình trùng khớp 100% theo thứ tự RMSE trên cả 3 tỷ lệ `3:1`, `10:1` và `20:1`.

### 3. Mở rộng quy mô trên Rossmann Store Sales (`NB06`)

| Cấu hình mô hình | RMSE | MAE | $R^2$ | Thời gian | Ghi chú |
| :--- | :---: | :---: | :---: | :---: | :--- |
| (1) Linear Regression (Cơ sở) | 1.262,17 | 897,14 | 0,8293 | 0,0042 phút | Baseline tuyến tính |
| (2) XGBoost thuần thời gian & độ trễ | 898,78 | 615,70 | 0,9134 | 0,3943 phút | Giảm 28,79% RMSE so với LR |
| **(3) XGBoost + Biến ngoại sinh** | **840,16** | **576,20** | **0,9244** | **0,6530 phút** | **Giảm 33,44% so với LR · Khớp 99,88% bài báo (841,20)** |

---

## 🔍 6 Phát hiện phản biện bài báo gốc

| # | Khía cạnh | Công bố trong Alsaif (2026) | Kiểm chứng & Chứng minh của nhóm |
| :-: | :--- | :--- | :--- |
| **1** | **Dữ liệu & Causal STL** | Ghi 1.913 ngày bị khuyết còn 913.000 dòng; nhắc biến ngày lễ/khuyến mãi ở Store Item; không tách STL một phía. | Đủ `1.826 ngày × 500 = 913.000 dòng` (0 khuyết, 0 biến lễ); vá STL hai phía (`7,3235`) bằng **Causal STL một phía** về mức trung thực `7,8255`. |
| **2** | **Tham số mạng Học sâu** | Bảng 6 ghi CNN `64.293`, LSTM `7.435`, GRU `32.791`, CNN-LSTM `32.000`. | Chứng minh bất khả thi đại số: riêng tầng `Flatten→Dense(50)` của CNN đã có `92.850 > 64.293` (chuẩn: `105.093`); `LSTM(32)` giải ra số đặc trưng $d \approx 24,83$ lẻ thập phân (chuẩn: `12.193`). |
| **3** | **Ổn định tháng & GRU** | GRU hạng 2 (`8,02`); tự mâu thuẫn khi vừa khen XGBoost ổn định nhất vừa ghi CNN `CV = 1,48%`. | **LSTM** ổn định nhất (`CV = 2,12%`); XGBoost/CNN có CV cao hơn vì bắt nhạy nhịp giảm cầu tháng 12 (`6,97` / `7,28`). GRU (`64 units`) dừng sớm ở `epoch 2` (`Bias = −1,16`) lùi xuống hạng 5. |
| **4** | **Dự báo đa bước 1–30 ngày** | Bỏ trống CNN-LSTM; lệch `h = 1` với Bảng 1 (`7,23` vs `7,95`); tính nhầm `(9,23 − 7,23)/7,23 = 27,66%` thành `18%`. | Bổ sung đầy đủ CNN-LSTM (`−0,06%`); dự báo trực tiếp chống rò rỉ giữ tốc độ suy giảm chỉ từ **`−0,06%` đến `+2,76%`** trên cả 6 mô hình (`XGBoost: −0,01%`, `LR: +2,76%`). |
| **5** | **Kiểm định 500 chuỗi** | 3/7 cặp không có ý nghĩa sau Holm; 4/7 dòng có **Cohen's d nằm ngoài khoảng tin cậy 95%**. | Cả **7/7 cặp đều có ý nghĩa mạnh** ($p_{\text{Holm}} \le 1,45 \times 10^{-5}$); **100% Cohen's d nằm chính xác tại trung điểm 95% CI**. |
| **6** | **Tồn kho & Tối ưu $z^*$** | Viết công thức 4 ngày (`≈ 189 đv`) nhưng tính tĩnh 1 ngày (`≈ 13 đv`) bằng `0,05 × RMSE`; bỏ LR; giữ cứng `z = 1,65`. | Hàm tổn thất chuẩn $L(1,65) \approx 0,0206 < 0,05$ nên chi phí mô phỏng thực thấp hơn `8,9%–21,0%`; bổ sung LR; tối ưu $z^*$ Newsvendor giảm tới **`26,69%`** chi phí ở `3:1`. |

---

## 🖼️ Thư viện biểu đồ 300 DPI

<table>
  <tr>
    <td width="50%" align="center">
      <img src="figs/H1_rmse_bar.png" alt="So sánh RMSE Bài báo vs Nhóm" width="100%"/>
      <br/><sub><b>Hình 1.</b> So sánh RMSE tập kiểm thử: Bài báo gốc vs Nhóm (6 mô hình)</sub>
    </td>
    <td width="50%" align="center">
      <img src="figs/H9_stat_tests.png" alt="Forest Plot Cohen's d" width="100%"/>
      <br/><sub><b>Hình 6.</b> Kiểm định thống kê ghép cặp & Cohen's d trên 500 chuỗi</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" align="center">
      <img src="figs/H5_inventory_cost.png" alt="Cơ cấu chi phí tồn kho" width="100%"/>
      <br/><sub><b>Hình 7.</b> Cơ cấu chi phí giữ hàng & thiếu hàng tại tỷ lệ 10:1 (z = 1,65)</sub>
    </td>
    <td width="50%" align="center">
      <img src="figs/H6_cost_sensitivity.png" alt="Độ nhạy chi phí và tối ưu Newsvendor" width="100%"/>
      <br/><sub><b>Hình 8.</b> Độ nhạy chi phí theo C_s/C_h & Hiệu quả tối ưu z* Newsvendor</sub>
    </td>
  </tr>
</table>

<details>
<summary><b>📂 Bấm để xem thêm 5 biểu đồ chi tiết còn lại (H2, H3, H4, H7, H8)</b></summary>
<br/>

| Biểu đồ | Minh họa |
| :---: | :--- |
| **Hình 2** | <img src="figs/H4_actual_vs_pred.png" width="85%"/><br/>*Doanh số thực tế vs dự báo XGBoost, CNN, GRU (Cửa hàng 1 – Mặt hàng 1)* |
| **Hình 3** | <img src="figs/H2_monthly_rmse.png" width="85%"/><br/>*Biến động RMSE theo 5 tháng kiểm thử (08–12/2017)* |
| **Hình 4** | <img src="figs/H7_efficiency_stability.png" width="85%"/><br/>*Tương quan Thời gian huấn luyện (phút) và Độ ổn định theo tháng (CV%)* |
| **Hình 5** | <img src="figs/H3_horizon_degradation.png" width="85%"/><br/>*Biến động RMSE theo chân trời dự báo trực tiếp đa bước h = 1, 7, 14, 30 ngày* |
| **Hình 9** | <img src="figs/H8_rossmann_fi.png" width="85%"/><br/>*Top 20 đặc trưng quan trọng nhất của XGBoost + ngoại sinh trên Rossmann* |

</details>

---

## 📁 Cấu trúc kho lưu trữ

```text
IS403_DoAn/
├── docs/
│   ├── Nhom15-BaoCao.docx                 # 📝 Báo cáo khoa học hoàn chỉnh 5 chương chuẩn Springer LNCS (15 bảng, 9 hình 300 DPI)
│   ├── Slide_IS403.pdf                    # 🎞️ Slide thuyết trình bản PDF (18 slide chính + 2 phụ lục)
│   ├── Slide_IS403.pptx                   # 🖥️ Slide thuyết trình bản gốc PowerPoint
│   └── IS403_ThucNghiem.xlsx              # 📊 Bảng tổng hợp & công thức đối chiếu tự động Bảng 1–9
├── figs/                                  # 🖼️ Sơ đồ tổng quan pipeline (H0) & 9 biểu đồ kết quả 300 DPI (H1–H9)
├── notebooks/
│   ├── utils.py                           # ⚙️ Hạ tầng dùng chung (SEED=42, Causal STL, tồn kho)
│   ├── NB01_du_lieu_dac_trung.ipynb       # 1️⃣ Kiểm tra dữ liệu, chống rò rỉ & tạo 3 bộ feat_*_v2
│   ├── NB02_mo_hinh_co_dien.ipynb         # 2️⃣ Linear Regression, XGBoost, dò 3 Fold & N3
│   ├── NB03_cnn_cnnlstm.ipynb             # 3️⃣ Cửa sổ 3D WindowSeq, 1D-CNN & CNN-LSTM (GPU)
│   ├── NB03_lstm_gru.ipynb                # 4️⃣ LSTM (32u), GRU (64u) & trực quan hóa (GPU)
│   ├── NB04_kiem_dinh_thong_ke.ipynb      # 5️⃣ Paired t-test, Wilcoxon, Holm-Bonferroni & Cohen's d
│   ├── NB05_chi_phi_ton_kho.ipynb         # 6️⃣ 4 kịch bản tồn kho (R, S), σ_val & tối ưu z* Newsvendor
│   └── NB06_rossmann_xgboost.ipynb        # 7️⃣ Mở rộng quy mô Rossmann (1.115 cửa hàng)
└── runs/                                  # 🧾 Nhật ký thực nghiệm chốt (JSON & CSV đối chiếu)
```

> ⚠️ **Lưu ý dung lượng dữ liệu:** Các tệp dữ liệu lớn (`data/*.csv`, `data/features/*.parquet` ~257 MB) và tệp dự báo trung gian (`preds/*.parquet`, `runs/*.keras`) được loại trừ khỏi Git bằng `.gitignore` để kho lưu trữ gọn nhẹ. Bạn có thể tải bộ dữ liệu gốc miễn phí từ Kaggle theo hướng dẫn bên dưới và chạy `NB01` để tự tái tạo 100%.

---

## 🚀 Hướng dẫn tái lập thực nghiệm

1. **Tải dữ liệu gốc từ Kaggle** và đặt đúng cấu trúc thư mục:
   * [Store Item Demand Forecasting](https://www.kaggle.com/competitions/demand-forecasting-kernels-only) → lưu `train.csv` vào `data/storeitem/train.csv`
   * [Rossmann Store Sales](https://www.kaggle.com/c/rossmann-store-sales) → lưu `train.csv`, `store.csv` vào `data/rossmann/`
2. **Môi trường khuyến nghị:** Google Colab (bật **T4 GPU** cho `NB03_*`) hoặc Python `3.10+` với các thư viện chính:
   ```bash
   pip install numpy pandas pyarrow scikit-learn xgboost tensorflow statsmodels scipy matplotlib openpyxl
   ```
3. **Chạy tuần tự các Notebook:**
   * `NB01_du_lieu_dac_trung.ipynb` → sinh `feat_full_v2.parquet`, `feat_val80_v2.parquet`, `feat_leak_n3.parquet`
   * `NB02_mo_hinh_co_dien.ipynb` → huấn luyện `LR`, `XGBoost` & xuất dự báo `B01–B02`, `V01–V02`
   * `NB03_cnn_cnnlstm.ipynb` & `NB03_lstm_gru.ipynb` → huấn luyện 4 mạng Học sâu (`B03–B06`, `V03–V06`) & dự báo đa bước
   * `NB04_kiem_dinh_thong_ke.ipynb` → kiểm định 7 cặp mô hình & xuất Hình H9
   * `NB05_chi_phi_ton_kho.ipynb` → chạy 4 kịch bản tồn kho & tối ưu Newsvendor (`H5`, `H6`)
   * `NB06_rossmann_xgboost.ipynb` → chạy 3 cấu hình Rossmann & xuất Hình H8

---

## 👥 Nhóm thực hiện

| Thành viên | Vai trò & Mảng phụ trách chính | Liên hệ |
| :--- | :--- | :--- |
| **Tăng Anh Khôi** *(Nhóm trưởng)* | Hạ tầng `utils.py`, Mô phỏng tồn kho & Tối ưu Newsvendor (`NB05`), Biên tập Báo cáo Springer | `24520868@gm.uit.edu.vn` |
| **Nguyễn Trung Kiên** | Tiền xử lý chống rò rỉ & Causal STL (`NB01`), Kiểm định thống kê ghép cặp (`NB04`) | UIT – ĐHQG-HCM |
| **Phạm Hào Kiệt** | Mô hình cổ điển LR & XGBoost (`NB02`), Mở rộng quy mô Rossmann (`NB06`) | UIT – ĐHQG-HCM |
| **Hà Phan Khánh Duy** | Pipeline cửa sổ 3D `WindowSeq`, Mạng `1D-CNN` & `CNN-LSTM` (`NB03`) | UIT – ĐHQG-HCM |
| **Nguyễn Thế Khánh** | Mạng hồi quy `LSTM` & `GRU` (`NB03`), Hệ thống trực quan hóa biểu đồ 300 DPI | UIT – ĐHQG-HCM |

---

## 📚 Tài liệu tham khảo gốc

```bibtex
@article{alsaif2026systematic,
  title   = {A systematic benchmarking pipeline for demand forecasting and inventory-aware supply chain decision support},
  author  = {Alsaif, Suleiman Ali},
  journal = {Frontiers in Artificial Intelligence},
  volume  = {9},
  pages   = {1936360},
  year    = {2026},
  doi     = {10.3389/frai.2026.1936360}
}
```