# 03. Bóc tách Từng phần Chứng minh Hội tụ & Phản biện Toán học (Section 4)

- **Code kiểm chứng & trực quan hóa từng phần chứng minh:** [03_proof_convergence_viz.py](file:///home/pro/Documents/research/nckh/code/sup_clustering/scripts/03_proof_convergence_viz.py)
- **Số liệu kiểm chứng đã lưu:** [proof_verification_summary.json](file:///home/pro/Documents/research/nckh/code/sup_clustering/data/proof_verification_summary.json)
- **4 hình ảnh chứng minh tính toán:**
  - [fig03a_lemma1_nested_convex_hulls.png](file:///home/pro/Documents/research/nckh/code/sup_clustering/figures/fig03a_lemma1_nested_convex_hulls.png)
  - [fig03b_lemma2_vertex_contradiction.png](file:///home/pro/Documents/research/nckh/code/sup_clustering/figures/fig03b_lemma2_vertex_contradiction.png)
  - [fig03c_peeloff_C2_expansion.png](file:///home/pro/Documents/research/nckh/code/sup_clustering/figures/fig03c_peeloff_C2_expansion.png)
  - [fig03d_theorem1_kernels_and_edgecases.png](file:///home/pro/Documents/research/nckh/code/sup_clustering/figures/fig03d_theorem1_kernels_and_edgecases.png)

---

## 1. Cấu trúc toàn bộ chứng minh trong Section 4 (Pages 3–4)

Mục tiêu của Section 4 là chứng minh rằng quá trình lặp đồng bộ Eq. (1) sẽ **hội tụ cho mọi điểm** $X_1^{(t)}, \dots, X_N^{(t)}$ khi $t \to \infty$. Bài báo đi theo chiến lược **bóc vỏ đa diện lồi (`polytope peel-off / induction`)** gồm 4 mắt xích:

```text
Definition 1 (Convex hull C(X))
       |
       v
Lemma 1: C_1^(0) >= C_1^(1) >= ... -> Limit polytope C_1 = intersection C_1^(t)
       |
       v
Lemma 2: Moi dinh v_{1,i} cua C_1 co it nhat mot diem X_j^(t) -> v_{1,i} (phan chung)
       |
       v
Induction (Peel-off): Bo tap Omega_1 da hoi tu -> xet C_2^(t) -> C_2 -> C_3 -> ... -> Theorem 1
```

---

## 2. Chi tiết từng phần chứng minh + Đối chiếu thực nghiệm từ Code

### Phần 4.1 — Definition 1 & Lemma 1: Dãy bao lồi lồng nhau giảm dần

- **Definition 1 (`convex hull`):** Bao lồi $C(X)$ của tập điểm $X$ trong không gian vector $\mathcal{V}$ là tập lồi nhỏ nhất chứa $X$.
- **Lemma 1:** Gọi $C_1^{(t)} = C(\{X_1^{(t)}, \dots, X_N^{(t)}\})$ là bao lồi ở bước $t$. Khi đó:
  $$C_1^{(0)} \supseteq C_1^{(1)} \supseteq \cdots \supseteq C_1^{(t)} \supseteq \cdots$$
- **Chứng minh (3 dòng cốt lõi):**
  1. Từ Eq. (1), đặt $w_{ij}^{(t)} = \dfrac{f(X_i^{(t)}, X_j^{(t)})}{\sum_{k=1}^N f(X_i^{(t)}, X_k^{(t)})}$. Vì $f \ge 0$ và $f(X_i^{(t)}, X_i^{(t)}) = 1 > 0$, nên mọi $w_{ij}^{(t)} \ge 0$ và $\sum_{j=1}^N w_{ij}^{(t)} = 1$.
  2. Do đó $X_i^{(t+1)} = \sum_{j=1}^N w_{ij}^{(t)} X_j^{(t)}$ là một **`convex combination`** (`weighted average`) của $\{X_1^{(t)}, \dots, X_N^{(t)}\} \implies X_i^{(t+1)} \in C_1^{(t)}$ với mọi $i$.
  3. Vì $C_1^{(t)}$ là tập lồi chứa mọi $X_i^{(t+1)}$, mà $C_1^{(t+1)}$ là tập lồi *nhỏ nhất* chứa chúng, suy ra $C_1^{(t)} \supseteq C_1^{(t+1)}$.
- **Giới hạn $C_1$:** Bao lồi của tập hữu hạn điểm trong $\mathbb{R}^p$ là một **`polytope`** (đa diện lồi). Dãy tập đóng, bị chặn, không rỗng, lồng nhau $C_1^{(t)}$ có giới hạn xác định duy nhất:
  $$C_1 \equiv \lim_{t \to \infty} C_1^{(t)} = \bigcap_{t=0}^{\infty} C_1^{(t)}$$

**Kiểm chứng tính toán (`part_4_1_lemma1`) `[A]`:**
- Chạy trên 3 cụm 2D tách biệt ($r = 2.4, \lambda = 1.2$), kiểm tra trực tiếp bằng bất đẳng thức nửa không gian (`half-space inequalities` $A^{(t)} x \le b^{(t)}$ của `scipy.spatial.ConvexHull`):
  - `all_steps_strictly_nested = True` ở mọi bước $t = 0 \dots 6$.
  - `area_monotone_nonincreasing = True`: diện tích $C_1^{(t)}$ giảm đơn điệu từ `40.4636` xuống giới hạn `20.3735` (tam giác $C_1$ không suy biến nối 3 tâm cụm hội tụ).

![Lemma 1 nested convex hulls](../figures/fig03a_lemma1_nested_convex_hulls.png)

---

### Phần 4.2 — Lemma 2: Chứng minh phản chứng tại đỉnh giới hạn $v_{1,i}$

- **Phát biểu Lemma 2 (Eq. 3):** Với mỗi đỉnh (`vertex`) $v_{1,i}$ của đa diện giới hạn $C_1$, tồn tại ít nhất một chỉ số $j \in \{1, \dots, N\}$ sao cho:
  $$\lim_{t \to \infty} X_j^{(t)} = v_{1,i}$$
- **Mạch chứng minh trong bài báo (Pages 3–4):**
  1. Vì $C_1 = \lim_{t\to\infty} C_1^{(t)}$, tồn tại dãy đỉnh $v_{1,i}^{(t)}$ của $C_1^{(t)}$ sao cho $\lim_{t\to\infty} v_{1,i}^{(t)} = v_{1,i}$.
  2. Mỗi đỉnh $v_{1,i}^{(t)}$ phải trùng với ít nhất một điểm $X_k^{(t)}$. Vì chỉ có hữu hạn $N$ điểm mà $t$ chạy tới vô hạn (nguyên lý Dirichlet / pigeonhole principle), tồn tại một chỉ số $j$ chiếm đỉnh vô hạn lần: $X_j^{(t_n)} = v_{1,i}^{(t_n)}$ với $t_n \to \infty \implies \lim_{n\to\infty} X_j^{(t_n)} = v_{1,i}$.
  3. Nếu từ một thời điểm hữu hạn trở đi $X_j^{(t)} = v_{1,i}^{(t)}$ luôn đúng thì xong. **Giả sử phản chứng** điều này không xảy ra: khi đó phải có điểm thứ hai $j' \ne j$ cũng chiếm đỉnh vô hạn lần ($X_{j'}^{(s_n)} = v_{1,i}^{(s_n)}$). Không mất tính tổng quát *(bản PDF gõ nhầm "Without loss of generosity")*, xét hai điểm luân phiên giữ đỉnh: với mọi $s > 0$ đủ lớn, tồn tại bước chuyển ngôi $t > s$ mà $X_j^{(t)} = v_{1,i}^{(t)}$ nhưng sang bước sau $X_{j'}^{(t+1)} = v_{1,i}^{(t+1)}$.
  4. **Lập luận hình học (Page 4):** Chọn $s$ đủ lớn sao cho $C_1^{(s)}$ nằm trong lân cận $\epsilon$ quanh $C_1$. Vì $X_{j'}^{(t+1)}$ phải lên vị trí đỉnh mới (nằm ngoài $C_1$, cách $v_{1,i}$ trong phạm vi $\epsilon$) và là `weighted average` của $X_k^{(t)}$, nên bản thân $X_{j'}^{(t)}$ cũng phải rất gần $v_{1,i}$ (trong phạm vi $\epsilon$).
  5. Khi $\epsilon$ đủ nhỏ, hình chiếu của mọi điểm khác $X_k^{(t)}$ ($k \ne j, j'$) lên vector hướng ra đỉnh $\overrightarrow{X_{j'}^{(t)} X_j^{(t)}}$ đều rơi vào **phía âm** $\implies$ mọi điểm khác đều **gần $X_{j'}^{(t)}$ hơn là gần $X_j^{(t)}$**:
     $$d\big(X_{j'}^{(t)}, X_k^{(t)}\big) < d\big(X_j^{(t)}, X_k^{(t)}\big) \implies f\big(X_j^{(t)}, X_k^{(t)}\big) < f\big(X_{j'}^{(t)}, X_k^{(t)}\big)$$
  6. Đồng thời vì $f(X_{j'}^{(t)}, X_j^{(t)}) < 1 = f(X_j^{(t)}, X_j^{(t)})$, lực tự giữ của mỗi điểm mạnh hơn lực kéo từ đối thủ, trong khi lực kéo vào lòng bao lồi từ các điểm khác lên $X_{j'}^{(t)}$ lại lớn hơn $\implies$ bài báo kết luận $X_{j'}^{(t+1)}$ **không thể vượt mặt** $X_j^{(t+1)}$ để thay thế làm đỉnh mới $\implies$ mâu thuẫn $\implies$ $v_{1,i}^{(t)} = X_j^{(t)}$ cố định cho mọi $t$ đủ lớn $\implies \lim_{t\to\infty} X_j^{(t)} = v_{1,i}$.

**Kiểm chứng tính toán (`part_4_2_lemma2`) `[A]`:**
- Trên cấu hình chuẩn ở Panel (a)–(b) của `fig03b`: mọi hình chiếu của $X_k^{(t)}$ lên $\overrightarrow{X_{j'}^{(t)} X_j^{(t)}}$ đều âm (`True`), mọi $f(X_j^{(t)}, X_k^{(t)}) < f(X_{j'}^{(t)}, X_k^{(t)})$ (`True`), và sau bước cập nhật tọa độ hướng ra ngoài của $X_j^{(t+1)}$ (`-0.32828`) vẫn lớn hơn $X_{j'}^{(t+1)}$ (`-0.35091`), tức $X_{j'}^{(t+1)}$ không vượt mặt được.
- **Tuy nhiên**, stress test 10,000 cấu hình ngẫu nhiên đã phát hiện **1 phản ví dụ chính xác** ngay trên Eq. (2) — xem chi tiết ở **Mục 3 (Phản biện Toán học)** bên dưới!

![Lemma 2 contradiction geometry](../figures/fig03b_lemma2_vertex_contradiction.png)

---

### Phần 4.3 — Bước quy nạp bóc vỏ ($\Omega_1$ và $C_2^{(t)}$): Hiện tượng $C_2^{(t)}$ phình to tạm thời!

- Gọi $\Omega_1$ là tập các điểm hội tụ về các đỉnh của $C_1$. Xét tập các điểm còn lại $\{X_i^{(t)}\}_{i \notin \Omega_1}$ và bao lồi $C_2^{(t)}$ của chúng.
- **Nhận xét tinh tế của bài báo (Page 4, cột phải):** Khác với Lemma 1, ta **KHÔNG có** tính chất lồng nhau $C_2^{(t)} \supseteq C_2^{(t+1)}$! Nguyên nhân: các điểm thuộc $\Omega_1$ (nằm bên ngoài $C_2^{(t)}$) có thể kéo một số điểm thuộc $C_2^{(t)}$ ra **ngoài bao lồi hiện tại**, khiến thể tích/diện tích $C_2^{(t)}$ thực sự tăng lên tạm thời.
- Tuy vậy, bài báo lập luận: vì mọi điểm trong $\Omega_1$ đều hội tụ về các đỉnh của $C_1$, ảnh hưởng của chúng lên các điểm không thuộc $\Omega_1$ sẽ giảm về $0$. Khi đó đặt $C_2 \equiv \lim_{t\to\infty} C_2^{(t)}$, lặp lại lập luận của Lemma 2 cho $C_2, C_3, C_4, \dots$ cho đến khi toàn bộ $N$ điểm đều hội tụ.

**Kiểm chứng tính toán (`part_4_3_peeloff_C2`) `[A]`:**
- Ta xây dựng cấu hình tường minh gồm 87 điểm thuộc $\Omega_1$ (3 cụm đỉnh ngoài kèm 5 điểm cầu gần ranh giới $r = 1.6$) và 9 điểm lõi không thuộc $\Omega_1$ tạo thành $C_2^{(t)}$:
  - Ở $t = 0 \to 1$: 5 điểm cầu của $\Omega_1$ kéo 3 đỉnh của $C_2^{(0)}$ **ra phía ngoài**, làm diện tích $C_2^{(t)}$ **phình to +42.3%** từ `4.9396` lên `7.0273` (`c2_area_expanded_verified = True`) — xác nhận trực tiếp khẳng định $C_2^{(t)} \not\supseteq C_2^{(t+1)}$ của bài báo!
  - Đồng thời, ngay tại $t = 1$, các điểm cầu bị kéo nhanh về 3 cụm chính của $\Omega_1$, khiến khoảng cách từ $\Omega_1$ đến $C_2^{(t)}$ vượt quá $r = 1.6 \implies$ lực tương tác chéo $\max_{a \in \Omega_1, b \notin \Omega_1} f(X_a^{(t)}, X_b^{(t)})$ rơi về đúng **`0.0`** từ $t = 1$ trở đi (`first_zero_cross_influence_iter = 1`).
  - Kể từ $t \ge 1$, $C_2^{(t)}$ tách hoàn toàn khỏi $\Omega_1$, trở thành dãy lồng nhau giảm đơn điệu về `0.0` (1 cụm lõi tại gốc tọa độ, tổng cộng 4 cụm).

![Peel-off step C2 expansion](../figures/fig03c_peeloff_C2_expansion.png)

---

### Phần 4.4 — Theorem 1 & Kiểm định từng điều kiện bằng phản ví dụ

**Theorem 1 (Page 4):** Thuật toán phân cụm SUP hội tụ nếu hàm $f$ trong Eq. (1) thỏa 3 điều kiện:
1. $f(u, v)$ chỉ phụ thuộc vào khoảng cách $\|u - v\|$.
2. $0 \le f(u, v) \le 1$, và $f(u, v) = 1 \iff u = v$.
3. $f(u, v)$ giảm (`decreasing`) theo $\|u - v\|$.

**Kiểm chứng tính toán 4 kịch bản (`part_4_4_theorem1`, `fig03d`) `[A]`:**

| Kịch bản kernel $f(d)$ | Thỏa Theorem 1? | Hội tụ? | Số cụm $K$ (vòng lặp) | Ý nghĩa lý thuyết |
| :--- | :---: | :---: | :---: | :--- |
| (a) Paper Eq. (2): $e^{-d/\lambda}\mathbf{1}_{d \le r}$ | Có (cắt cụt tại $r$) | **Có** | **3 cụm** (`5 iters`) | Vừa hội tụ, vừa tách đúng 3 cụm nhờ `compact support` |
| (b) Gaussian dương chặt: $e^{-d^2/2} > 0\ \forall d$ | **Có (cả 3 đk)** | **Có** | **1 cụm duy nhất!** (`45 iters`) | **Cảnh báo lớn:** Theorem 1 chỉ chứng minh *hội tụ*, KHÔNG chống *sụp đổ toàn cục về 1 điểm* (`Blurring Mean-Shift collapse`)! |
| (c) Tự trọng số bằng 0: $f(0) = 0$ (vi phạm Đk. 2) | **Không** | **KHÔNG** | Dao động vô hạn (`disp = 2.0`) | Với 2 điểm $(-1,0), (+1,0)$, hai điểm đổi chỗ cho nhau mãi mãi (chu kỳ 2) $\implies$ Đk. 2 là tất yếu |
| (d) Kernel tăng theo $d$ (vi phạm Đk. 3) | **Không** | Có (sụp đổ) | **1 cụm** (`11 iters`) | Điểm xa nhất kéo mạnh nhất $\implies$ mất hoàn toàn cấu trúc cục bộ |

![Theorem 1 conditions and counterexamples](../figures/fig03d_theorem1_kernels_and_edgecases.png)

---

## 3. Phản biện Toán học Chuyên sâu (Critical Mathematical Audit của bản JSM 2007)

Đây là những điểm quan trọng nhất khi đọc bài báo dưới góc độ nghiên cứu nghiêm túc — phân biệt rõ **lỗi in ấn nhỏ** và **lỗ hổng thực chất trong chứng minh Section 4**:

### 3.1. Lỗi in ấn / ký hiệu trong bản PDF gốc (`[A]`)

1. **Page 3 (Section 3):** Gõ `"100,0000 runs"` (dư 1 số 0) và dẫn chiếu `"Table 3"` dù trong bài chỉ có **Table 1**.
2. **Page 3 (Lemma 2):** Gõ `"Without loss of generosity"` (đúng phải là `Without loss of generality`).
3. **Page 4 (Công thức $X_j^{(t+1)}$ ở cột trái):** Mẫu số gõ nhầm chỉ số tổng $\sum_{j=1}^N f(X_j^{(t)}, X_k^{(t)})$ thay vì $\sum_{k=1}^N f(X_j^{(t)}, X_k^{(t)})$.
4. **Page 4–5 (Section 5 & 6):** Gõ `"Dtaset"`, `"subects"`, `"currect"`, `"untill"`, `"6. Conlusion"`, và chú thích **Figure 4** bị lặp lại nguyên văn `"Figure 4: test image"` giống Figure 3 thay vì `"segmented image"`.

### 3.2. Bốn điểm chưa chặt (Mathematical Gaps) trong chứng minh Section 4 (`[A, C]`)

1. **Lỗ hổng 1 — Phản ví dụ thực nghiệm cho bước 1-step của Lemma 2 (do điểm gián đoạn tại $d = r$ và hiệu ứng pha loãng mẫu số):**
   - Trong chứng minh Lemma 2 (Page 4), bài báo suy ra từ $f(X_j^{(t)}, X_k^{(t)}) < f(X_{j'}^{(t)}, X_k^{(t)})\ \forall k \ne j, j'$ rằng lực kéo vào bao lồi lên $X_{j'}^{(t)}$ lớn hơn nên $X_{j'}^{(t+1)}$ *không thể* vượt $X_j^{(t+1)}$.
   - **Phản biện:** Trong công thức Eq. (1), trọng số thực tế là **tỉ số đã chuẩn hóa** $w_{j',k} = f(X_{j'}, X_k) / \sum_m f(X_{j'}, X_m)$ — mẫu số của $X_{j'}$ **lớn hơn** mẫu số của $X_j$.
   - **Phản ví dụ đã kiểm chứng bằng code** (`scripts/03_proof_convergence_viz.py`, 10,000 lần thử ngẫu nhiên với mọi $X_k$ đều có hình chiếu âm chặt lên $\overrightarrow{X_{j'}X_j}$, $r = 1.5, \lambda = 0.8$):
     - Với `delta = 0.03979` ($X_{j'} = (0,0)$, $X_j = (0.03979, 0)$), điểm `k=0` tại `(-0.071, 1.497)` nằm **vắt ngang biên cắt $r = 1.5$**: $d(X_j, X_0) = 1.501 > 1.5 \implies f = 0$, trong khi $d(X_{j'}, X_0) = 1.498 \le 1.5 \implies f = e^{-1.498/0.8} \approx 0.154$.
     - Trọng số nhảy bậc tại điểm gần $x = -0.071$ (kém âm hơn trung bình các điểm sâu hơn) làm **pha loãng** (Simpson's-paradox dilution) trọng số tương đối của các điểm sâu hơn trong mẫu số của $X_{j'}$. Kết quả sau 1 bước:
       $$x_{j'}^{(t+1)} = -0.24413 \;>\; x_j^{(t+1)} = -0.24512 \quad (\Delta = +0.000992 > 0)$$
     - Tức $X_{j'}^{(t+1)}$ **THỰC SỰ VƯỢT MẶT** $X_j^{(t+1)}$ dù mọi giả thiết hình học (mọi hình chiếu âm, $f(X_j, X_k) \le f(X_{j'}, X_k)$) đều thỏa!
     - Trong khi đó, trên cùng 10,000 phép thử với kernel trơn **không cắt gián đoạn** ($f(d) = e^{-d/0.8}, r = \infty$), số lần vượt mặt là **`0 / 10,000`**. Điều này cho thấy chứng minh Lemma 2 cần xử lý kỹ tính gián đoạn tại $d = r$ (hoặc bổ sung giả thiết hàm $f$ liên tục / tách khoảng cách không nằm đúng trên mặt cầu bán kính $r$).
2. **Lỗ hổng 2 — Tại sao ảnh hưởng từ $\Omega_1$ lên các điểm ngoài $\Omega_1$ triệt tiêu về $0$?**
   - Bản PDF chỉ viết 1 câu ngắn: *"since all subjects in $\Omega_1$ converge eventually, their effects to subjects not in $\Omega_1$ go down to zero."* Câu này bị **nhảy cóc logic**: một điểm $X_a^{(t)} \to v_{1,i}$ hội tụ **không tự động** kéo theo $f(X_a^{(t)}, X_b^{(t)}) \to 0$!
   - **Bổ sung chứng minh đầy đủ (`[C]`):** Vì $v_{1,i}$ là một **đỉnh (`extreme point`)** của bao lồi giới hạn $C_1$, tồn tại siêu phẳng tựa (`supporting hyperplane`) tách chặt $v_{1,i}$ với mọi điểm không hội tụ về $v_{1,i}$. Nếu vẫn còn điểm $X_b^{(t)} \notin \Omega_1$ thỏa $\limsup f(X_a^{(t)}, X_b^{(t)}) > 0$, lực kéo từ $X_b^{(t)}$ sẽ kéo $X_a^{(t)}$ đi vào lòng $C_1$ với độ lớn khác $0$ vô hạn lần $\implies$ mâu thuẫn với $X_a^{(t)} \to v_{1,i}$!
   - **Hệ quả quan trọng:** Với kernel dương chặt $f(d) > 0\ \forall d$ (như Gaussian), điều kiện $\lim f(X_a^{(t)}, X_b^{(t)}) = 0$ là **bất khả thi** trên tập bị chặn $C_1^{(0)}$, nên buộc mọi điểm phải hội tụ về **cùng 1 đỉnh duy nhất** ($C_1$ suy biến thành 1 điểm, $\Omega_1 = \{1,\dots,N\}$, $C_2 = \emptyset$ — khớp 100% với Panel (b) của `fig03d`!). Chỉ khi $f$ có **`compact support`** ($f(d) = 0$ khi $d > r$) thì $\Omega_1$ mới có thể tách rời hoàn toàn khỏi phần còn lại ở khoảng cách $> r$ để sinh ra nhiều cụm!
3. **Lỗ hổng 3 — Sự tồn tại của giới hạn $C_2 \equiv \lim_{t\to\infty} C_2^{(t)}$:**
   - Vì $C_2^{(t)}$ **không lồng nhau** ($C_2^{(t)} \not\supseteq C_2^{(t+1)}$ như đã chứng minh ở `fig03c`), ta không thể định nghĩa ngay $C_2 = \bigcap C_2^{(t)}$. Cần chứng minh trước rằng với `compact support` (hoặc sau thời điểm hữu hạn $T_1$ khi khoảng cách giữa $\Omega_1$ và phần còn lại vượt hẳn $r$), mọi ảnh hưởng chéo bằng $0$ đồng nhất $\implies$ kể từ $t \ge T_1$, $C_2^{(t)}$ mới trở thành dãy lồng nhau giảm dần và lúc đó Lemma 1 & Lemma 2 mới áp dụng được chặt chẽ!
4. **Lỗ hổng 4 — Chưa chứng minh $C_1 = \bigcap_{t=0}^\infty C_1^{(t)}$ vẫn là một polytope có hữu hạn đỉnh:**
   - Trong $\mathbb{R}^p$ ($p \ge 2$), giao vô hạn của một dãy đa diện lồi tổng quát có thể tạo ra tập lồi trơn (ví dụ hình tròn có vô hạn `extreme points`). Ở đây $C_1$ vẫn là `polytope` vì mỗi $C_1^{(t)}$ có tối đa $N$ đỉnh (hữu hạn cố định), nên tập các điểm giới hạn của các đỉnh $C_1^{(t)}$ có tối đa $N$ phần tử $\implies$ mọi điểm cực biên của $C_1$ đều nằm trong tập hữu hạn $\le N$ điểm này (`[C]`).

---

## 4. Từ/cụm từ tiếng Anh quan trọng dễ bỏ sót khi đọc lướt (Section 4)

| Cụm từ gốc trong PDF | Nghĩa ngữ cảnh chính xác | Vai trò kỹ thuật trong chứng minh |
| :--- | :--- | :--- |
| `minimal convex set containing X` | tập lồi nhỏ nhất chứa $X$ | Định nghĩa chuẩn của `convex hull` $C(X)$ |
| `polytope` | đa diện lồi (tổng quát hóa của đa giác 2D, khối đa diện 3D lên $\mathbb{R}^p$) | Bao lồi của tập hữu hạn điểm trong $\mathbb{R}^p$ luôn có các đỉnh (`vertices`) |
| `for infinite many t` | với vô hạn chỉ số thời gian $t$ | Bước dùng nguyên lý Dirichlet để chọn ra điểm $X_j^{(t)}$ xuất hiện tại đỉnh vô hạn lần |
| `all the projections ... fall into the negative side` | mọi hình chiếu vuông góc lên vector $\overrightarrow{X_{j'}X_j}$ đều rơi về phía âm | Điều kiện hình học chứng tỏ mọi điểm khác đều gần $X_{j'}^{(t)}$ hơn $X_j^{(t)}$ |
| `contradicts to the assumption` | mâu thuẫn với giả thiết phản chứng | Chốt bước chứng minh phản chứng của Lemma 2 |
| `decreasing with respect to \|\|u - v\|\|` | giảm theo khoảng cách $\|u - v\|$ | Điều kiện 3 của Theorem 1 đảm bảo điểm gần luôn kéo mạnh hơn điểm xa |
