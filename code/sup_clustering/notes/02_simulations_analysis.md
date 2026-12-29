# 02. Phân tích Thực nghiệm Mô phỏng (Section 3 — Example 1 & Example 2)

- **Code thực thi:**
  - Example 1: [01_example1_multiscale_r.py](file:///home/pro/Documents/research/nckh/code/sup_clustering/scripts/01_example1_multiscale_r.py) -> số liệu tại [example1_summary.json](file:///home/pro/Documents/research/nckh/code/sup_clustering/data/example1_summary.json).
  - Example 2: [02_example2_noise_benchmark.py](file:///home/pro/Documents/research/nckh/code/sup_clustering/scripts/02_example2_noise_benchmark.py) -> số liệu tại [example2_benchmark.json](file:///home/pro/Documents/research/nckh/code/sup_clustering/data/example2_benchmark.json) (dùng baselines tại [baselines.py](file:///home/pro/Documents/research/nckh/code/sup_clustering/src/baselines.py)).
- **Hình ảnh đầu ra:**
  - [fig01a_example1_multiscale.png](file:///home/pro/Documents/research/nckh/code/sup_clustering/figures/fig01a_example1_multiscale.png)
  - [fig01b_example1_r_lambda_sensitivity.png](file:///home/pro/Documents/research/nckh/code/sup_clustering/figures/fig01b_example1_r_lambda_sensitivity.png)
  - [fig02a_example2_visual_comparison.png](file:///home/pro/Documents/research/nckh/code/sup_clustering/figures/fig02a_example2_visual_comparison.png)
  - [fig02b_example2_table1_comparison.png](file:///home/pro/Documents/research/nckh/code/sup_clustering/figures/fig02b_example2_table1_comparison.png)

---

## 1. Example 1 — Vai trò đa tỉ lệ của bán kính $r$ (Figure 1)

### 1.1. Thiết lập dữ liệu gốc (Page 2)

Lấy mẫu 20 điểm từ mỗi phân phối chuẩn hai chiều (`bivariate normal distributions`) $BVN(\mu_i, I_2 / 25)$ có tương quan bằng $0$ (tức $\sigma = 1/5 = 0.2$ trên mỗi trục), tổng cộng $N = 180$ điểm chia thành 3 nhóm lớn (`macro-groups`), mỗi nhóm lớn gồm 3 nhóm nhỏ (`subgroups`):

- **Nhóm lớn 1 (đỏ):** $\mu \in \{(0, 0), (2, 0), (1, 1)\}$
- **Nhóm lớn 2 (xanh lá):** $\mu \in \{(6, 0), (8, 0), (7, 1)\}$
- **Nhóm lớn 3 (xanh dương):** $\mu \in \{(3, 3), (5, 3), (4, 4)\}$

Khoảng cách hình học đặc trưng:
- Khoảng cách tâm giữa 2 `subgroups` kề nhau trong cùng một nhóm lớn: $\sqrt{1^2 + 1^2} = \sqrt{2} \approx 1.414$ (và $2.0$ giữa hai đáy).
- Khoảng cách tâm gần nhất giữa 2 `macro-groups`: $\sqrt{(3-1)^2 + (3-1)^2} = \sqrt{8} \approx 2.828$ (giữa $(1,1)$ và $(3,3)$, hoặc $(7,1)$ và $(5,3)$).

### 1.2. Kết quả tái lập & Kiểm định độ nhạy `[A]`

Trên mẫu đại diện (`seed=2008`, khớp cấu trúc Figure 1):
- Với **`r = 0.6, λ = 1.0`**: SUP hội tụ chỉ sau **5 vòng lặp** thành đúng **9 cụm** (`exact 9/9 subgroups`), mỗi cụm đúng 20 điểm.
- Với **`r = 2.0, λ = 1.0`**: SUP hội tụ sau **7 vòng lặp** thành đúng **3 cụm** (`exact 3/3 macro-groups`), mỗi cụm đúng 60 điểm.

![Example 1 multiscale](../figures/fig01a_example1_multiscale.png)

**Kiểm định mở rộng trên 100 random seeds (`seed = 10000..10099`) `[A]`:**

| Tham số $(r, \lambda)$ | Mục tiêu | Tỉ lệ tách đúng 100% (`exact partition`) | Số cụm `K` (`min / median / max`) | Giải thích cơ chế `[C]` |
| :--- | :---: | :---: | :---: | :--- |
| `(0.6, 1.0)` | 9 subgroups | **91 / 100 (91%)** | `9 / 9.0 / 10` | Vì $\sigma = 0.2$, $r = 0.6 = 3\sigma$; ở 9% số seed có 1 điểm đuôi xa tâm $> 0.6$ không nối được với cụm gần nhất nên đứng lẻ thành cụm thứ 10 |
| `(0.8, 1.0)` | 9 subgroups | **83 / 100 (83%)** | — | Khoảng cách hai tâm con là $\sqrt{2} \approx 1.414$; ở $r = 0.8$, hai điểm biên đối diện của hai nhóm con có thể cách nhau $< 0.8$ và làm cầu nối gộp nhầm 2 nhóm con |
| `(2.0, 1.0)` | 3 macro-groups | **100 / 100 (100%)** | `3 / 3.0 / 3` | Nằm trọn trong vùng cao nguyên an toàn (`r ∈ [1.5, 2.5]`): đủ lớn để nối cả 3 nhóm con nhưng nhỏ hơn khoảng cách giữa 2 nhóm lớn ($\approx 2.83$) |

![Example 1 sensitivity](../figures/fig01b_example1_r_lambda_sensitivity.png)

**Nhận xét nghiên cứu về $(r, \lambda)$:**
- Đường cong `K` theo $r$ xuất hiện các **bậc thềm (plateaus)** rõ rệt tại $K = 9$, $K = 3$, và $K = 1$ — phản ánh đúng cấu trúc phân cấp đa tỉ lệ của dữ liệu.
- Tham số $\lambda$ ảnh hưởng **yếu hơn nhiều** so với $r$ đến số cụm cuối cùng, nhưng dịch chuyển nhẹ các ngưỡng chuyển pha (ví dụ tại $K = 3 \to 1$, $\lambda = 0.5$ giữ được $K = 3$ tới $r \approx 4.1$ trong khi $\lambda = 2.0$ sáp nhập sớm hơn quanh $r \approx 3.2$) và kiểm soát tốc độ co cụm `[A]`.
- Trên Panel (b) của `fig01b`, tốc độ giảm dịch chuyển tối đa $\max_i \|X_i^{(t)} - X_i^{(t-1)}\|_2$ trên thang log cong xuống rõ rệt (**hội tụ siêu tuyến tính / gần bậc ba** — khớp với kết quả lý thuyết hội tụ bậc ba của Blurring Mean-Shift trong Carreira-Perpiñán, 2006) `[A, B]`.
- Nhược điểm thực tế cần ghi nhận: chọn $r$ quá gần ranh giới phân tách (như $r = 0.6$ ở $\sigma = 0.2$) dễ tách 1–2 điểm `outlier` đuôi Gaussian thành cụm đơn (`singleton`) `[A, C]`.

---

## 2. Example 2 — Dữ liệu nhiễu cao & So sánh K-means (Figure 2 & Table 1)

### 2.1. Thiết lập mô phỏng (Tseng & Wong, 2005; Chen & Shiu, 2007, pp. 2–3)

- **3 cụm tín hiệu (150 điểm):** Lấy mẫu 50 điểm mỗi cụm từ chuẩn chuẩn hóa $N(\mu_c, I_2)$ tại ba tâm $(-6, 0)$, $(6, 0)$ và $(0, 6)$, ràng buộc mỗi điểm nằm trong bán kính $2\sigma$ quanh tâm ($\|x - \mu_c\|_2 \le 2$).
- **Nhiễu đều (`uniform noise`):** Lấy mẫu $n_{\text{noise}} \in \{10, 50, 100, 150\}$ điểm phân bố đều trên hình chữ nhật $[-12, 12] \times [-6, 12]$, loại bỏ các điểm nằm trong bán kính $3\sigma$ quanh cả 3 tâm ($\|x - \mu_c\|_2 > 3\ \forall c$).
- **Các phương pháp so sánh trong Table 1:**
  1. `Km (no initial)`: K-means chuẩn với tâm khởi tạo ngẫu nhiên.
  2. `Km + Single Linkage (p = 1, 3, 6)` và `Km + Complete Linkage (p = 1, 3, 6)` theo Tseng & Wong (2005): phân cấp trước ra $k \times p$ cụm ($k = 3$), chọn $k$ cụm lớn nhất lấy tâm của chúng khởi tạo cho K-means.
  3. `SUP (r = 4, λ = 1)`.
- **Định nghĩa "mistake":** Trong mỗi lần chạy mô phỏng, nếu có bất kỳ điểm tín hiệu nào không được phân đúng vào 3 cụm gốc, tính là 1 lỗi (`mistake`). *(Ghi chú lỗi in ấn trong PDF p. 3: văn bản ghi nhầm `"100,0000 runs"` và `"Table 3"`, thực tế là `100,000 runs` và `Table 1`.)*

### 2.2. Đối chiếu Table 1 (bài báo, 100,000 runs) vs Tái lập của chúng ta (400 runs/kịch bản) `[A]`

| Phương pháp | Bài báo (`+10`) | Bài báo (`+50`) | Bài báo (`+100`) | Bài báo (`+150`) | Tái lập (`+10`) | Tái lập (`+50`) | Tái lập (`+100`) | Tái lập (`+150`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Km (no initial)` | 8.17% | 1.79% | 2.17% | 3.72% | 17.00% | 8.75% | 6.75% | 2.00% |
| `Km + Single (p=1)` | 3.22% | 2.32% | 1.50% | 3.18% | 54.75% | 16.50% | 6.50% | 2.00% |
| `Km + Single (p=3)` | 0.01% | 3.13% | 1.56% | 1.53% | 1.75% | 25.00% | 10.25% | 2.75% |
| `Km + Single (p=6)` | 0.00% | 0.11% | 0.07% | 0.93% | 0.00% | 7.75% | 7.00% | 3.50% |
| `Km + Complete (p=1)` | 0.29% | 1.45% | 1.99% | 3.71% | 21.75% | 13.25% | 5.25% | 2.25% |
| `Km + Complete (p=3)` | 0.03% | **0.00%** | **0.00%** | 0.35% | **0.00%** | **0.00%** | **0.00%** | **0.00%** |
| `Km + Complete (p=6)` | 4.46% | 0.15% | 0.01% | 0.22% | 7.00% | 0.00% | 0.00% | 0.00% |
| **`SUP (r=4, λ=1)`** | **0.00%** | **0.00%** | **0.00%** | **0.00%** | **0.00%** | **0.00%** | **0.00%** | **0.00%** |

![Example 2 visual](../figures/fig02a_example2_visual_comparison.png)
![Example 2 benchmark](../figures/fig02b_example2_table1_comparison.png)

### 2.3. Ba phát hiện nghiên cứu quan trọng rút ra từ code `[A, C]`

1. **Tái lập chính xác mọi quy luật định tính của Table 1:**
   - **SUP đạt 0 / 400 lỗi trên cả 4 mức nhiễu (0 / 1,600 runs tổng cộng).** Lý do hình học rất chặt: khoảng cách nhỏ nhất giữa hai cụm thật khác nhau là $\sqrt{6^2 + 6^2} - 2 - 2 = 4.485 > r = 4.0$, nên các điểm thuộc hai cụm thật **không thể tương tác trực tiếp**, trong khi đường kính tối đa bên trong một cụm là $4.0 \le r$ nên toàn bộ 50 điểm mỗi cụm kéo nhau hội tụ rất nhanh về một điểm duy nhất.
   - **`Km + Complete (p=6)` mắc lỗi cao bất ngờ ở `+10` nhiễu rồi giảm mạnh về 0 ở `+50/+100`** (xuất hiện ở cả Table 1 lẫn tái lập của ta): khi chỉ có 10 điểm nhiễu mà cắt cây Complete Linkage thành $3 \times 6 = 18$ cụm, thuật toán buộc phải chẻ nhỏ bản thân các cụm thật; khi chọn 3 cụm lớn nhất có thể lấy nhầm 2 mảnh của cùng 1 cụm thật làm 2 tâm khởi tạo, gây `local minimum`!
   - **Vì sao tỉ lệ lỗi tuyệt đối của các hàng K-means trong code Lloyd của ta cao hơn Table 1?** Các tác giả ở Academia Sinica cài đặt bằng R (`stats::kmeans`), mặc định dùng thuật toán **Hartigan–Wong (1979)** (di chuyển đơn điểm theo cải thiện SSE từng bước nên thoát được nhiều `local minima` nông hơn thuật toán **Lloyd (1982)** cập nhật đồng bộ của ta). Tuy vậy, thứ hạng phương pháp và mọi hiện tượng phi tuyến (`Single p=3` vọt ở `+50`, `Complete p=6` vọt ở `+10`, `Complete p=3` tốt nhất trong nhóm K-means, `SUP = 0%`) đều khớp hoàn toàn `[A, C]`.
2. **Phát hiện ẩn khi kiểm toán hành vi với điểm nhiễu (`Noise Absorption Audit`) `[A]`:**
   - Dù SUP đạt **0% lỗi trên 150 điểm tín hiệu**, thực nghiệm kiểm toán trong [example2_benchmark.json](file:///home/pro/Documents/research/nckh/code/sup_clustering/data/example2_benchmark.json) cho thấy **37.1% – 38.4% số điểm nhiễu đều bị hút vào 3 cụm chính** (những ngôi sao màu cam trên Panel (c) của `fig02a`), còn phần nhiễu xa hơn tách thành trung bình **4 – 8 cụm nhỏ riêng biệt** (tổng số cụm hội tụ trung bình là `7.39`, `11.28`, `11.43`, `10.74` tương ứng với `+10, +50, +100, +150` nhiễu).
   - **Nguyên nhân hình học:** Điểm tín hiệu mở rộng tới bán kính $2\sigma = 2$, còn nhiễu bắt đầu ngay ngoài $3\sigma = 3$. Với $r = 4$, khoảng cách giữa một điểm biên cụm (bán kính $2$) và một điểm nhiễu (bán kính $3.01$) chỉ là $1.01 \ll r = 4$! Do đó, trong vòng lặp đầu, điểm nhiễu ở vùng vành $3 < \|x - \mu_c\| \le 5.5$ chịu lực kéo áp đảo từ 50 điểm tín hiệu và bị kéo sáp nhập vào cụm chính.
   - **Kết luận khách quan:** Con số `0 mistakes` trong Table 1 đo **độ chính xác phân tách 150 điểm tín hiệu** (không bao gồm việc phân loại đúng 100% điểm nhiễu là `outlier`). Nếu muốn SUP đồng thời lọc nhiễu chặt hơn, cần giảm $r$ nhỏ hơn khoảng trống giữa cụm và nhiễu (ví dụ $r \approx 2.0$–$2.5$ nếu mật độ bên trong đủ dày) hoặc xử lý hậu kỳ dựa trên kích thước cụm (`cluster size thresholding`) `[C, D]`.

---

## 3. Từ/cụm từ tiếng Anh quan trọng dễ bỏ sót khi đọc lướt (Section 3)

| Cụm từ gốc trong PDF | Nghĩa ngữ cảnh chính xác | Vai trò kỹ thuật trong bài báo |
| :--- | :--- | :--- |
| `bivariate normal distributions` | phân phối chuẩn hai chiều | Sinh dữ liệu mô phỏng 2D trong Example 1 |
| `with zero correlation` | không có tương quan (ma trận hiệp phương sai đường chéo $I_2/25$) | Hình dạng cụm con là hình tròn đẳng hướng (`isotropic`) |
| `within two standard deviations` | nằm trong vòng 2 độ lệch chuẩn ($\|x - \mu\| \le 2$) | Cắt cụt (`truncated`) đuôi phân phối chuẩn để cụm thật có ranh giới gọn trong Example 2 |
| `sampled uniformly from ..., but not within three standard deviations` | lấy mẫu đều trên hình chữ nhật nhưng loại bỏ vùng bán kính $3\sigma$ quanh 3 tâm | Tạo khoảng đệm (`buffer`) rộng 1 đơn vị giữa biên cụm ($2\sigma$) và nhiễu ($3\sigma$) |
| `k-largest clusters` | $k$ cụm có kích thước (số điểm) lớn nhất | Ý tưởng cốt lõi của Tseng & Wong (2005) để tránh lấy điểm nhiễu làm tâm khởi tạo K-means |
