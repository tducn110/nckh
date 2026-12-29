# Nghiên cứu & Tái lập Toàn bộ: Self-Updating Process (SUP) Clustering

Thư mục nghiên cứu độc lập cho bài báo:

> **Ting-Li Chen & Shang-Ying Shiu (2007)**, *"A New Clustering Algorithm Based on Self-Updating Process"*, Institute of Statistical Science, Academia Sinica — JSM 2007 Proceedings (Statistical Computing Section, pp. 2034–2038). Bản mở rộng sau này: `arXiv:1201.1979` / *Journal of Statistical Computation and Simulation* (2016).

Thư mục này chứa toàn bộ mã nguồn mô-đun hóa từng phần của bài báo, kiểm chứng thực nghiệm, kiểm định hình học cho từng bước chứng minh toán học ở Section 4, pipeline phân đoạn ảnh từng giai đoạn ở Section 5, và bộ ghi chú nghiên cứu chi tiết bằng tiếng Việt.

---

## Cấu trúc thư mục

```text
sup_clustering/
├── README.md                                  Tài liệu định hướng & lệnh chạy toàn bộ
├── pyproject.toml                             Cấu hình môi trường Python (uv: numpy, scipy, matplotlib, pillow)
├── src/
│   ├── sup.py                                 Thuật toán cốt lõi SUP — Eq. (1) & Eq. (2), dense + exact sparse cKDTree (L2 & L1)
│   └── baselines.py                           K-means (Lloyd) + Tseng & Wong (2005) Single/Complete Linkage init + exact partition metric
├── scripts/
│   ├── 01_example1_multiscale_r.py            Section 3, Example 1 (Fig. 1): đa tỉ lệ theo r, sweep (r, λ), kiểm định 100 seeds
│   ├── 02_example2_noise_benchmark.py         Section 3, Example 2 (Fig. 2, Table 1): Monte Carlo benchmark & noise absorption audit
│   ├── 03_proof_convergence_viz.py            Section 4: kiểm chứng & trực quan hóa Lemma 1, Lemma 2 (+ phản ví dụ), C_2^(t), Theorem 1
│   ├── 04_section5_image_segmentation.py      Section 5: phân đoạn ảnh 4 giai đoạn trên BSDS500 (RGB->YUV, evolution, ablation, label map)
│   └── run_all.py                             Chạy lại toàn bộ các kiểm chứng và sinh lại tất cả hình ảnh
├── notes/
│   ├── 01_paper_overview_and_algorithm.md     Ghi chú Section 1–2: động lực, trực giác, công thức, tối ưu cKDTree & skim vocabulary
│   ├── 02_simulations_analysis.md             Ghi chú Section 3: đối chiếu Example 1–2, Table 1 và phân tích noise absorption
│   ├── 03_convergence_proof_breakdown.md      Ghi chú Section 4: giải từng bước chứng minh + 4 phản biện toán học & lỗi in ấn PDF
│   └── 04_image_segmentation_and_critique.md  Ghi chú Section 5–6: phân tích YUV/scale/L1 vs L2, điểm mạnh, hạn chế & hướng mở rộng
├── figures/                                   12 hình ảnh đầu ra đã kiểm tra trực quan (fig01a..fig04d)
└── data/                                      Ảnh BSDS500 gốc (143090, 295087) và 4 file JSON lưu số liệu kiểm chứng
```

---

## Thứ tự đọc & thực hành đề xuất

1. **Tổng quan & Công thức (Section 1–2):** đọc [01_paper_overview_and_algorithm.md](file:///home/pro/Documents/research/nckh/code/sup_clustering/notes/01_paper_overview_and_algorithm.md) và xem cài đặt lõi trong [sup.py](file:///home/pro/Documents/research/nckh/code/sup_clustering/src/sup.py).
2. **Mô phỏng & Benchmark (Section 3):** đọc [02_simulations_analysis.md](file:///home/pro/Documents/research/nckh/code/sup_clustering/notes/02_simulations_analysis.md) cùng [01_example1_multiscale_r.py](file:///home/pro/Documents/research/nckh/code/sup_clustering/scripts/01_example1_multiscale_r.py) và [02_example2_noise_benchmark.py](file:///home/pro/Documents/research/nckh/code/sup_clustering/scripts/02_example2_noise_benchmark.py).
3. **Chứng minh Hội tụ & Phản biện Toán học (Section 4):** đọc [03_convergence_proof_breakdown.md](file:///home/pro/Documents/research/nckh/code/sup_clustering/notes/03_convergence_proof_breakdown.md) cùng [03_proof_convergence_viz.py](file:///home/pro/Documents/research/nckh/code/sup_clustering/scripts/03_proof_convergence_viz.py).
4. **Phân đoạn ảnh & Đánh giá tổng hợp (Section 5–6):** đọc [04_image_segmentation_and_critique.md](file:///home/pro/Documents/research/nckh/code/sup_clustering/notes/04_image_segmentation_and_critique.md) cùng [04_section5_image_segmentation.py](file:///home/pro/Documents/research/nckh/code/sup_clustering/scripts/04_section5_image_segmentation.py).

---

## Cách chạy lại mã nguồn

Yêu cầu đã cài `uv` (môi trường `.venv` được tạo tự động từ `pyproject.toml`):

```bash
cd /home/pro/Documents/research/nckh/code/sup_clustering

# Chạy từng phần độc lập
uv run python3 src/sup.py
uv run python3 src/baselines.py
uv run python3 scripts/01_example1_multiscale_r.py
uv run python3 scripts/02_example2_noise_benchmark.py --runs 400
uv run python3 scripts/03_proof_convergence_viz.py
uv run python3 scripts/04_section5_image_segmentation.py

# Hoặc chạy toàn bộ một lượt
uv run python3 scripts/run_all.py
```

---

## Tóm tắt các phát hiện nghiên cứu nổi bật đã kiểm chứng

1. **Đa tỉ lệ trong Example 1:** Trên 100 random seeds, $r = 2.0$ đạt `100%` tách đúng 3 `macro-groups`, còn $r = 0.6$ đạt `91%` tách đúng 9 `subgroups` (9% còn lại tách thêm 1 điểm đuôi $> 3\sigma$ thành cụm đơn) và có tốc độ hội tụ siêu tuyến tính (5–7 bước).
2. **Kiểm toán Table 1 (Example 2):** SUP đạt `0 / 1,600` lỗi phân cụm trên 150 điểm tín hiệu ở cả 4 mức nhiễu (`+10, +50, +100, +150`), khớp `0, 0, 0, 0` của Table 1. Tuy nhiên, kiểm toán riêng điểm nhiễu cho thấy **37.1%–38.4% điểm nhiễu** nằm gần vùng biên $3 < \|x - \mu\| \le 4$ bị kéo gộp vào 3 cụm chính; do đó `0 mistakes` trong bài báo đo độ chính xác khôi phục 3 cụm tín hiệu, không phải loại nhiễu 100%.
3. **Phản biện chứng minh Section 4:**
   - **Lemma 1** được xác nhận bằng bất đẳng thức nửa không gian (`100%` các bước lồng nhau chặt, diện tích giảm đơn điệu `40.46 -> 20.37`).
   - **Lemma 2:** Stress test 10,000 cấu hình phát hiện **1 phản ví dụ chính xác** ngay trên Eq. (2) do bước nhảy gián đoạn tại $d = r$ làm pha loãng mẫu số trọng số (`x_jp_next = -0.24413 > x_j_next = -0.24512`), trong khi kernel trơn không cắt có `0 / 10,000` lần vượt mặt.
   - **Bước quy nạp $C_2^{(t)}$:** Tái lập thành công cấu hình mà $C_2^{(t)}$ **phình to +42.3%** (`4.94 -> 7.03` ở $t=1$) do lực kéo từ $\Omega_1$, sau đó tách hoàn toàn (`cross-influence = 0.0`) rồi co về 1 điểm.
   - **Theorem 1:** Chứng minh bằng thực nghiệm rằng kernel Gaussian dương chặt thỏa cả 3 điều kiện của Theorem 1 nhưng **sụp đổ toàn bộ dữ liệu thành 1 cụm duy nhất** (45 bước) — cho thấy `compact support` (ngưỡng cắt $r$) là điều kiện thực dụng thiết yếu để tạo ra nhiều cụm; còn vi phạm Điều kiện 2 ($f(0) = 0$) tạo chu kỳ 2 dao động mãi mãi không hội tụ.
4. **Phân đoạn ảnh Section 5:** Chia $(x, y)$ cho $3$ cân bằng chính xác độ lệch chuẩn không gian (`46.28`, `30.89`) với độ sáng 8-bit `Y` (`41.75`). Với `8-bit YUV`, tham số ghi trong bài (`r = 5, λ = 15, L1`) tạo phân đoạn siêu mịn dạng `tiles` (`K = 847`), còn nâng bán kính lên `r = 15–18` (hoặc đổi sang $L_2$) mới gộp thành các vùng phẳng lớn kiểu Figure 4.
