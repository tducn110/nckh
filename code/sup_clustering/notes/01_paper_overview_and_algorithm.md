# 01. Tổng quan bài báo & Thuật toán Self-Updating Process (SUP)

- **Bài báo gốc:** Ting-Li Chen & Shang-Ying Shiu, *"A New Clustering Algorithm Based on Self-Updating Process"*, Institute of Statistical Science, Academia Sinica (JSM 2007 Proceedings, Statistical Computing Section, pp. 2034–2038) `[A, B]`.
- **Bản mở rộng sau này của cùng tác giả:** *"On the strengths of the self-updating process clustering algorithm"*, `arXiv:1201.1979` (2012–2015), đăng trên *Journal of Statistical Computation and Simulation* (2016, Vol. 86, No. 5, pp. 1010–1031) `[B]`.
- **Liên hệ học thuật gần nhất:** Về mặt toán học, quy tắc cập nhật Eq. (1) của SUP là một trường hợp thuộc họ **Blurring Mean-Shift (BMS)** (Cheng, 1995; Carreira-Perpiñán, 2006) sử dụng `truncated exponential kernel` có `compact support` theo ngưỡng cắt $r$ `[B, C]`.
- **Code tương ứng:** [sup.py](file:///home/pro/Documents/research/nckh/code/sup_clustering/src/sup.py).

---

## 1. Động lực và vấn đề bài báo giải quyết (Abstract & Section 1)

Bài báo xuất phát từ hạn chế của hai họ thuật toán `clustering` phổ biến nhất:

1. **`Hierarchical clustering`** (phân cụm phân cấp, biểu diễn bằng `dendrogram`):
   - **Điểm yếu cốt lõi:** `irrevocable clustering assignments` — một quyết định gộp/tách sai ở bước sớm **không bao giờ sửa lại được** ở các bước sau `[A]`.
2. **Nhóm tối ưu hàm mục tiêu — tiêu biểu là `K-means`** (McQueen, 1967, dùng `square error criterion`) và **`Self-Organizing Maps (SOM)`**:
   - Phải chỉ định trước (`a priori`) số lượng cụm $k$.
   - Phải cung cấp một `initial partition` / tập giá trị khởi tạo (`initial values`) để bắt đầu quá trình lặp.
   - Rất dễ mắc kẹt vào **`local minima`** (hoặc `local maxima`) khi chọn khởi tạo kém `[A]`.

**Nguồn cảm hứng của SUP:** Xuất phát từ ý tưởng `iterative generated correlation matrices` (McQuitty, 1968) dùng trong `Generalized Association Plots` (Chen, 2002), sau đó chuyển thành quá trình tự cập nhật trực tiếp trên không gian mẫu (`sample space`) từ góc nhìn của chính các đối tượng (`subjects`) cần phân cụm `[A]`.

---

## 2. Trực giác và Công thức Toán học (Section 2)

### 2.1. Trực giác "Students on the playground"

Giả sử có nhiều học sinh đứng trên sân trường và giáo viên yêu cầu chia thành nhiều nhóm. Mỗi học sinh sẽ tự động di chuyển về phía những bạn đứng gần mình hơn (theo vị trí địa lý hoặc theo các `features` đặc trưng cho mối quan hệ). Nếu mọi người cùng đồng loạt di chuyển theo quy tắc này qua nhiều bước, toàn bộ học sinh sẽ tự hội tụ thành các nhóm riêng biệt mà không cần giáo viên chỉ định trước có bao nhiêu nhóm hay ai là nhóm trưởng `[A]`.

### 2.2. Định nghĩa thuật toán

Cho $N$ đối tượng (`subjects`), mỗi đối tượng có $P$ đặc trưng (`features` / `random variables`), biểu diễn thành $N$ điểm trong không gian $p$-chiều:
$$X_1^{(0)}, X_2^{(0)}, \dots, X_N^{(0)} \in \mathbb{R}^p$$

*(Lưu ý ký hiệu trong PDF: đoạn văn viết $N$ subjects và $P$ observations, nhưng bước 1 viết $\mathbb{R}^p$ chữ thường — cùng chỉ số chiều đặc trưng.)*

- **Bước 1 (Khởi tạo):** Đặt vị trí ban đầu của mỗi điểm chính là dữ liệu gốc $X_i^{(0)}$. Không cần chọn tâm khởi tạo (`no initial partition`).
- **Bước 2 (Cập nhật đồng bộ tại thời điểm $t + 1$ — Equation 1):**
  $$X_i^{(t+1)} = \frac{\sum_{j=1}^{N} f\big(X_i^{(t)}, X_j^{(t)}\big) \cdot X_j^{(t)}}{\sum_{j=1}^{N} f\big(X_i^{(t)}, X_j^{(t)}\big)}, \quad i = 1, \dots, N$$
- **Bước 3 (Điều kiện dừng):** Lặp lại Bước 2 cho đến khi mọi điểm đều hội tụ (`until every point converges`, trong thực thi số học là $\max_i \|X_i^{(t+1)} - X_i^{(t)}\| \le \varepsilon_{\text{tol}}$). Các điểm hội tụ về cùng một vị trí trong $\mathbb{R}^p$ thuộc cùng một cụm `[A]`.

### 2.3. Hàm đo độ gần `proximity measure` (Equation 2)

Bài báo đề xuất dùng hàm cắt ngắn mũ (`truncated exponential proximity kernel`):
$$f(u, v) = \begin{cases} \exp\!\left(-\dfrac{d}{\lambda}\right), & d \le r \\ 0, & d > r \end{cases}$$

Trong đó:
- $d$: khoảng cách giữa $u$ và $v$ — dùng **`Euclidean distance`** ($L_2$) trong Section 2–4, và đổi sang **`Manhattan distance`** ($L_1$, *"sum of the difference in each dimension"*) trong Section 5 (phân đoạn ảnh) `[A]`.
- $r > 0$ (**`cutoff radius`**): ngưỡng bán kính ảnh hưởng tối đa. Hai điểm xa hơn $r$ có trọng số tương tác đúng bằng $0$. **Vai trò chính:** kiểm soát mức độ khác biệt tối đa được phép nằm trong cùng một cụm $\implies$ gián tiếp quyết định số cụm $K$ `[A]`.
- $\lambda > 0$ (**`scale / decay parameter`**): kiểm soát tốc độ suy giảm trọng số bên trong quả cầu bán kính $r$.
  - Khi $\lambda$ nhỏ: điểm rất gần (đặc biệt chính nó với $f(u, u) = 1$) chiếm ưu thế áp đảo $\implies$ di chuyển thận trọng, chậm hơn.
  - Khi $\lambda \gg r$ (ví dụ $\lambda = 15, r = 5$ ở Section 5): $e^{-d/\lambda} \in [e^{-1/3}, 1] \approx [0.717, 1.0]$ $\implies$ mọi láng giềng trong bán kính $r$ có trọng số gần đồng đều nhau `[C]`.

---

## 3. Phân tích cấu trúc tính toán & Tối ưu trong Code

1. **Cập nhật đồng bộ (`synchronous update`):** Tất cả $X_i^{(t+1)}$ được tính từ trạng thái $X^{(t)}$ cùng một lúc (không ghi đè tuần tự từng điểm trong cùng bước $t$). Điều này đảm bảo tính bất biến theo thứ tự dữ liệu (`permutation invariant`) và là điều kiện cần cho chứng minh hội tụ ở Section 4 `[A, C]`.
2. **Độ phức tạp tính toán:**
   - **Cài đặt ma trận đầy đủ (naive dense):** Tính toàn bộ ma trận khoảng cách $N \times N$ mất $O(N^2 p)$ bộ nhớ và $O(T \cdot N^2 p)$ thời gian. Với $N \le 1200$ (như Example 1 & Example 2), vector hóa bằng `scipy.spatial.distance.cdist` chạy trong vài mili-giây `[A]`.
   - **Cài đặt thưa chính xác (`exact sparse cKDTree`):** Vì $f(u, v) = 0$ khi $d > r$ (`compact support`), ở [sup.py](file:///home/pro/Documents/research/nckh/code/sup_clustering/src/sup.py) ta dùng `scipy.spatial.cKDTree.query_pairs(r=r, p=p_norm)` rồi nhân ma trận thưa `W @ X / W.sum(axis=1)`. Cách này cho kết quả **trùng khớp tới sai số máy (`atol=1e-12`)** với cài đặt dense trên cả $L_2$ và $L_1$ (đã kiểm chứng bằng self-check, kể cả khi có điểm trùng nhau `d = 0`), nhưng giảm độ phức tạp xuống $O(T \cdot N \bar{k} p)$ để chạy mượt trên ảnh có hàng chục nghìn pixel `[A]`.
3. **Trích xuất nhãn cụm sau hội tụ (`extract_clusters`):** Trên máy tính dấu phẩy động, các điểm cùng cụm hội tụ cách nhau rất nhỏ (nhỏ hơn `merge_tol`), ta gom chúng thành cụm rời rạc bằng `connected_components` trên đồ thị lân cận bán kính `merge_tol` `[A]`.

---

## 4. Các từ/cụm từ tiếng Anh quan trọng dễ bỏ sót khi đọc lướt (Skim Vocabulary — Section 1 & 2)

| Cụm từ gốc trong PDF | Nghĩa ngữ cảnh chính xác | Vai trò kỹ thuật trong bài báo |
| :--- | :--- | :--- |
| `irrevocable clustering assignments` | phép gán cụm không thể thu hồi / không đảo ngược được | Hạn chế bản chất của `hierarchical clustering` mà tác giả muốn tránh |
| `a priori` | biết trước / ấn định trước khi chạy | Nhược điểm của `K-means` khi phải định trước số cụm $k$ |
| `trapping into local minima` | bị mắc kẹt vào cực tiểu cục bộ | Nguyên nhân trực tiếp đến từ việc chọn `initial partition` kém |
| `between-subject proximity` | độ gần giữa các đối tượng | Khái quát hóa: $f$ có thể dựa trên `Euclidean distance`, `Manhattan distance` hoặc `correlation` |
| `degree of influence` | mức độ ảnh hưởng lẫn nhau | Vai trò của cặp tham số $(r, \lambda)$ thay cho việc chọn trước số cụm $k$ |
| `weighted average` | trung bình có trọng số | Cấu trúc toán học của Eq. (1): tổng trọng số chuẩn hóa bằng $1$ $\implies$ nền tảng cho `convex combination` ở Lemma 1 |
