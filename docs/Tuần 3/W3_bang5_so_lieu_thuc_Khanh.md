# Kết quả thực nghiệm Thế Khánh — Tuần 3

Bảng 5 (kết quả RUN W3):

| Mô hình | h=1 | h=7 | h=14 | h=30 | Suy giảm (%) |
|---|---:|---:|---:|---:|---:|
| LSTM | 8.1791 | 8.1429 | 8.1244 | 8.1798 | +0.01% |
| GRU | 8.2980 | 8.1750 | 8.2207 | 8.4142 | +1.40% |

Công thức suy giảm = (RMSE_30 - RMSE_1)/RMSE_1 × 100%.
Kết quả h=1 ở đây khác B04/B05 Tuần 2 vì điều kiện 20 epoch và batch=128.
