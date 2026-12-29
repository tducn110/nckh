# 04. Phân đoạn Ảnh Từng Giai đoạn & Tổng kết Đánh giá (Section 5 & Section 6)

- **Code thực thi:** [04_section5_image_segmentation.py](file:///home/pro/Documents/research/nckh/code/sup_clustering/scripts/04_section5_image_segmentation.py)
- **Số liệu kiểm chứng:** [section5_segmentation_summary.json](file:///home/pro/Documents/research/nckh/code/sup_clustering/data/section5_segmentation_summary.json)
- **Ảnh đầu vào từ Berkeley Segmentation Dataset (BSDS500):**
  - [bsds_143090.jpg](file:///home/pro/Documents/research/nckh/code/sup_clustering/data/bsds_143090.jpg) (đảo đá trên hồ nước & bầu trời — bố cục gần nhất với Figure 3)
  - [bsds_295087.jpg](file:///home/pro/Documents/research/nckh/code/sup_clustering/data/bsds_295087.jpg) (vòm đá tự nhiên, cây & bầu trời xanh)
- **4 hình ảnh theo từng giai đoạn xử lý:**
  - [fig04a_stage1_rgb_yuv_features.png](file:///home/pro/Documents/research/nckh/code/sup_clustering/figures/fig04a_stage1_rgb_yuv_features.png)
  - [fig04b_stage2_sup_iterative_evolution.png](file:///home/pro/Documents/research/nckh/code/sup_clustering/figures/fig04b_stage2_sup_iterative_evolution.png)
  - [fig04c_stage3_param_ablation_and_metric.png](file:///home/pro/Documents/research/nckh/code/sup_clustering/figures/fig04c_stage3_param_ablation_and_metric.png)
  - [fig04d_stage4_cluster_regions_and_second_image.png](file:///home/pro/Documents/research/nckh/code/sup_clustering/figures/fig04d_stage4_cluster_regions_and_second_image.png)

*(Ghi chú minh bạch về dữ liệu ảnh: Bài báo gốc không ghi mã số ảnh BSDS300 của Figure 3; ở đây ta tải trực tiếp hai ảnh tự nhiên thực từ kho chính thức `BIDS/BSDS500` có cấu trúc cảnh biển/đá/trời tương đương và downscale theo đúng tỉ lệ gốc `3:2` xuống `96 × 64 = 6,144` pixel để chạy SUP chính xác không xấp xỉ trong thời gian ngắn.)*

---

## 1. Bóc tách từng giai đoạn của Pipeline Phân đoạn Ảnh (Section 5, Pages 4–5)

### Giai đoạn 1 — Biểu diễn đặc trưng 5 chiều cho mỗi pixel (`fig04a`)

Mỗi pixel được coi là một `subject` trong $\mathbb{R}^5$ với 5 biến:
$$X_i^{(0)} = \left(\frac{x_i}{3},\; \frac{y_i}{3},\; Y_i,\; U_i,\; V_i\right)$$

1. **Tại sao dùng `YUV` thay cho `RGB`?**
   - Trong `RGB`, độ sáng và sắc độ bị trộn lẫn trên cả 3 kênh nên khoảng cách màu không tách biệt tốt biến thiên ánh sáng/bóng đổ với khác biệt màu sắc vật thể.
   - Trong `YUV` (chuẩn ITU-R BT.601):
     - **`Y` (`luma component`):** độ chói (tương đương ảnh xám), mang phần lớn năng lượng cấu trúc biên vật thể.
     - **`U, V` (`chrominance components`):** hai thành phần sắc độ xanh dương và đỏ, ít nhạy hơn với bóng đổ thuần độ sáng.
2. **Kiểm chứng định lượng hệ số chia `3` cho $(x, y)$ `[A]`:**
   - Bài báo viết: *"Since the variation on $x$ and $y$ are larger, we scale down both by a factor of 3."*
   - Đo trực tiếp độ lệch chuẩn (`std`) trên ảnh BSDS gốc `481 × 321` (`bsds_143090.jpg`, thang `8-bit YUV`):
     - Trước khi chia 3: `std(x) = 138.85`, `std(y) = 92.66`, `std(Y) = 41.75`, `std(U) = 10.10`, `std(V) = 9.54`.
     - Sau khi chia 3: **`std(x/3) = 46.28`, `std(y/3) = 30.89`** $\approx$ **`std(Y) = 41.75`**!
   - Điều này xác nhận bằng số liệu rằng phép chia 3 được thiết kế khớp với **thang `8-bit YUV`** (chứ không phải `YUV` chuẩn hóa về $[0, 1]$).

![Stage 1 RGB to YUV](../figures/fig04a_stage1_rgb_yuv_features.png)

---

### Giai đoạn 2 — Tiến hóa tự cập nhật theo từng vòng lặp (`fig04b`)

Áp dụng Eq. (1)–(2) với khoảng cách **`Manhattan distance` ($L_1$)** đúng như Section 5 (*"the sum of the difference in each dimension, instead of Euclidean distance"*):
$$d_1(p_i, p_j) = \frac{|x_i - x_j|}{3} + \frac{|y_i - y_j|}{3} + |Y_i - Y_j| + |U_i - U_j| + |V_i - V_j|$$

- Ở các bước đầu ($t = 1 \dots 6$), các biến thiên nhiễu kết cấu (sóng nước, mây loang, bề mặt đá) nhanh chóng được làm phẳng dần trong nội bộ từng vùng, trong khi **biên giữa đá tối và trời/nước sáng được giữ cực kỳ sắc nét** vì độ chênh $|\Delta Y| \gg r$ nên trọng số xuyên biên bằng đúng $0$.
- Đến khi hội tụ (`t = 65` cho `r = 18, λ = 15, L1`), toàn bộ 6,144 pixel co về **25 tâm cụm** trong không gian 5D (`top5 = [1253, 1005, 900, 626, 589]`). Khi tô màu lại mỗi pixel bằng giá trị $(Y_i^{(T)}, U_i^{(T)}, V_i^{(T)})$ đã hội tụ rồi chuyển ngược về `RGB`, ta thu được ảnh phân đoạn phẳng mịn.

![Stage 2 SUP iterative evolution](../figures/fig04b_stage2_sup_iterative_evolution.png)

---

### Giai đoạn 3 — Thực nghiệm Ablation: $(r, \lambda)$, $L_1$ vs $L_2$, và K-means (`fig04c`)

Bảng tổng hợp 5 lần chạy đã hội tụ (`converged = True` 100%) trên `96 × 64 = 6,144` pixel `[A]`:

| Cấu hình | Ảnh | Metric | `iters` | Hội tụ? | Số cụm `K` | Top-5 kích thước cụm (pixel) | Thời gian |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- | :---: |
| Paper literal (`r=5, λ=15`) | BSDS 143090 | `L1` | 18 | True | **847** | `[174, 146, 135, 109, 90]` | `0.40s` |
| Swapped (`r=15, λ=5`) | BSDS 143090 | `L1` | 16 | True | **57** | `[638, 525, 456, 446, 412]` | `2.54s` |
| Larger radius (`r=18, λ=15`) | BSDS 143090 | `L1` | 65 | True | **25** | `[1253, 1005, 900, 626, 589]` | `27.24s` |
| Euclidean (`r=18, λ=15`) | BSDS 143090 | `L2` | 21 | True | **8** | `[2792, 1218, 924, 869, 270]` | `49.51s` |
| Larger radius (`r=18, λ=15`) | BSDS 295087 | `L1` | 16 | True | **59** | `[631, 517, 488, 452, 442]` | `6.15s` |

![Stage 3 parameter ablation](../figures/fig04c_stage3_param_ablation_and_metric.png)

**Bốn phát hiện kỹ thuật quan trọng từ Ablation (`[A, C]`):**

1. **Tại sao cấu hình ghi nguyên văn `r = 5, λ = 15, L1` trên 8-bit YUV lại ra tới `K = 847` cụm nhỏ?**
   - Trên thang `8-bit YUV`, khoảng cách $L_1 \le 5$ là một cửa sổ **rất hẹp**: ngay cả trên vùng trời hoàn toàn đồng màu ($\Delta Y = \Delta U = \Delta V = 0$), hai pixel chỉ cần cách nhau $|x_i - x_j| + |y_i - y_j| > 15$ pixel là đã có $d_1 > 5$ và tách thành hai cụm không gian riêng biệt (`~12×12` pixel mỗi cụm, khớp `top5 = [174, 146, ...]`).
   - Có hai khả năng hợp lý giải thích việc Figure 4 trong bài báo ra các mảng lớn phẳng hơn với `r = 5, λ = 15` (`[C]`): (i) tác giả đã co nén thang giá trị `YUV` (thử nghiệm phụ ở `YUV/10` và `YUV/16` với `r=5, λ=15` trên `120×80` cho ra ngay `K = 37` và `K = 21` vùng lớn!), hoặc (ii) tác giả hoán đổi/nới bán kính $r$ hay chạy bước gộp hậu kỳ các cụm cùng màu. *(Tài liệu gốc không nêu rõ thang số của YUV nên không thể kết luận duy nhất một khả năng — ghi rõ cả hai giả thuyết.)*
2. **Hiệu ứng $L_1$ (`Manhattan`) vs $L_2$ (`Euclidean`) ở cùng `r = 18`:**
   - Trong $\mathbb{R}^5$, mọi vector thỏa $\|v\|_2 \le \|v\|_1 \le \sqrt{5}\,\|v\|_2 \approx 2.236\,\|v\|_2$. Do đó, ở cùng bán kính $r = 18$, quả cầu $L_2$ có thể tích lớn hơn rất nhiều so với khối bát diện $L_1 \implies$ `L2` gộp mạnh hơn xuống chỉ còn **`K = 8` vùng lớn** (tách cực gọn bầu trời, mặt nước, đảo đá và bóng phản chiếu — rất giống phong cách Figure 4!).
   - Bù lại, khoảng cách $L_1$ tính rẻ hơn (không cần căn bậc hai) và giữ ranh giới màu chặt hơn theo từng trục riêng lẻ.
3. **So sánh với `K-means (k=5)` trên cùng đặc trưng 5D:**
   - K-means buộc người dùng chọn trước $k$, và vì phân hoạch bằng **tế bào Voronoi tuyến tính** quanh 5 tâm cầu, nó có xu hướng cắt ngang bầu trời/mặt nước bằng các đường phân chia nhân tạo, trong khi SUP tự động bám theo mật độ màu–không gian để giữ đường viền tự nhiên của đảo đá và mây.
4. **Nút thắt hiệu năng thực tế:**
   - Trên ảnh BSDS gốc `481 × 321` ($N = 154,401$ pixel), ma trận khoảng cách đầy đủ $N \times N$ cần $2.38 \times 10^{10}$ phần tử ($\approx 190\text{ GB}$ RAM float64 — hoàn toàn bất khả thi). Dùng `cKDTree` thưa giúp bộ nhớ tỉ lệ với số láng giềng thực, nhưng khi $r$ lớn (như `r = 18, L2`), bậc trung bình trong 5D tăng nhanh khiến thời gian lên `49.5s` ngay cả ở độ phân giải `96 × 64`.

---

### Giai đoạn 4 — Bản đồ vùng cụm trên hai cảnh BSDS500 (`fig04d`)

Kiểm chứng chéo trên hai ảnh tự nhiên khác nhau (`bsds_143090`: đảo đá/hồ nước; `bsds_295087`: vòm đá đỏ/cây xanh/trời xanh) cho thấy cùng một cặp siêu tham số `(r=18, λ=15, L1)` thích nghi tự nhiên với độ phức tạp cảnh: cảnh mịn (`143090`) hội tụ về `K = 25` vùng, còn cảnh nhiều kết cấu đá & tán lá (`295087`) tự sinh ra `K = 59` vùng mà không cần chọn $k$ trước.

![Stage 4 cluster maps on two BSDS500 images](../figures/fig04d_stage4_cluster_regions_and_second_image.png)

---

## 2. Tổng kết Điểm mạnh, Hạn chế & Hướng Nghiên cứu (Section 6 & Đánh giá độc lập)

### Điểm mạnh đã xác nhận
1. **Không cần tâm khởi tạo (`no initial partition`) và không cần ấn định trước số cụm $k$:** Tránh hoàn toàn vấn đề `local minima` phụ thuộc khởi tạo của K-means (đã kiểm chứng trên Example 2: `0 / 1,600` lỗi trên 150 điểm tín hiệu).
2. **Đa tỉ lệ tự nhiên theo $r$:** Tham số $r$ có ý nghĩa trực quan rõ ràng ("mức độ khác biệt tối đa được phép nằm trong cùng một cụm") thay vì đoán số cụm $k$.
3. **Bất biến theo thứ tự dữ liệu (`order-invariant`) và hội tụ rất nhanh (siêu tuyến tính)** khi các điểm nằm trong cùng một lưu vực hút (`basin of attraction`).

### Hạn chế cốt lõi cần lưu ý khi nghiên cứu sâu hơn (`[A, C]`)
1. **Đánh đổi chọn $k$ sang chọn $(r, \lambda)$ và thang đo đặc trưng (`feature scaling`):** Thay vì chọn $k$, người dùng phải chọn bán kính $r$ phù hợp với mật độ và thang đo của dữ liệu. Dữ liệu có **mật độ không đồng đều** (một cụm đặc, một cụm thưa) rất khó chọn một giá trị $r$ toàn cục duy nhất.
2. **Độ phức tạp tính toán cao với dữ liệu lớn / nhiều chiều:** Tìm kiếm lân cận trong $\mathbb{R}^p$ chịu lời nguyền số chiều (`curse of dimensionality`): `cKDTree` hiệu quả ở $p \le 5$, nhưng suy giảm về $O(N^2)$ ở dữ liệu chiều cao (như biểu hiện gen hay nhúng ảnh sâu `deep embeddings`).
3. **Hấp thụ nhiễu vùng biên (`boundary noise absorption`):** Như phát hiện ở Example 2, các điểm nhiễu nằm gần biên cụm trong phạm vi bán kính $r$ vẫn bị kéo sáp nhập vào cụm chính (`~38%` nhiễu trong Example 2).
4. **Liên hệ lý thuyết với Blurring Mean-Shift (BMS):** Bản JSM 2007 chưa trích dẫn Cheng (1995) hay Carreira-Perpiñán (2006) — hai công trình đặt nền móng cho Blurring Mean-Shift với cùng công thức cập nhật đồng bộ; trong bản mở rộng `arXiv:1201.1979` / JSCS 2016, Chen & Shiu đã đối chiếu trực tiếp SUP với Mean-Shift/BMS và phân tích sâu hơn về tính tách nhiễu, cụm mất cân bằng (`unbalanced clusters`) và số lượng cụm lớn `[B]`.

---

## 3. Từ/cụm từ tiếng Anh quan trọng dễ bỏ sót khi đọc lướt (Section 5 & 6)

| Cụm từ gốc trong PDF | Nghĩa ngữ cảnh chính xác | Vai trò kỹ thuật trong bài báo |
| :--- | :--- | :--- |
| `luma component` / `chrominance components` | thành phần độ chói (`Y`) / các thành phần sắc độ (`U, V`) | Lý do chuyển ảnh từ `RGB` sang `YUV` trước khi phân cụm |
| `scale down both by a factor of 3` | chia giảm cả hai tọa độ $x, y$ đi 3 lần | Cân bằng phương sai không gian với phương sai màu `8-bit Y` |
| `sum of the difference in each dimension` | tổng trị tuyệt đối hiệu theo từng chiều ($L_1$ / `Manhattan distance`) | Đổi metric từ $L_2$ (Section 2–4) sang $L_1$ (Section 5) |
| `without the risk of trapping into local minima` | không có rủi ro bị kẹt vào cực tiểu cục bộ | Tuyên bố đóng góp chính của SUP so với K-means ở Section 6 |
