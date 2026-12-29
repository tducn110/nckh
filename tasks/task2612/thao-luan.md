# Cách tìm Research Gap bài bản trong nghiên cứu khoa học

**26/12/2026 · Bản ghi nội dung đã bàn, biên tập theo 17 mục.** Số liệu X1 × X2 và đánh giá dưới đây do người dùng cung cấp. Nhận xét sau khi đọc lại được lưu riêng ở [review.md](review.md). Lịch, phân công, ngưỡng và mức ưu tiên trong bản này đều là đề xuất.

Đọc lịch sử thuật toán, phân tích từng giai đoạn của pipeline và thử kết hợp X1 với X2 giúp tìm ý tưởng. Phần khó hơn là chứng minh **vì sao vấn đề vẫn tồn tại, vì sao đáng giải quyết và vì sao bằng chứng trước đây chưa trả lời thỏa đáng**.

## I. Bản chất của Research Gap

Theo khung [Robinson và cộng sự](https://www.ncbi.nlm.nih.gov/sites/books/NBK62473/), bắt đầu từ câu hỏi cụ thể. Đặt cạnh nhau *what we know*, *what we need to know* và phần bằng chứng còn thiếu. Trong CS, hỏi đã giải quyết gì, ở điều kiện nào, khi điều kiện thay đổi còn hoạt động không, còn gì chưa giải thích được.

| Phát biểu | Vai trò |
|---|---|
| CNN phân loại được ảnh | Kiến thức đã có |
| CNN cần tài nguyên tính toán | Hạn chế kỹ thuật |
| Giảm chiều có thể giảm chi phí | Ý tưởng |
| Chưa rõ mức giảm chiều ảnh hưởng từng lớp ra sao | Candidate gap |
| Cơ chế xác định số chiều theo dữ liệu | Proposed solution |
| Kiểm chứng chi phí giảm, chất lượng duy trì | Contribution nếu có bằng chứng |

```mermaid
flowchart TD
 A[Research Domain] --> B[Research Problem] --> C[Literature Review] --> D[Research Gap]
 D --> E[Research Question] --> F[Hypothesis] --> G[Methodology] --> H[Experiments] --> I[Contribution]
 H -->|Bằng chứng bác bỏ| D
```

| Thành phần | Ví dụ xuyên suốt |
|---|---|
| Domain | Supervised Image Classification |
| Problem | k-NN lưu nhiều feature vector |
| Literature Review | PCA, prototype selection, ProtoNN |
| Gap | Thiếu bằng chứng về điều kiện giảm mẫu và chiều đáng với chi phí xác minh |
| Research Question | Khi nào nên giảm cả hai thay vì chỉ giảm chiều? |
| Hypothesis | Dư thừa và cấu trúc lân cận tác động tới lợi ích giảm mẫu |
| Method | Phân tích cấu trúc và xây quy tắc lựa chọn |
| Experiment | Đối chứng dưới cùng ngân sách |
| Contribution | Xác định điều kiện áp dụng hoặc quy tắc lựa chọn đã kiểm chứng |

Giải thích hiện tượng, tìm giới hạn hoặc bác bỏ một giả định đều có thể đóng góp khoa học.

## II. Tám hướng tìm gap

[AHRQ](https://effectivehealthcare.ahrq.gov/sites/default/files/pdf/research-gaps_research.pdf#page=6) nêu bốn lý do thiếu bằng chứng gồm insufficient/imprecise, biased, inconsistent và not the right information. Tám hướng và ưu tiên dưới đây là cách nhóm đề xuất vận dụng.

| Hướng | Câu hỏi và ví dụ | Ưu tiên ban đầu |
|---|---|---|
| Knowledge | Vì sao một số lớp suy giảm mạnh khi giảm chiều? | Cao, đào sâu nguyên nhân |
| Theoretical | Điều kiện nào bảo toàn quyết định sau biến đổi? | Dài hạn, đi từ thực nghiệm tới toán |
| Methodological | PCA có bỏ mất tín hiệu phân lớp khi ưu tiên variance? | Cao, có thể phát triển thuật toán |
| Empirical | Kết quả trên dữ liệu đơn giản có lặp lại ở dữ liệu khó? | Cao, đối chứng được |
| Evidence | Hai kết luận trái chiều có cùng điều kiện đo? | Tùy khả năng so sánh |
| Evaluation | Accuracy và FLOPs có bỏ sót latency, recall mỗi lớp? | Rất cao, kiểm lại kết luận |
| Practical | Vì sao model nhẹ vẫn chạy chậm trên thiết bị? | Cao, phù hợp thế mạnh hệ thống |
| Integration | Giảm chiều tác động đến chọn prototype ra sao? | Rất cao, xuyên pipeline |

## III. Quy trình tám giai đoạn và bước 1 xác định phạm vi

```mermaid
flowchart TD
 A[01 Phạm vi] --> B[02 Bản đồ kiến thức] --> C[03 Literature] --> D[04 Bằng chứng]
 D --> E[05 Hạn chế và nguyên nhân] --> F[06 Candidate gap] --> G[07 Tìm phản chứng]
 G -->|Đã giải quyết| B
 G -->|Còn thiếu| H[08 Thiết kế kiểm chứng] --> I{Có giá trị?}
 I -->|Có| J[Chốt Research Question]
 I -->|Chưa đủ| E
```

L0 AI → L1 Machine Learning → L2 Computer Vision → L3 Image Classification → L4 Supervised Image Classification → L5 Feature Representation và Classification → L6 Dimensionality Reduction và Prototype Selection → L7 Resource-constrained Classification → L8 tối thiểu dung lượng dưới ràng buộc recall từng lớp. Khảo sát ban đầu L3–L6, kiểm gap ở L7–L8 hoặc nhánh tương đương.

| Trường | Cần chốt |
|---|---|
| Input / Output | RGB hay grayscale, kích thước, chất lượng, một hay nhiều nhãn |
| Data distribution | Cân bằng, mất cân bằng, nhiễu, khác miền |
| Available information | Nhãn, feature và training data sẵn có |
| Objective / constraint | Accuracy, latency, memory, nhãn, ngưỡng chất lượng, ngân sách |
| Environment / baseline | CPU, GPU, Android, edge và phương án đối chứng đang dùng |

## IV. Bước 2 lập bản đồ hệ thống

Áp dụng ý tưởng [systematic mapping của Petersen et al., 2015](https://www.sciencedirect.com/science/article/pii/S0950584915000646) để cấu trúc lĩnh vực. Systematic review tổng hợp bằng chứng cho câu hỏi hẹp hơn.

```mermaid
flowchart TD
 A[Image Dataset] --> B[Data Analysis] --> C[Preprocessing] --> D[Feature Extraction] --> E[Feature Selection hoặc Reduction] --> F[Sample Selection] --> G[Classification] --> H[Decision] --> I[Evaluation] --> J[Deployment]
 I -.-> D
 I -.-> E
 I -.-> G
```

Mô hình end-to-end có thể học chung nhiều bước hoặc đổi thứ tự.

| Stage | Phương pháp | Vấn đề |
|---|---|---|
| Dataset | Sampling, data augmentation | Dư thừa, thiếu lớp, sai nhãn |
| Preprocessing | Resize, normalize, denoise | Mất tín hiệu |
| Feature Extraction | HOG, LBP, CNN, ViT | Chi phí và khả năng biểu diễn |
| Feature Selection | Mutual Information, RFE | Bỏ sót tương tác |
| Dimensionality Reduction | PCA, LDA, Autoencoder | Mất tín hiệu phân lớp |
| Sample Selection | Random, prototype, coreset | Mất điểm gần decision boundary |
| Classification | k-NN, SVM, MLP | Chi phí và giả định |
| Decision | Argmax, threshold, rejection | Độ tin cậy |
| Evaluation | Accuracy, F1, recall | Lỗi từng nhóm bị che |
| Deployment | Quantization, pruning | Chênh chi phí lý thuyết và thực |

Mỗi stage ghi tám mục gồm input, output, phép biến đổi, objective, assumption, thông tin giữ và bỏ, tài nguyên, **ảnh hưởng lên stage sau**.

Với $X\in\mathbb R^{n\times d}$, PCA cho $Z=(X-\mu)W_k$, $W_k\in\mathbb R^{d\times k}$, $k<d$. PCA tối đa variance giữ lại. k-NN dùng khoảng cách và thứ tự hàng xóm. Chiều variance nhỏ có thể tách lớp. Giữ 95% variance có giữ chất lượng phân loại tương ứng? Bao nhiêu hàng xóm đổi? Bao nhiêu quyết định đổi? Điểm nào rủi ro cao? Mọi ảnh cần cùng số chiều? Có thể chọn số chiều theo độ ổn định quyết định? Rà prior art trước khi kết luận.

## V. Bước 3 tìm literature

Đọc foundational để hiểu toán, survey/review để nắm lĩnh vực, state-of-the-art để biết năng lực, comparative/benchmark để biết điều kiện thắng, failure analysis và negative results để biết giới hạn.

Các truy vấn dự kiến trong thảo luận, tách khỏi [log đã chạy](search.md).

```text
1. Tổng quan
image classification feature extraction survey
dimensionality reduction classification survey
prototype selection nearest neighbor survey
efficient image classification review
2. Cơ chế
dimensionality reduction neighborhood preservation
PCA classification discriminative information loss
prototype selection decision boundary preservation
nearest neighbor classification distance distortion
3. Tương tác
joint prototype selection dimensionality reduction
simultaneous instance and feature selection
joint projection prototype learning
compressed nearest neighbor classification
4. Phản ví dụ
when dimensionality reduction hurts classification
failure cases prototype selection
class-wise performance degradation model compression
limitations of nearest neighbor compression
5. Bác bỏ novelty
adaptive dimensionality selection classification
decision preserving dimensionality reduction
label efficient constrained model selection
risk controlled model compression
per class recall constrained classification
```

Theo [Wohlin, EASE 2014](https://www.wohlin.eu/ease14.pdf), backward snowballing lần ngược references, forward snowballing lần theo công trình trích dẫn. Từ bài gần nhất, đọc cả cải tiến, phản biện và ứng dụng sau đó. Một limitation năm 2020 có thể đã được giải quyết năm 2023. Khi gặp lời giải, đưa vào baseline.

Ghi Search ID, database, query chính xác, ngày, result count, screened, included, excluded reason, citation chain. Số bài cố định như 30 hay 100 không xác nhận gap.

## VI. Bước 4 trích xuất và đối chiếu bằng chứng

Paper Extraction Matrix gồm title, author, year, DOI, venue, problem, motivation, previous limitation, assumption, input/output, mechanism, mathematical objective, dataset, baseline, metrics, results, complexity, **author-reported limitations**, **reviewer-identified limitations**, evidence location (trang, mục, bảng, hình, phương trình) và open question. Tổng hợp theo câu hỏi chung sau khi trích xuất.

| Công trình đã bàn | Đã làm | Điều tra thêm |
|---|---|---|
| [Villegas & Paredes 2008](https://iacl.ece.jhu.edu/proceedings/cvpr2008/papers/250.pdf) | Học projection và prototypes | Xác minh, ràng buộc lớp |
| [ProtoNN 2017](https://proceedings.mlr.press/v70/gupta17a.html) | Sparse projection và prototypes dưới size budget | Mở rộng search dưới label budget |
| [Active Testing 2021](https://proceedings.mlr.press/v139/kossen21a.html) | Tiết kiệm nhãn đánh giá | Chọn cấu hình nhẹ nhất thỏa nhiều constraint |
| [Pareto Testing 2022](https://arxiv.org/abs/2210.07913) | Nhiều objective, kiểm soát rủi ro | Áp dụng cho nén |
| [CODA 2025](https://arxiv.org/abs/2507.23771) | Đồng thuận và bất đồng khi mở nhãn | Tối ưu dung lượng và recall theo lớp |
| [Hooker et al. 2019](https://arxiv.org/abs/1911.05248) | Nén ảnh hưởng không đều | Có lặp lại trên distance-based classifier? |

Cột cuối chỉ là câu hỏi cần điều tra.

## VII. Bước 5 tìm nguyên nhân

1. **Assumption analysis.** PCA thuận lợi nếu variance lớn mang tín hiệu, k-NN cần điểm gần có nhãn tương tự, random sampling cần đủ đại diện, prototype selection cần số ít điểm mô tả được biên, accuracy cần phản ánh điều người dùng quan tâm. Thử chiều variance nhỏ, khoảng cách lệch ngữ nghĩa, mất nhóm hiếm, biên phức tạp, lớp quan trọng recall thấp. Đo thay đổi, giải thích, tìm lời giải đã có rồi xác định phần thiếu.
2. **Bottleneck analysis.** Thời gian giả định preprocessing + feature + classification + decision là 5 + 70 + 20 + 5 = 100 ms. Tăng tốc classification 10 lần còn 82 ms, toàn hệ thống nhanh 1,22 lần. Hỏi ảnh dễ có cần đủ feature, có dừng sớm, chuyển model theo độ khó, chi phí điều phối có triệt tiêu lợi ích? Tra early exit, cascade, dynamic inference, adaptive computation.
3. **Information loss analysis.** Resize mất chi tiết không gian, feature bỏ tín hiệu chưa biểu diễn, reduction bỏ thành phần, prototype bỏ mẫu và cấu trúc lân cận. Theo dõi reconstruction error → distance distortion → neighborhood preservation → prediction agreement → accuracy, macro-F1, recall → latency, memory, energy. Reconstruction error lớn vẫn có thể giữ quyết định. Thay đổi nhỏ gần biên có thể đổi nhãn.
4. **Trade-off analysis.** Tối thiểu đồng thời error, latency, memory, label cost. Ví dụ minh họa A (95%,100 ms,100 MB), B (94%,20 ms,20 MB), C (93%,10 ms,5 MB), D (92%,30 ms,30 MB). B trội hơn D trên cả ba. Hỏi khi nào chọn B thay A, đạt chất lượng B với giá gần C được không, chọn tự động theo budget và tốn bao nhiêu để tìm?
5. **Interaction analysis.** Riêng ví dụ dưới, X1 là giảm chiều, X2 là giảm mẫu. Ký hiệu dự án ở mục X khác ví dụ này.

| Experiment | Giảm chiều | Giảm mẫu | Accuracy minh họa |
|---|---|---|---|
| E00 | Không | Không | 95% |
| E10 | Có | Không | 94% |
| E01 | Không | Có | 93% |
| E11 | Có | Có | 88% |

Mô hình cộng dự kiến 92%. $I=Y_{11}-Y_{10}-Y_{01}+Y_{00}=88-94-93+95=-4$ pp. Cần lặp lại và đo bất định. PCA có làm đổi điểm đại diện, prototype chọn trước có còn phù hợp, thứ tự có quan trọng, lớp nào cần nhiều prototype hơn và có thể cấp theo hình học lớp?

## VIII. Bước 6 hình thành gap

Ghi established knowledge, existing limitation, suspected underlying cause, consequence, unanswered question. Dẫn nguồn cho từng claim.

> Previous studies have demonstrated that [existing knowledge]. However, existing evidence remains limited regarding [specific unresolved issue], particularly under [specific conditions]. This limitation affects [consequence]. Therefore, it remains unclear whether and under what conditions [research question].

Quy ước nội bộ G0 Observation → G1 Candidate Gap → G2 Literature-supported Gap (đối chiếu gần nhất, giới hạn phạm vi rà) → G3 Research-ready Gap (hypothesis, baseline, thí nghiệm khả thi, tiêu chí bác bỏ). Đây là mức trưởng thành, tách khỏi mã ứng viên trong repo.

## IX. Bước 7 cố gắng bác bỏ novelty

Gap mô tả bằng chứng còn thiếu. Novelty mô tả khác biệt của đóng góp so với công trình gần nhất. Đối chiếu theo problem, objective, assumption, method, constraint, evaluation, guarantee và finding.

Reviewer hỏi đã có tên khác cho bài toán, có thể suy trực tiếp từ phương pháp cũ, baseline đơn giản thiếu gì, phần thêm cần thiết ở đâu, điều kiện có ý nghĩa gì, kết quả lệ thuộc dataset hay kiến trúc, khi thất bại còn học được gì?

## X. Áp dụng vào X1 × X2 của nhóm

Nguồn được nhắc trong trao đổi là [X1_X2.html](https://chatgpt.com/library?file_id=libfile_34af3d06b6dc819184739f8ddc284655&account_id=40ff3a0e-b182-4941-a1db-1bc700e8feba) và [runs.csv](https://chatgpt.com/library?file_id=libfile_cf7a56e452088191b077641139d5efb6&account_id=40ff3a0e-b182-4941-a1db-1bc700e8feba), mô tả 225 dòng. Link chỉ lưu dấu nguồn ban đầu. Chưa có hai file này trong repo lúc đối chiếu.

- X1 chọn cấu hình ít byte nhất bằng cách mở dần nhãn để xác minh.
- X2 xây cấu hình bằng cách giảm số mẫu và số chiều.
- `dim` chỉ tìm số chiều. `joint` tìm cả số mẫu, cách chọn mẫu và số chiều. Ghép theo dataset, seed và ngưỡng. Chi phí nhãn dùng `shared_q`.

Giảm đồng thời mẫu và chiều, nén nearest neighbor, chủ động chọn nhãn đánh giá, dùng disagreement, kiểm soát nhiều rủi ro và phân tích nén theo lớp đều có tiền lệ ở mục VI. [Certified Stopping for Active Model Selection](https://acceptodds.com/papers/iclr2027-60682) được nguồn thứ cấp liệt kê dưới ICLR 2027. Chưa xác minh toàn văn, giữ làm cảnh báo overlap.

| Mức giảm recall cho phép | Tiết kiệm thêm trung bình | joint nhẹ hơn | Trong số nhẹ hơn đạt trên lô mới | Nhãn kiểm thêm trung bình |
|---|---:|---:|---:|---:|
| 2 pp | 0,00 pp | 0/15 | — | 44,7 |
| 5 pp | 1,66 pp | 2/15 | 0/2 | 58,6 |
| 10 pp | 3,06 pp | 7/15 | 6/7 | 94,2 |

Ở 5 pp, 13/15 cặp chọn cùng cấu hình và tăng ròng 900 nhãn. Hai cặp còn lại nhẹ hơn đều trượt trên lô mới.

| Trường hợp | Mức giảm recall lớn nhất của dim | Của joint |
|---|---:|---:|
| MNIST, seed 4 | 3,01 pp | 12,05 pp |
| CIFAR-10, seed 0 | 1,19 pp | 6,00 pp |

```mermaid
flowchart TD
 A[Mở rộng search] --> B[Nhiều ứng viên]
 B --> C[Nhiều bất đồng] --> F[Tăng số nhãn]
 B --> D[Nhiều cơ hội tình cờ đạt ngưỡng] --> G[Nguy cơ trượt lô mới]
 B --> E[Cơ hội cấu hình nhẹ hơn] --> H[Giảm dung lượng]
 F --> I[Đánh đổi]
 G --> I
 H --> I
```

Các mũi tên là giả thuyết. Kiểm tra [Cawley & Talbot 2010](https://www.jmlr.org/papers/volume11/cawley10a/cawley10a.pdf) về selection bias. Biến nhiễu gồm 4 so với 20 cấu hình, class balancing thay đổi cùng giảm mẫu, representation đơn giản, seed có thể dùng lại ảnh, nhãn giả lập và storage lý thuyết. Chưa thể quy suy giảm cho riêng việc giảm mẫu.

## XI. Năm candidate gap đề xuất

### G01. Khi nào mở rộng search?

> Under what conditions does joint prototype selection and dimensionality reduction provide sufficient storage savings to justify its additional validation cost?

Dự đoán lợi ích phụ thuộc redundancy, phân bố lớp, chồng lấn, intrinsic dimension và mức giảm recall cho phép. So sánh dim-only, subset-only, joint và dim trước rồi quyết định có mở rộng. Đóng góp kỳ vọng là quy tắc ra quyết định.

### G02. Bảo toàn thông tin và quyết định

> How does feature compression affect neighborhood structure and classification decisions across different image representations?

Đối chứng PCA, random projection, LDA, autoencoder và feature selection. Với $K_i,K'_i$ là tập $k$ hàng xóm trước và sau biến đổi trên $N$ truy vấn, đo

$$R_{neighbor}=\frac{1}{N}\sum_i\frac{|K_i\cap K'_i|}{k},\qquad R_{decision}=\frac{1}{N}\sum_i\mathbf{1}[f(x_i)=f'(x_i)].$$

Giữ hàng xóm có giữ quyết định, giữ quyết định có duy trì accuracy, dự báo suy giảm được không? Agreement cao có thể giữ cả lỗi của model yếu.

### G03. Thứ tự nén

> How does the ordering of dimensionality reduction and prototype selection affect classification performance and resource efficiency?

So sánh $S(D(X))$, $D(S(X))$ và joint optimization, trong đó D giảm chiều, S chọn mẫu. Tách dùng chung PCA basis với fit lại trên tập con. Giải thích điều kiện khiến thứ tự có tác dụng.

### G04. Phân bổ theo lớp

> Can class-adaptive prototype budgets improve worst-class recall under a fixed memory budget?

10 lớp, 1.000 prototype, baseline mỗi lớp 100. Tối đa $\min_c Recall_c$ với $\sum_c n_c\le B$. Thử cấp theo đa dạng và overlap. Rà adaptive prototype allocation, class-balanced coresets, worst-group performance, class-aware compression.

### G05. Chi phí toàn vòng đời

> When does the cost of selecting and validating a compressed classifier outweigh its deployment benefits?

$C_{total}=C_{training}+C_{selection}+C_{validation}+NC_{inference}$. Ví dụ thêm 1.000 s ban đầu, tiết kiệm 10 ms/lần, hòa vốn 100.000 lần. Tần suất cập nhật thay đổi kết luận. Tách nhãn, memory, năng lượng khi thiếu hệ số quy đổi có cơ sở.

## XII. Đánh giá ban đầu

| Ưu tiên | Hướng | Khả thi | Chiều sâu | Rủi ro trùng |
|---|---|---|---|---|
| 1 | G01 mở rộng search | Cao | Cao | Trung bình–cao |
| 2 | G02 thông tin và quyết định | Cao | Rất cao | Cao |
| 3 | G03 thứ tự | Rất cao | Khá cao | Cao |
| 4 | G04 phân bổ | Khá cao | Cao | Cao |
| 5 | G05 vòng đời | Cao | Cao | Trung bình–cao |

Đề xuất ban đầu dùng G01 làm chính, G02–G03 giải thích. Khi nhãn có sẵn và truy cập rẻ, chuyển trọng tâm qua compute và chất lượng quyết định hoặc xác định bối cảnh cần gán nhãn mới.

## XIII. Bước 8 thí nghiệm tối thiểu

| Biến | Lựa chọn |
|---|---|
| Dataset | MNIST, Fashion-MNIST, CIFAR-10, CIFAR-100 |
| Feature | Raw pixel, HOG, CNN embedding, ViT embedding |
| Reduction | None, PCA, Random Projection |
| Selection | None, Random, Farthest-point, prototype phù hợp |
| Classifier | k-NN, Linear SVM, Logistic Regression |
| Quality | Accuracy, macro-F1, worst-class recall |
| Geometry / decision | Neighborhood preservation, distance distortion, agreement, đúng thành sai |
| Resource | Memory, latency, selection time, nhãn |
| Robustness | Chia lại dữ liệu, nhiễu, mất cân bằng |

Tách thí nghiệm để cô lập nguyên nhân, tránh chạy toàn bộ tích Descartes.

| ID | Phương án | Mục đích |
|---|---|---|
| E0 | Original | Baseline |
| E1 | PCA only | Giảm chiều |
| E2 | Prototype only | Giảm mẫu |
| E3 | PCA → Prototype | Thứ tự thứ nhất |
| E4 | Prototype → PCA | Thứ tự thứ hai |
| E5 | Joint search | Lợi ích kết hợp |
| E6 | Adaptive search | Phương pháp đề xuất |
| E7 | Equal-size grids | Số ứng viên |
| E8 | Strong existing baseline | Giá trị so với prior work |

Fit learned transforms trên train. Tách selection và final test. Dành tập mới nếu test cũ đã gợi hypothesis. Cùng split, kiểm soát memory và số ứng viên. Báo mean, median, độ phân tán, khoảng tin cậy, cả thất bại. Seed dùng lại dữ liệu phụ thuộc nhau. Tách ý nghĩa thống kê và thực tế.

## XIV. Phân công đề xuất cho ba người

Nguồn nhắc trong thảo luận là `Literature_review_29-12_v4.md`. Đức làm bản nền, A và B đào sâu, cả ba thảo luận.

| Công việc | Đức | A | B |
|---|---|---|---|
| Lịch sử | Chính | Bổ sung | Bổ sung |
| Data và preprocessing | Chính | Hỗ trợ | — |
| Feature extraction | Review toàn bộ | Đào sâu | — |
| Feature selection và reduction | Review toàn bộ | Đào sâu | — |
| Classification | Review toàn bộ | — | Đào sâu |
| Decision mechanism | Review toàn bộ | — | Đào sâu |
| Interaction | Chính | Phản biện | Phản biện |
| Gap | Tổng hợp | Đề xuất | Đề xuất |
| Novelty | Chính | Phản ví dụ | Công trình tương đương |
| Experiment design | Chính | Review | Review |

Mỗi người bàn giao Paper Extraction, bảng so sánh, giả định, hạn chế có evidence, phản ví dụ, ít nhất hai candidate gap, paper gần nhất có thể bác bỏ từng gap và thí nghiệm tối thiểu. Tổng hợp theo vấn đề.

## XV. Mẫu quản lý một gap

| Field | Ví dụ |
|---|---|
| Gap ID / domain | G01, Supervised Image Classification |
| Pipeline stage | Feature Reduction × Prototype Selection × Validation |
| Existing knowledge / methods | Nén k-NN, PCA, ProtoNN, Active Testing, Pareto Testing |
| Observed problem / evidence | Xác minh tăng, tiết kiệm hạn chế, báo cáo 15 cặp mỗi ngưỡng tính chung cả 3 dataset |
| Suspected root cause | Search space, cấu trúc dữ liệu, selection bias |
| Research gap / question | Thiếu điều kiện để quyết định mở rộng. Khi nào joint đáng làm? |
| Hypothesis | Cấu trúc feature và ngưỡng dự báo lợi ích |
| Proposed method | Adaptive search |
| Closest prior work | ProtoNN, CODA, Pareto Testing và công trình liên quan |
| Baseline | Dim-only, joint, subset-only |
| Independent variables | Dimension, prototype count, candidate count |
| Dependent variables | Storage, labels, recall, latency |
| Controlled variables | Split, feature, classifier, budget |
| Falsification | Không dự báo được lợi ích hoặc không vượt baseline đơn giản |
| Expected contribution | Điều kiện áp dụng và đánh đổi |
| Novelty / current status | Chưa xác nhận, G1 hướng tới G2 theo thang trưởng thành |

## XVI. Lịch dự kiến đến thứ Ba 29/12/2026

| Ngày | Nội dung | Đầu ra dự kiến |
|---|---|---|
| 26/12 | Phân rã, giới hạn, phương pháp nền | Knowledge map và Paper Matrix |
| 27/12 | Đọc công trình gần nhất, giả định và tương tác | Evidence Matrix và danh sách gap |
| 28/12 sáng | Phản ví dụ và tương đương | Novelty Matrix |
| 28/12 chiều | Tổng hợp A, B, rà thực nghiệm | 2–3 gap có cơ sở |
| 28/12 tối | Thảo luận, chuẩn bị phản biện | RQ, thiết kế kiểm chứng |
| 29/12 | Báo cáo và tiếp nhận định hướng | Hướng tiếp tục kiểm chứng |

## XVII. Kết luận tại thời điểm trao đổi

Hiểu thuật toán → giả định và objective → thông tin giữ và mất → tương tác → hiện tượng chưa giải thích → đối chiếu prior work → kiến thức thiếu → phép kiểm chứng → đóng góp.

> Phương pháp này đã giải quyết được điều gì, dựa trên giả định nào, phải đánh đổi cái gì, và điều gì sẽ xảy ra khi giả định đó không còn đúng?

Tập trung vào quan hệ giữa representation, cấu trúc dữ liệu, quyết định và compute. Bắt đầu PCA, k-NN. Mở rộng CNN, ViT, adaptive inference, Edge AI khi có bằng chứng. Ưu tiên xác minh novelty, cô lập nguyên nhân, kiểm tra tái lập trước khi chốt thuật toán.
