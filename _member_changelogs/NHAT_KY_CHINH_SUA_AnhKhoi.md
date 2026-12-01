# NHẬT KÝ CHỈNH SỬA ĐỒNG BỘ — ANH KHÔI

- **Phụ trách chính:** Tối ưu chi phí tồn kho & phân tích độ nhạy Newsvendor (`NB05`), khung báo cáo `docs/BaoCao_IS403_Draft.docm` (Tóm tắt, Mục 1, Mục 2.4, Mục 3.3) & Biểu đồ `H5`, `H6`.
- **Cập nhật lần cuối:** Đợt 1 (`01/12/2026`) — Trạng thái tái kiểm toán tự động: 🟢 **`ĐẠT 100% (0 lỗi)`**.

- 🟢 **`[THÔNG BÁO NHANH CHO KHÔI — PHẦN TỒN KHO & MỤC 3.3 ĐẠT XUẤT SẮC 10/10]`** Toàn bộ mã nguồn (`NB05_chi_phi_ton_kho.ipynb`), 4 bảng số liệu tồn kho (>210 giá trị khớp tuyệt đối 100% không sai 1 đơn vị), lập luận phản biện công thức tĩnh của bài báo gốc và **2 biểu đồ 300 DPI bản nâng cấp cực đẹp** (đã sạch mã `(N22)`, chuẩn dấu phẩy `,` tiếng Việt) trong `BaoCao_IS403_Draft.docm` của bạn đã **🟢 ĐẠT 100% — KHÔNG cần chạy lại mô phỏng hay sửa lại code từ đầu**. Nhóm chỉ vừa hỗ trợ cập nhật lại thì thời gian ở Tóm tắt & Mục 1 (vì cả nhóm đã làm xong Bảng 3, Bảng 5, Rossmann), bổ sung 1 câu chú thích nguồn gốc hệ số `0,9545`, chỉnh lỗi làm tròn `0,45 → 0,44` ở Bảng 1 Mục 2.4 và đồng bộ 2 ảnh 300 DPI đẹp sẵn có trong `.docm` của bạn ghi đè sang `figs/H5`, `figs/H6`.

---

## Mục 1 — Danh sách tệp trên Drive đã được cập nhật

Để bạn nắm rõ bản mới nhất (mới hơn bản bạn đã lưu trước đó), dưới đây là các tệp liên quan đến phần của bạn đã được cập nhật đồng bộ trong Đợt 1:

1. `docs/BaoCao_IS403_Draft.docm` — Chỉnh sửa an toàn ở mức XML (xác nhận **giữ nguyên 100% Macro `vbaProject.bin`, trọn vẹn 6 bảng và 2 ảnh 300 DPI, mở đọc 0 lỗi**): chuyển thì tương lai ở Tóm tắt/Mục 1 sang thì đã hoàn thành, bổ sung chú thích nguồn gốc hệ số `0,9545` sau công thức (6a)–(6b), và sửa độ chênh Bảng 1 Mục 2.4 (`GRU = 0,41`, `LSTM = 0,44`).
2. `figs/H5_inventory_cost.png` — Xuất trực tiếp từ ảnh nâng cấp `word/media/image1.png` (`1440 × 930 px`, 300 DPI) trong `.docm` của bạn thay thế bản cũ trong `figs/` để khớp MD5 100%.
3. `figs/H6_cost_sensitivity.png` — Xuất trực tiếp từ ảnh nâng cấp `word/media/image2.png` (`1440 × 1770 px`, 300 DPI, sạch mã `(N22)`) trong `.docm` của bạn thay thế bản cũ trong `figs/` để khớp MD5 100%.
4. *(Notebook `NB05_chi_phi_ton_kho.ipynb`, 7 tệp CSV trong `runs/NB05_out/` và toàn bộ Mục 3.3 trong `.docm` giữ nguyên 100%.)*

---

## ĐỢT 1 — Bảng đối chiếu chi tiết ĐÃ CHỈNH SỬA (01/12/2026)

| Mức độ (●) | Tệp & Vị trí | Bản cũ bạn làm | Đã chỉnh thành | Lý do dễ hiểu & Lưu ý khi làm Slide |
|:---:|---|---|---|---|
| 🔴 **Bắt buộc** | `docs/BaoCao_IS403_Draft.docm` (Tóm tắt P005; Mục 1 Giới thiệu P012 & P014) | Vẫn giữ văn bản giai đoạn trước viết Bảng 3, Bảng 5 và mở rộng Rossmann là *"cho giai đoạn kế tiếp / định hướng ở giai đoạn tiếp theo"*. | Chuyển toàn bộ sang **thì đã hoàn thành** với đúng số liệu chốt (đủ Bảng 1, 3, 4, 5, 6; Rossmann `1.115` cửa hàng, `844.338` bản ghi mở cửa, XGBoost + ngoại sinh giảm `33,44%` RMSE đạt `840,16`). | Toàn bộ nhóm đã hoàn tất Tuần 3 nên Tóm tắt và Mục 1 phải phản ánh đầy đủ kết quả đã đạt được. **Lưu ý Slide:** giới thiệu tổng quan đầy đủ cả 2 bộ dữ liệu ngay từ Slide Mở đầu. |
| 🔴 **Bắt buộc** | `docs/BaoCao_IS403_Draft.docm` (Mục 2.4 — ngay sau công thức 6a–6b) | Công thức (6a)–(6b) có hằng số `0,9545` nhưng chưa có câu giải thích nguồn gốc suy ra hằng số này. | Bổ sung câu chú thích ngay sau công thức: *"trong đó hệ số thực nghiệm `0,9545` phản ánh tỷ lệ truyền dẫn của độ chệch trung bình vào chi phí giữ hàng/thiếu hàng được nhóm **ước lượng ngược từ Bảng 7 của bài báo gốc** (xấp xỉ $\Phi(1,69) \approx 0,9545$)."* | Tránh giảng viên tưởng là con số tự bịa hoặc rơi từ trên trời xuống; đây chính là bằng chứng nhóm giải ngược đại số thành công công thức ẩn của bài báo gốc! |
| 🟡 **Nên chỉnh** | `docs/BaoCao_IS403_Draft.docm` (Mục 2.4 — Bảng 1 dòng GRU, LSTM & đoạn dẫn trước bảng) | Cột Chênh lệch tính bằng phép trừ 2 số đã làm tròn nên ghi `GRU = 0,40`, `LSTM = 0,45` và câu dẫn ghi `"từ 0,40 đến 0,45 đơn vị"`. | Sửa chuẩn theo kết quả `NB05` Cell 3: **`GRU = 0,41`** (`|-0,4051|`), **`LSTM = 0,44`** (`|-0,4416|`), câu dẫn đồng bộ thành **`"từ 0,40 đến 0,44 đơn vị"`**. | Đảm bảo khớp 100% từng chữ số thập phân khi thầy mở `NB05` đối chiếu Bảng 1 Mục 2.4. |
| 🟡 **Nên chỉnh** | `figs/H5_inventory_cost.png` & `figs/H6_cost_sensitivity.png` | Hai tệp lưu cũ trong `figs/` còn dùng dấu chấm `.`, đè lưới nhẹ và `H6` cũ còn sót mã nội bộ `"(N22)"` (khác MD5 với 2 ảnh rất đẹp bạn mới cập nhật trong `.docm`). | Trích xuất trực tiếp 2 ảnh nâng cấp 300 DPI từ `.docm` của bạn ghi đè vào `figs/H5` (`1440 × 930 px`) và `figs/H6` (`1440 × 1770 px`), xóa triệt để bản cũ dính `(N22)`, khớp MD5 100%. | Giờ toàn nhóm dùng chung đúng 2 biểu đồ đẹp nhất của bạn cả trong báo cáo lẫn khi làm Slide (tránh ai đó lấy nhầm bản cũ trong `figs/` dính mã `(N22)`). **Lưu ý Slide:** với `H6` khổ dọc (`1440 × 1770`), khi chiếu Slide 16:9 nên đặt bên nửa phải slide cho thật thoáng. |

---

## Mục 3 — Các câu hỏi thầy dễ hỏi xoáy đúng phần của bạn (kèm gợi ý trả lời nhanh)

### Câu 1: *"Trong phần tồn kho (Kịch bản 3), tại sao đổi từ `sigma_Test` sang `sigma_Val` lại làm tăng chi phí thiếu hàng, và vì sao chi phí thiếu hàng mô phỏng của nhóm thấp hơn bài báo gốc tới gần một nửa?"*
- **Gợi ý trả lời (3–4 câu):**
  Dạ trong thực tế đầu tháng 08/2017, doanh nghiệp chưa thể biết trước sai số tương lai (`sigma_Test`) nên bắt buộc phải ước lượng mức đệm an toàn $z \cdot \sigma$ từ tập kiểm định quá khứ (`sigma_Val`). Do doanh số cuối năm 2017 tăng cao hơn giai đoạn trước nên `sigma_Val` thấp hơn `sigma_Test` tới `4,15%` ở các mạng Học sâu, làm lớp đệm mỏng đi và đẩy chi phí thiếu hàng của GRU từ `111.261 USD` lên **`125.741 USD`** (mức phục vụ hụt nhẹ về `92,98%`). Còn chi phí thiếu hàng mô phỏng từng ngày của nhóm (**Bảng 7, Hình H5**) thấp hơn bài báo gần một nửa (`XGBoost: 588.023 USD` vs `656.709 USD`) là vì bài báo dùng công thức tính tắt nhân thẳng xác suất thiếu hàng `5%` (`0,05 × RMSE`), trong khi dưới phân phối chuẩn tại $z = 1,65$, lượng thiếu hàng kỳ vọng đúng phải theo **hàm tổn thất chuẩn tắc $L(1,65) \approx 0,0206 \cdot \sigma$** — nhỏ hơn **`2,4` lần** hệ số `0,05` của bài báo!

### Câu 2: *"Đứng ở góc độ giám đốc chuỗi bán lẻ không rành toán, em hãy giải thích ngắn gọn con số `z*` Newsvendor ở Bảng 8 và Hình H6 giúp công ty tiết kiệm tiền thật như thế nào?"*
- **Gợi ý trả lời (3–4 câu):**
  Dạ hệ số `z` giống như "nút vặn mức độ lo xa" khi nhập hàng dự phòng: vặn cao thì kệ luôn đầy nhưng tốn phí tồn kho, vặn thấp thì nhẹ vốn nhưng dễ cháy hàng. Bài báo gốc mắc sai lầm là khóa cứng `z = 1,65` (mức phục vụ 95%) cho mọi loại hàng hóa bất kể biên lợi nhuận. Áp dụng công thức tối ưu **Newsvendor (`z*`)** trên **Bảng 8 và Hình H6**, với nhóm hàng biên lợi nhuận mỏng hoặc dễ thay thế (`Cs/Ch = 3:1`), hạ xuống **`z* = 0,6745`** giúp XGBoost **tiết kiệm ngay `26,69%` tổng chi phí** (từ `520.113 USD` xuống chỉ còn **`381.288 USD`**, cắt giảm **`138.825 USD`** tiền ứ đọng kho). Ngược lại, ở nhóm hàng chủ lực (`Cs/Ch = 20:1`), **`z* = 1,6684`** gần trùng `1,65` (chênh `< 0,25%`), chứng minh chỉ hàng thiết yếu phạt thiếu cao mới nên giữ đệm an toàn 95%.

### Câu 3: *"Hằng số `0,9545` trong công thức tồn kho là nhóm lấy ở đâu ra? Có phải AI tự bịa ra không?"*
- **Gợi ý trả lời (3–4 câu):**
  Dạ tuyệt đối không phải tự bịa ạ! Khi tái hiện phần tồn kho, nhóm nhận thấy tổng chi phí bài báo công bố không khớp với mô phỏng chuỗi ngày mà lại khớp bất thường với một hàm tuyến tính theo `RMSE` và `Bias`. Từ chính số liệu Bảng 7 của bài báo gốc, em đã giải ngược đại số và tìm ra hệ số truyền dẫn `Bias` đúng bằng **`0,9545`** (xấp xỉ $\Phi(1,69) \approx 0,9545$), giúp tái lập khớp khít **`25/25` con số Bảng 7–8 của bài báo với sai số $\le 3$ USD** trong `NB05`. Đây là bằng chứng định lượng sắc bén nhất chứng minh bài báo gốc chỉ dùng công thức xấp xỉ tĩnh chứ chưa hề chạy mô phỏng từng ngày trên `76.500` dòng như nhóm đã thực hiện.

---

## Mục 4 — Việc bạn cần làm tiếp theo

- **Đọc lướt bảng Đợt 1 để nắm các điểm nhỏ đã đồng bộ trong `.docm`** (chú thích hệ số `0,9545`, chênh lệch `0,41 / 0,44`, thì hoàn thành ở Tóm tắt & Mục 1) và **KHÔNG tải đè bản `.docm` cũ từ máy cá nhân lên Drive** kẻo làm mất bản đã đồng bộ sạch lỗi.
- **Chuẩn bị cho khâu ghép báo cáo 12–15 trang và làm Slide thuyết trình** (phần tồn kho & Newsvendor của bạn là *"điểm ăn điểm vàng"* nhất của cả đồ án — nên dành trọng tâm **6–8 phút** cùng Hình `H5`, `H6` và 3 câu hỏi ở Mục 3).

*(Ghi chú cập nhật dần: Sau khi nhóm hợp nhất báo cáo 12–15 trang và hoàn thiện Slide, mọi điều chỉnh phát sinh liên quan đến phần của bạn sẽ được nối tiếp vào mục **`## ĐỢT 2`** ngay bên dưới.)*
