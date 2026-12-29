# Cách tìm Research Gap bài bản trong nghiên cứu khoa học

Tao nghĩ với đề tài phân loại ảnh hiện tại, m cần thay đổi một chút cách tiếp cận nghiên cứu. Việc đọc lịch sử thuật toán, phân tích từng giai đoạn của pipeline, sau đó thử kết hợp X1 với X2 là một hướng hợp lý. Tuy nhiên, nó mới giải quyết được phần tìm kiếm ý tưởng nghiên cứu.

Phần khó hơn là **chứng minh tại sao vấn đề đó vẫn còn tồn tại, tại sao đáng giải quyết và tại sao những nghiên cứu trước chưa giải quyết được một cách thỏa đáng.**

Tao đã đối chiếu phương pháp luận nghiên cứu, các paper liên quan và dữ liệu thực nghiệm trước đây của nhóm để phân tích cụ thể.

---

# I. Bản chất của Research Gap

## 1. Research Gap thực sự là gì?

Theo framework của Robinson và cộng sự về xác định khoảng trống nghiên cứu, research gap xuất hiện khi bằng chứng hiện có chưa đủ để đưa ra kết luận cho một câu hỏi nghiên cứu cụ thể. [ncbi.nlm.nih.gov](https://www.ncbi.nlm.nih.gov/sites/books/NBK62473/?utm_source=chatgpt.com)

Có thể hình dung bằng ba thành phần.

| Thành phần | Ý nghĩa |
|---|---|
| What we know | Những gì cộng đồng khoa học đã biết |
| What we need to know | Những gì cần biết để giải quyết một vấn đề |
| Research Gap | Phần kiến thức hoặc bằng chứng còn thiếu giữa hai phía |

Trong Computer Science, tao sẽ mở rộng cách diễn giải này thành bốn câu hỏi.

- Chúng ta đã giải quyết được vấn đề gì?
- Giải quyết được trong điều kiện nào?
- Khi điều kiện thay đổi, phương pháp hiện tại còn hoạt động không?
- Chúng ta chưa giải thích hoặc chưa giải quyết được điều gì?

Ví dụ với phân loại ảnh.

| Phát biểu | Đánh giá |
|---|---|
| CNN có thể phân loại ảnh | Kiến thức đã có |
| CNN yêu cầu tài nguyên tính toán | Hạn chế kỹ thuật |
| Giảm số chiều có thể giảm chi phí | Ý tưởng giải quyết |
| Chưa rõ giảm bao nhiêu chiều thì ảnh hưởng đến từng lớp | Research gap tiềm năng |
| Xây dựng cơ chế xác định số chiều phù hợp với từng điều kiện dữ liệu | Proposed solution |
| Chứng minh cơ chế đó giảm chi phí và duy trì chất lượng | Research contribution nếu được kiểm chứng |

M phải phân biệt được những khái niệm này trước khi đi sâu hơn.

## 2. Phân biệt các thành phần của một nghiên cứu

```mermaid
flowchart TD
    A["Research Domain<br/>Lĩnh vực nghiên cứu"] --> B["Research Problem<br/>Vấn đề tồn tại"]
    B --> C["Literature Review<br/>Kiến thức hiện có"]
    C --> D["Research Gap<br/>Điều chưa được giải quyết"]
    D --> E["Research Question<br/>Câu hỏi cần trả lời"]
    E --> F["Hypothesis<br/>Giả thuyết"]
    F --> G["Methodology<br/>Phương pháp kiểm chứng"]
    G --> H["Experiments<br/>Thực nghiệm"]
    H --> I["Contribution<br/>Đóng góp khoa học"]
    H -->|Bằng chứng bác bỏ| D
```

Ví dụ xuyên suốt một đề tài.

| Thành phần | Ví dụ |
|---|---|
| Domain | Supervised Image Classification |
| Problem | Bộ phân loại k-NN cần lưu nhiều vector đặc trưng |
| Literature Review | PCA, prototype selection, ProtoNN |
| Gap | Chưa đủ bằng chứng về điều kiện mà việc giảm đồng thời số mẫu và số chiều đáng với chi phí xác minh |
| Research Question | Khi nào nên giảm cả hai thay vì chỉ giảm chiều? |
| Hypothesis | Mức dư thừa của dữ liệu và cấu trúc lân cận ảnh hưởng đến lợi ích của việc giảm mẫu |
| Method | Phân tích cấu trúc đặc trưng và xây dựng quy tắc lựa chọn |
| Experiment | So sánh các phương pháp dưới cùng ngân sách tài nguyên |
| Contribution | Xác định điều kiện áp dụng hoặc xây dựng phương pháp lựa chọn có kiểm chứng |

Một nghiên cứu có thể đóng góp bằng cách giải thích một hiện tượng, xác định giới hạn của một phương pháp hoặc bác bỏ một giả định phổ biến, kể cả khi không tạo ra thuật toán mới.

---

# II. Có những loại Research Gap nào?

Framework của AHRQ phân nguyên nhân thiếu hụt bằng chứng thành bốn nhóm chính, gồm thông tin chưa đủ hoặc thiếu chính xác, thông tin thiên lệch, kết quả thiếu nhất quán và thông tin không phù hợp với câu hỏi cần trả lời. [effectivehealthcare.ahrq.gov](https://effectivehealthcare.ahrq.gov/sites/default/files/pdf/research-gaps_research.pdf?utm_source=chatgpt.com#page=6)

Đối với nghiên cứu CS/AI, tao đề xuất cụ thể hóa thành tám hướng phân tích sau. Đây là cách tổ chức để nhóm mình sử dụng, không phải một hệ phân loại học thuật duy nhất.

| Loại Gap | Câu hỏi cần đặt ra | Ví dụ trong Image Classification |
|---|---|---|
| Knowledge Gap | Chúng ta chưa hiểu điều gì? | Vì sao một số lớp mất nhiều độ chính xác hơn khi giảm chiều? |
| Theoretical Gap | Có điều gì chưa được giải thích hoặc chứng minh về mặt lý thuyết? | Điều kiện nào giúp bảo toàn quyết định của bộ phân loại sau biến đổi đặc trưng? |
| Methodological Gap | Phương pháp hiện tại có hạn chế gì? | PCA ưu tiên phương sai lớn nhưng có thể bỏ thông tin phân biệt lớp |
| Empirical Gap | Bằng chứng thực nghiệm còn thiếu ở đâu? | Phương pháp mới chỉ được kiểm tra trên dữ liệu đơn giản |
| Evidence Gap | Kết quả giữa các công trình có mâu thuẫn không? | Hai nghiên cứu đưa ra kết luận khác nhau về lợi ích giảm chiều |
| Evaluation Gap | Cách đánh giá có bỏ sót vấn đề quan trọng không? | Báo accuracy và FLOPs nhưng thiếu latency và recall từng lớp |
| Practical Gap | Có khoảng cách giữa nghiên cứu và triển khai không? | Mô hình nhẹ nhưng chạy chậm trên thiết bị thực |
| Integration Gap | Các thành phần tương tác với nhau như thế nào? | Giảm chiều ảnh hưởng ra sao đến hiệu quả chọn mẫu đại diện? |

### Với tình hình nhóm m hiện tại

Tao sẽ ưu tiên theo thứ tự sau.

| Hướng | Mức ưu tiên đề xuất | Lý do |
|---|---|---|
| Integration Gap | Rất cao | Phù hợp với cách m đang phân tích toàn bộ pipeline |
| Evaluation Gap | Rất cao | Có thể bắt đầu bằng việc kiểm chứng lại các kết luận hiện có |
| Empirical Gap | Cao | Dễ xây dựng thực nghiệm đối chứng |
| Methodological Gap | Cao | Có khả năng phát triển thành thuật toán |
| Practical Gap | Cao | Phù hợp với thế mạnh lập trình và hệ thống của m |
| Knowledge Gap | Cao | Giúp nghiên cứu có chiều sâu |
| Evidence Gap | Tùy tài liệu | Cần tìm được các kết quả thực sự có thể so sánh |
| Theoretical Gap | Dài hạn | Thường cần nền tảng toán học sâu hơn |

Tao sẽ không vội bỏ hướng lý thuyết. M có thể bắt đầu từ quan sát thực nghiệm rồi tìm cách giải thích bằng toán học.

---

# III. Quy trình tìm Research Gap chuẩn

Tao đề xuất chia thành 8 giai đoạn.

```mermaid
flowchart TD
    A["01. Xác định phạm vi"] --> B["02. Lập bản đồ kiến thức"]
    B --> C["03. Tìm kiếm literature"]
    C --> D["04. Trích xuất bằng chứng"]
    D --> E["05. Phân tích hạn chế và nguyên nhân"]
    E --> F["06. Hình thành gap tiềm năng"]
    F --> G["07. Tìm nghiên cứu có thể bác bỏ gap"]
    G -->|Đã được giải quyết| B
    G -->|Còn thiếu bằng chứng| H["08. Thiết kế thực nghiệm"]
    H --> I{"Có giá trị nghiên cứu?"}
    I -->|Có| J["Chốt Research Question"]
    I -->|Chưa đủ| E
```

## Giai đoạn 1. Xác định phạm vi nghiên cứu

Sai lầm đầu tiên thường gặp là bắt đầu với một phạm vi quá rộng.

Ví dụ:

> Tìm research gap trong lĩnh vực phân loại ảnh.

Câu hỏi này chứa quá nhiều biến và quá nhiều hướng nghiên cứu.

M cần phân rã thành các tầng.

| Tầng | Phạm vi |
|---|---|
| L0 | Artificial Intelligence |
| L1 | Machine Learning |
| L2 | Computer Vision |
| L3 | Image Classification |
| L4 | Supervised Image Classification |
| L5 | Feature Representation và Classification |
| L6 | Dimensionality Reduction và Prototype Selection |
| L7 | Resource-constrained Classification |
| L8 | Giảm dung lượng dưới ràng buộc recall từng lớp |

Ở giai đoạn literature review ban đầu, nhóm có thể khảo sát từ L3 đến L6. Khi muốn xác nhận research gap, cần thu hẹp xuống L7–L8 hoặc một nhánh cụ thể tương đương.

### Xác định các thành phần của bài toán

| Thành phần | Nội dung cần xác định |
|---|---|
| Input | Ảnh RGB, grayscale, kích thước, chất lượng |
| Output | Một nhãn hay nhiều nhãn |
| Data distribution | Cân bằng, mất cân bằng, nhiễu, khác miền |
| Available information | Có bao nhiêu nhãn, đặc trưng, dữ liệu huấn luyện |
| Objective | Accuracy, độ trễ, bộ nhớ, số nhãn |
| Constraint | Ngưỡng chất lượng và ngân sách tài nguyên |
| Environment | CPU, GPU, Android, Edge Device |
| Baseline | Phương pháp hiện tại dùng để so sánh |

Nếu chưa xác định các thành phần này, việc nói một phương pháp tốt hơn phương pháp khác rất dễ thiếu căn cứ.

---

# IV. Giai đoạn 2. Lập bản đồ toàn bộ hệ thống

Đây là phần tao nghĩ phù hợp nhất với tư duy của m.

Trong nghiên cứu phần mềm, systematic mapping được sử dụng để cấu trúc một lĩnh vực nghiên cứu, còn systematic review tập trung vào tổng hợp bằng chứng cho những câu hỏi cụ thể hơn. Petersen và cộng sự đã trình bày phương pháp này trong nghiên cứu về systematic mapping năm 2015. [sciencedirect.com](https://www.sciencedirect.com/science/article/pii/S0950584915000646?utm_source=chatgpt.com)

Mình có thể áp dụng cách tiếp cận tương tự cho Image Classification.

## 1. Phân rã pipeline

```mermaid
flowchart TD
    A["Image Dataset"] --> B["Data Analysis"]
    B --> C["Preprocessing"]
    C --> D["Feature Extraction"]
    D --> E["Feature Selection hoặc Reduction"]
    E --> F["Sample Selection"]
    F --> G["Classification"]
    G --> H["Decision"]
    H --> I["Evaluation"]
    I --> J["Deployment"]
    I -.-> D
    I -.-> E
    I -.-> G
```

Đây là pipeline khái niệm. Một số mô hình end-to-end có thể học chung nhiều giai đoạn, và thứ tự các phép biến đổi cũng có thể thay đổi.

## 2. Phân tích từng giai đoạn

| Stage | Phương pháp ví dụ | Vấn đề cần khảo sát |
|---|---|---|
| Dataset | Sampling, augmentation | Dữ liệu dư thừa, thiếu lớp, sai nhãn |
| Preprocessing | Resize, normalize, denoise | Mất thông tin hữu ích |
| Feature Extraction | HOG, LBP, CNN, ViT | Chi phí và khả năng biểu diễn |
| Feature Selection | Mutual Information, RFE | Bỏ sót tương tác giữa đặc trưng |
| Dimensionality Reduction | PCA, LDA, Autoencoder | Mất thông tin phân biệt lớp |
| Sample Selection | Random, prototype, coreset | Mất mẫu quan trọng gần biên quyết định |
| Classification | k-NN, SVM, MLP | Chi phí và giả định về dữ liệu |
| Decision | Argmax, threshold, rejection | Độ tin cậy của quyết định |
| Evaluation | Accuracy, F1, recall | Che giấu lỗi ở từng nhóm |
| Deployment | Quantization, pruning | Khoảng cách giữa chi phí lý thuyết và thực tế |

## 3. Mỗi stage phải trả lời được tám câu hỏi

Khi đọc một phương pháp, m ghi lại:

1. Input của nó là gì?
2. Output của nó là gì?
3. Nó thực hiện phép biến đổi gì?
4. Nó tối ưu hàm mục tiêu nào?
5. Nó dựa trên giả định nào?
6. Nó giữ lại và loại bỏ thông tin gì?
7. Nó tiêu tốn tài nguyên gì?
8. Output của nó ảnh hưởng thế nào đến giai đoạn tiếp theo?

Câu số 8 là nơi tao muốn m tập trung nhiều nhất.

### Ví dụ cụ thể với PCA

Giả sử m có ma trận đặc trưng:

\[
X\in\mathbb{R}^{n\times d}
\]

Sau PCA:

\[
Z=(X-\mu)W_k
\]

Với:

\[
W_k\in\mathbb{R}^{d\times k},\quad k<d
\]

PCA tìm không gian con giữ lại nhiều phương sai nhất.

Trong khi đó, k-NN quan tâm đến khoảng cách giữa các điểm và thứ tự những điểm lân cận.

Hai mục tiêu này khác nhau.

Một hướng có phương sai nhỏ vẫn có thể chứa thông tin quan trọng để phân biệt hai lớp.

Từ đây có thể hình thành một chuỗi câu hỏi:

- Giữ lại 95% phương sai có giữ được 95% thông tin phân loại không?
- Bao nhiêu hàng xóm gần nhất bị thay đổi sau PCA?
- Bao nhiêu quyết định phân loại thực sự bị thay đổi?
- Những điểm nào có nguy cơ thay đổi quyết định cao nhất?
- Có cần giữ cùng số chiều cho mọi ảnh không?
- Có thể xác định số chiều dựa trên độ ổn định của quyết định không?

Đây là cách đi từ **mâu thuẫn giữa mục tiêu của hai giai đoạn đến một câu hỏi nghiên cứu có thể kiểm chứng**.

Các câu hỏi trên vẫn cần rà soát công trình đã có trước khi xác nhận tính mới.

---

# V. Giai đoạn 3. Tìm kiếm Literature đúng cách

## 1. Không chỉ đọc paper mới nhất

M cần đọc theo năm nhóm.

| Nhóm paper | Mục đích |
|---|---|
| Foundational papers | Hiểu nguồn gốc và nền tảng toán học |
| Survey và Review | Nắm bản đồ lĩnh vực |
| State-of-the-art | Biết năng lực hiện tại |
| Comparative và Benchmark | Biết điều kiện các phương pháp hoạt động tốt |
| Failure analysis và Negative results | Biết trường hợp thất bại và giới hạn |

Đặc biệt, paper có kết quả tiêu cực hoặc phân tích thất bại rất hữu ích trong quá trình tìm gap.

## 2. Search theo nhiều tầng

Ví dụ m đang nghiên cứu giảm số chiều và số mẫu.

### Tầng 1 — Tổng quan

```text
image classification feature extraction survey

dimensionality reduction classification survey

prototype selection nearest neighbor survey

efficient image classification review
```

### Tầng 2 — Cơ chế

```text
dimensionality reduction neighborhood preservation

PCA classification discriminative information loss

prototype selection decision boundary preservation

nearest neighbor classification distance distortion
```

### Tầng 3 — Tương tác giữa các phương pháp

```text
joint prototype selection dimensionality reduction

simultaneous instance and feature selection

joint projection prototype learning

compressed nearest neighbor classification
```

### Tầng 4 — Hạn chế và phản ví dụ

```text
when dimensionality reduction hurts classification

failure cases prototype selection

class-wise performance degradation model compression

limitations of nearest neighbor compression
```

### Tầng 5 — Tìm nghiên cứu có thể bác bỏ tính mới

```text
adaptive dimensionality selection classification

decision preserving dimensionality reduction

label efficient constrained model selection

risk controlled model compression

per class recall constrained classification
```

Mục tiêu ở tầng cuối là cố gắng tìm ra người đã giải quyết ý tưởng của mình.

Nếu tìm thấy thì càng tốt. M có thêm một baseline mạnh và biết chính xác cần tiến thêm ở đâu.

## 3. Thực hiện Snowballing

Wohlin đã trình bày phương pháp snowballing cho systematic literature studies trong Software Engineering năm 2014. [EASE 2024](https://conf.researchr.org/details/ease-2024/ease-2024-most-influential-paper-award/1/Guidelines-for-snowballing-in-systematic-literature-studies-and-a-replication-in-soft?utm_source=chatgpt.com)

```mermaid
flowchart TD
    A["Paper nền tảng"] --> B["Paper đang đọc"]
    C["Phương pháp liên quan"] --> B
    B --> D["Paper cải tiến"]
    B --> E["Paper phản biện"]
    B --> F["Paper ứng dụng"]
    D --> G["Hướng nghiên cứu mới"]
    E --> G
    F --> G
```

- **Backward snowballing** — Đọc các tài liệu mà paper trích dẫn.
- **Forward snowballing** — Đọc các tài liệu trích dẫn paper đó.

Khi tìm thấy một bài rất gần với ý tưởng của mình, cần đặc biệt kiểm tra những bài xuất hiện sau nó.

Một limitation được ghi trong paper năm 2020 có thể đã được giải quyết hoàn toàn vào năm 2023.

## 4. Ghi lại quá trình tìm kiếm

Mỗi lần tìm tài liệu nên lưu:

| Field | Nội dung |
|---|---|
| Search ID | S001 |
| Database | Google Scholar, IEEE, ACM, arXiv... |
| Query | Chuỗi tìm kiếm chính xác |
| Search date | Ngày tìm |
| Result count | Số kết quả quan sát được |
| Screened | Số bài đã xem xét |
| Included | Số bài được giữ |
| Excluded reason | Lý do loại |
| Citation chain | Paper dẫn đến kết quả này |

Điều này giúp m trả lời được câu hỏi của giảng viên về việc nhóm đã tìm kiếm đủ kỹ hay chưa.

Không tồn tại một con số cố định kiểu đọc 30 hay 100 paper là chắc chắn tìm được research gap.

---

# VI. Giai đoạn 4. Trích xuất kiến thức từ từng paper

Đây thường là điểm yếu lớn nhất của việc literature review.

Nếu mỗi người đọc 10 paper rồi viết 10 đoạn tóm tắt, nhóm sẽ có 30 đoạn tóm tắt. Để tìm gap, nhóm còn phải tổng hợp và đối chiếu bằng chứng giữa các bài.

## 1. Paper Extraction Matrix

Mỗi paper cần có các trường sau.

| Nhóm | Thông tin |
|---|---|
| Identification | Title, author, year, DOI, venue |
| Problem | Vấn đề mà tác giả giải quyết |
| Motivation | Tại sao vấn đề tồn tại |
| Previous limitation | Hạn chế của nghiên cứu trước |
| Assumption | Giả định của phương pháp |
| Input/Output | Dữ liệu đầu vào và đầu ra |
| Mechanism | Cơ chế hoạt động |
| Mathematical objective | Hàm mục tiêu |
| Dataset | Dữ liệu thực nghiệm |
| Baseline | Phương pháp đối chứng |
| Metrics | Chỉ số đánh giá |
| Results | Kết quả thực tế |
| Complexity | Chi phí tính toán và bộ nhớ |
| Limitation | Hạn chế do tác giả công bố |
| Independent critique | Hạn chế do nhóm tự phát hiện |
| Evidence location | Trang, mục, bảng, hình, phương trình |
| Open question | Câu hỏi còn tồn tại |

Tao muốn m tách riêng hai cột:

- Author-reported limitations.
- Reviewer-identified limitations.

Một bên là điều tác giả thừa nhận. Một bên là kết quả phân tích độc lập của nhóm.

## 2. Evidence Matrix

Sau khi trích xuất từng paper, ghép chúng vào một bảng chung.

Tao đã rà lại một số công trình liên quan trực tiếp đến hướng X1 × X2 của m.

| Công trình | Đã giải quyết điều gì? | Điều cần tiếp tục đối chiếu |
|---|---|---|
| Villegas & Paredes, CVPR 2008 | Học đồng thời phép chiếu và tập prototype cho nearest neighbor | Chi phí xác minh cấu hình và ràng buộc từng lớp [iacl.ece.jhu.edu](https://iacl.ece.jhu.edu/proceedings/cvpr2008/papers/250.pdf?utm_source=chatgpt.com#page=1) |
| ProtoNN, ICML 2017 | Học prototype và phép chiếu thưa với giới hạn kích thước mô hình | Lợi ích khi mở rộng không gian lựa chọn dưới ngân sách kiểm nhãn [proceedings.mlr.press](https://proceedings.mlr.press/v70/gupta17a.html?utm_source=chatgpt.com) |
| Active Testing, ICML 2021 | Giảm số nhãn cần thiết để đánh giá mô hình | Cách lựa chọn cấu hình nhẹ nhất thỏa nhiều ràng buộc [proceedings.mlr.press](https://proceedings.mlr.press/v139/kossen21a.html?utm_source=chatgpt.com) |
| Pareto Testing, 2022 | Tối ưu nhiều mục tiêu kết hợp kiểm soát nhiều rủi ro | Khả năng áp dụng cho lựa chọn cấu hình nén của nhóm [arxiv.org](https://arxiv.org/abs/2210.07913?utm_source=chatgpt.com) |
| CODA, ICCV 2025 | Dùng đồng thuận và bất đồng giữa các mô hình để lựa chọn nhãn cần kiểm | Mục tiêu tối ưu dung lượng với recall từng lớp [openaccess.thecvf.com](https://openaccess.thecvf.com/content/ICCV2025/papers/Kay_Consensus-Driven_Active_Model_Selection_ICCV_2025_paper.pdf?utm_source=chatgpt.com#page=1) |
| Hooker và cộng sự, 2019 | Phân tích ảnh hưởng không đồng đều của nén mô hình lên các lớp và mẫu | Mức độ xuất hiện của hiện tượng tương tự trên bộ phân loại dựa vào khoảng cách [arxiv.org](https://arxiv.org/abs/1911.05248?utm_source=chatgpt.com) |

Cột cuối là câu hỏi nhóm cần điều tra thêm. Chưa thể dùng cột đó làm bằng chứng rằng các tác giả chắc chắn chưa giải quyết vấn đề.

---

# VII. Giai đoạn 5. Phân tích Root Cause để tìm Gap

Đến đây mới bắt đầu phần nghiên cứu thực sự thú vị.

Tao đề xuất m sử dụng năm cách phân tích song song.

## Cách 1. Assumption Analysis — Phá vỡ giả định

Mỗi thuật toán được xây dựng dựa trên một số giả định.

| Phương pháp | Giả định hoặc điều kiện thuận lợi | Nếu điều kiện thay đổi? |
|---|---|---|
| PCA | Không gian có phương sai lớn giữ thông tin hữu ích | Thông tin phân lớp nằm ở chiều phương sai nhỏ |
| k-NN | Điểm gần nhau thường có nhãn tương tự | Khoảng cách không phản ánh ngữ nghĩa |
| Random Sampling | Tập mẫu đủ đại diện cho phân phối | Các nhóm hiếm bị loại bỏ |
| Prototype Selection | Một tập nhỏ có thể đại diện dữ liệu | Biên quyết định phức tạp |
| Accuracy | Tỷ lệ đúng tổng thể phản ánh chất lượng cần quan tâm | Một số lớp quan trọng có recall thấp |

Cách làm:

1. Xác định giả định.
2. Tạo hoặc tìm điều kiện vi phạm giả định.
3. Đo sự thay đổi.
4. Giải thích nguyên nhân.
5. Tìm phương pháp đã xử lý trường hợp đó.
6. Xác định phần còn thiếu.

---

## Cách 2. Bottleneck Analysis — Tìm nút thắt

Giả sử tổng thời gian inference là:

\[
T_{\text{total}}=
T_{\text{preprocessing}}+
T_{\text{feature}}+
T_{\text{classification}}+
T_{\text{decision}}
\]

Ví dụ giả định:

| Stage | Thời gian |
|---|---:|
| Preprocessing | 5 ms |
| Feature Extraction | 70 ms |
| Classification | 20 ms |
| Decision | 5 ms |
| Tổng | 100 ms |

Nếu m tăng tốc classification lên 10 lần:

\[
T_{\text{new}}=5+70+2+5=82ms
\]

Toàn hệ thống chỉ nhanh hơn:

\[
\frac{100}{82}\approx1.22\times
\]

Từ đây xuất hiện những câu hỏi nghiên cứu đáng khảo sát.

- Có cần trích xuất toàn bộ đặc trưng của mọi ảnh không?
- Có thể biết trước ảnh nào dễ phân loại không?
- Có thể dừng trích xuất đặc trưng sớm không?
- Có thể dùng bộ phân loại đơn giản trước rồi mới chuyển sang mô hình phức tạp không?
- Chi phí ra quyết định có triệt tiêu lợi ích của việc tính toán thích ứng không?

Khi tìm paper liên quan, nhóm phải đối chiếu với các hướng early exit, cascaded classification, dynamic inference và adaptive computation.

---

## Cách 3. Information Loss Analysis — Theo dõi thông tin bị mất

Đặc biệt phù hợp với đề tài của nhóm.

```mermaid
flowchart TD
    A["Original Image"] --> B["Resize"]
    B --> C["Feature Extraction"]
    C --> D["Dimensionality Reduction"]
    D --> E["Prototype Selection"]
    E --> F["Classification"]

    B -.-> G["Chi tiết không gian"]
    C -.-> H["Thông tin không được biểu diễn"]
    D -.-> I["Thành phần bị loại"]
    E -.-> J["Mẫu và cấu trúc lân cận bị mất"]
```

Mỗi phép biến đổi có thể loại bỏ một phần thông tin. Nhưng không phải tất cả thông tin bị loại bỏ đều cần thiết cho quyết định phân loại.

Câu hỏi quan trọng là:

> Có thể xác định phần thông tin thực sự cần thiết cho một quyết định phân loại cụ thể hay không?

M có thể đo ở nhiều tầng.

| Tầng | Đại lượng đánh giá |
|---|---|
| Representation | Reconstruction error |
| Geometry | Distance distortion |
| Neighborhood | Tỷ lệ bảo toàn hàng xóm |
| Decision | Prediction agreement |
| Classification | Accuracy, macro-F1, recall |
| Deployment | Latency, memory, energy |

Một phương pháp có reconstruction error lớn vẫn có thể giữ nguyên quyết định phân loại. Ngược lại, thay đổi nhỏ trong biểu diễn có thể làm một mẫu gần biên quyết định đổi nhãn.

Đây là lý do cần theo dõi toàn bộ chuỗi tác động.

---

## Cách 4. Trade-off Analysis — Tìm đánh đổi chưa được giải quyết

Trong Machine Learning, nhiều vấn đề thực tế là tối ưu đa mục tiêu.

Ví dụ:

\[
\min_{\theta}
\left(
Error(\theta),
Latency(\theta),
Memory(\theta),
LabelCost(\theta)
\right)
\]

Một phương pháp tốt nhất về accuracy chưa chắc là phương pháp phù hợp nhất cho triển khai.

Giả sử có kết quả minh họa:

| Model | Accuracy | Latency | Memory |
|---|---:|---:|---:|
| A | 95% | 100 ms | 100 MB |
| B | 94% | 20 ms | 20 MB |
| C | 93% | 10 ms | 5 MB |
| D | 92% | 30 ms | 30 MB |

D bị B vượt qua trên cả ba tiêu chí.

A, B và C đại diện cho những lựa chọn có đánh đổi khác nhau.

Từ đây m có thể nghiên cứu:

- Có thể tìm phương pháp đạt chất lượng như B nhưng chi phí gần C không?
- Trong điều kiện nào B hợp lý hơn A?
- Có thể tự động chọn cấu hình tùy theo ngân sách không?
- Chi phí để tìm cấu hình tối ưu là bao nhiêu?

Câu hỏi cuối cùng rất gần với vấn đề X1 × X2 của m.

---

## Cách 5. Interaction Analysis — Phân tích tương tác giữa X1 và X2

Đây là hướng tao đánh giá cao nhất với cách m đang tư duy.

Giả sử:

- X1 là giảm số chiều.
- X2 là giảm số mẫu.

Đây là ký hiệu minh họa riêng cho phân tích tương tác ở mục này.

M cần thực hiện đủ bốn thí nghiệm.

| Experiment | Giảm chiều | Giảm mẫu |
|---|---|---|
| E00 | Không | Không |
| E10 | Có | Không |
| E01 | Không | Có |
| E11 | Có | Có |

Giả sử accuracy thu được:

| Experiment | Accuracy |
|---|---:|
| E00 | 95% |
| E10 | 94% |
| E01 | 93% |
| E11 | 88% |

Nếu cộng tuyến tính hai mức suy giảm riêng lẻ, ta kỳ vọng:

\[
95-1-2=92\%
\]

Nhưng thực tế chỉ còn 88%.

Hiệu ứng tương tác trên thang accuracy là:

\[
I=Y_{11}-Y_{10}-Y_{01}+Y_{00}
\]

\[
I=88-94-93+95=-4
\]

Có thêm 4 điểm phần trăm suy giảm ngoài mức dự kiến theo mô hình cộng.

Đây là một quan sát cần được lặp lại và kiểm tra độ bất định trước khi kết luận.

### Bây giờ mới đặt câu hỏi tại sao

- PCA có làm thay đổi những điểm đại diện tốt nhất không?
- Các prototype được chọn trước PCA có còn đại diện tốt sau PCA không?
- Thứ tự thực hiện hai phép biến đổi có ảnh hưởng không?
- Việc giảm chiều có làm một số lớp cần nhiều prototype hơn không?
- Có thể phân bổ số mẫu theo cấu trúc hình học từng lớp không?

M vừa chuyển từ ý tưởng ghép hai phương pháp sang nghiên cứu cơ chế tương tác giữa chúng.

Đây là hướng có chiều sâu hơn đáng kể.

---

# VIII. Giai đoạn 6. Hình thành và kiểm chứng Research Gap

## 1. Công thức viết Research Gap

Mỗi gap nên có đủ năm thành phần.

| Thành phần | Câu hỏi |
|---|---|
| Established knowledge | Người ta đã biết gì? |
| Existing limitation | Bằng chứng hiện tại còn thiếu gì? |
| Underlying cause | Vì sao hạn chế đó có thể tồn tại? |
| Consequence | Hạn chế gây ảnh hưởng gì? |
| Unanswered question | Câu hỏi nào vẫn chưa được trả lời? |

Mẫu viết tiếng Anh:

> Previous studies have demonstrated that [existing knowledge]. However, existing evidence remains limited regarding [specific unresolved issue], particularly under [specific conditions]. This limitation affects [consequence]. Therefore, it remains unclear whether and under what conditions [research question].

Từng nhận định về nghiên cứu trước cần được gắn với nguồn cụ thể.

## 2. Bốn mức độ trưởng thành của một Gap

Tao đề xuất nhóm quản lý theo các trạng thái sau.

| Level | Trạng thái | Điều kiện |
|---|---|---|
| G0 | Observation | Quan sát được một hiện tượng |
| G1 | Candidate Gap | Xác định được câu hỏi có thể nghiên cứu |
| G2 | Literature-supported Gap | Đã đối chiếu các nghiên cứu gần nhất và xác định bằng chứng còn thiếu trong phạm vi rà soát |
| G3 | Research-ready Gap | Có giả thuyết, baseline, thực nghiệm khả thi và tiêu chí bác bỏ |

Đây là quy ước quản lý nội bộ tao đề xuất cho nhóm.

Mỗi lần nghĩ ra một ý tưởng, cứ ghi G0 hoặc G1. Không cần ép nó phải là một phát hiện mới ngay lập tức.

---

# IX. Giai đoạn 7. Kiểm tra Novelty bằng cách cố gắng bác bỏ chính mình

Đây là phần cực kỳ quan trọng.

## 1. Research Gap và Novelty khác nhau thế nào?

| Research Gap | Novelty |
|---|---|
| Điều gì còn chưa được giải quyết? | Nghiên cứu của mình có gì mới? |
| Thuộc về trạng thái kiến thức hiện tại | Thuộc về đóng góp của nghiên cứu |
| Được xác định qua tổng hợp bằng chứng | Được xác định qua đối chiếu công trình gần nhất |
| Có thể tồn tại nhiều giải pháp | Cần chỉ rõ sự khác biệt của giải pháp hoặc kết quả |

Một gap có thể rất quan trọng, nhưng phương pháp m đề xuất có thể đã được người khác thực hiện.

Ngược lại, một tổ hợp thuật toán chưa từng được thử vẫn có thể không mang lại giá trị khoa học đáng kể.

## 2. Kiểm tra novelty trên nhiều phương diện

| Phương diện | Cần kiểm tra |
|---|---|
| Problem | Đã có người nghiên cứu cùng bài toán chưa? |
| Objective | Có cùng hàm mục tiêu không? |
| Assumption | Có cùng thông tin đầu vào và giả định không? |
| Method | Cơ chế toán học có tương đương không? |
| Constraint | Có cùng giới hạn tài nguyên không? |
| Evaluation | Có đo cùng đại lượng không? |
| Guarantee | Có cùng mức bảo đảm không? |
| Finding | Kết luận của mình đã được biết chưa? |

Đừng chỉ so sánh tên thuật toán. Hai phương pháp có tên khác nhau vẫn có thể tương đương về mặt toán học.

## 3. Những câu hỏi phản biện bắt buộc

Trước khi chốt một gap, m tự đóng vai reviewer.

- Có paper nào đã giải quyết bài toán dưới thuật ngữ khác không?
- Có thể suy ra giải pháp trực tiếp từ một phương pháp hiện có không?
- Tại sao một baseline đơn giản chưa đủ?
- Tại sao cần thêm thành phần mà nhóm đề xuất?
- Tại sao phải nghiên cứu điều kiện này?
- Kết quả có phụ thuộc vào dataset được chọn không?
- Nếu đổi kiến trúc, kết quả có còn đúng không?
- Nếu phương pháp thất bại, nghiên cứu vẫn tạo ra kiến thức gì?

Câu cuối đặc biệt quan trọng để đánh giá chất lượng đề tài.

---

# X. Áp dụng trực tiếp vào nghiên cứu X1 × X2 của m

Tao đã đọc lại báo cáo [X1_X2.html](https://chatgpt.com/library?file_id=libfile_34af3d06b6dc819184739f8ddc284655&account_id=40ff3a0e-b182-4941-a1db-1bc700e8feba) và tính lại các kết quả từ [runs.csv](https://chatgpt.com/library?file_id=libfile_cf7a56e452088191b077641139d5efb6&account_id=40ff3a0e-b182-4941-a1db-1bc700e8feba) gồm 225 dòng thực nghiệm.

Trong nghiên cứu thực tế hiện tại của nhóm:

- X1 là lựa chọn cấu hình ít byte nhất bằng cách mở dần nhãn để xác minh.
- X2 là xây dựng các cấu hình bằng cách giảm số mẫu và số chiều.



## 1. Những phần đã có người làm

Qua rà soát lại literature:

| Ý tưởng | Đánh giá tính mới |
|---|---|
| Giảm đồng thời số mẫu và số chiều | Đã có từ ít nhất CVPR 2008 |
| Nén bộ phân loại nearest neighbor dưới giới hạn bộ nhớ | Đã có ProtoNN |
| Chủ động chọn mẫu để giảm số nhãn đánh giá | Đã có Active Testing |
| Sử dụng bất đồng giữa nhiều mô hình để chọn nhãn | Đã có CODA và các phương pháp liên quan |
| Kiểm soát nhiều ràng buộc rủi ro | Đã có Pareto Testing |
| Phân tích ảnh hưởng của nén lên từng lớp | Đã có nghiên cứu trước |

Đặc biệt, tao tìm thấy một bản thảo mang tên *Certified Stopping for Active Model Selection*, được liệt kê đang trong quá trình phản biện ICLR 2027, có ý tưởng rất gần với cơ chế dừng sớm trên một tập đánh giá cố định của X1. [acceptodds](https://acceptodds.com/papers/iclr2027-60682?utm_source=chatgpt.com)

Tao chưa xác minh được toàn văn gốc do OpenReview yêu cầu xác minh trình duyệt. Vì vậy đây là cảnh báo về khả năng trùng ý tưởng, chưa đủ để kết luận hai phương pháp tương đương.

## 2. Phát hiện đáng chú ý từ chính dữ liệu của nhóm

Tao đã tính lại sự khác biệt giữa hai phương án.

- `dim` chỉ tìm số chiều phù hợp.
- `joint` tìm đồng thời số mẫu, cách chọn mẫu và số chiều.

| Mức giảm recall cho phép | Tiết kiệm thêm trung bình | Số lần joint nhẹ hơn | Trong đó đạt trên lô mới | Nhãn kiểm thêm trung bình |
|---|---:|---:|---:|---:|
| 2 điểm % | 0,00 điểm % | 0/15 | — | 44,7 |
| 5 điểm % | 1,66 điểm % | 2/15 | 0/2 | 58,6 |
| 10 điểm % | 3,06 điểm % | 7/15 | 6/7 | 94,2 |

Các giá trị được tính theo từng cặp cùng dataset, seed và ngưỡng, sử dụng cột `shared_q` cho chi phí kiểm nhãn. runs.csv

Có một hiện tượng đáng nghiên cứu hơn nữa.

### Ở ngưỡng 5 điểm phần trăm

Trong 13/15 lần hai phương pháp chọn cùng cấu hình, việc mở rộng tìm kiếm khiến tổng số nhãn cần kiểm tăng ròng 900 nhãn.

Hai lần còn lại tìm được cấu hình nhẹ hơn nhưng đều không đạt ngưỡng trên lô mới.

| Trường hợp | Giảm recall lớn nhất của dim | Giảm recall lớn nhất của joint |
|---|---:|---:|
| MNIST, seed 4 | 3,01 điểm % | 12,05 điểm % |
| CIFAR-10, seed 0 | 1,19 điểm % | 6,00 điểm % |



Đây là một quan sát rất đáng giá.

Nó gợi ý rằng việc mở rộng không gian tìm kiếm có thể:

- Tăng chi phí xác minh dù không thay đổi kết quả cuối cùng.
- Tìm được cấu hình tốt trên tập chọn nhưng không duy trì được chất lượng trên tập khác.
- Mang lại lợi ích khác nhau tùy theo mức suy giảm chất lượng được chấp nhận.

Hiện tượng overfitting trong model selection và selection bias đã được Cawley và Talbot nghiên cứu từ năm 2010. Vì vậy, nhóm cần kiểm tra xem hiện tượng quan sát được có thể được giải thích bằng lý thuyết đã có đến mức nào. [jmlr.org](https://www.jmlr.org/papers/volume11/cawley10a/cawley10a.pdf?utm_source=chatgpt.com#page=1)

## 3. Phân tích nguyên nhân có thể xảy ra

```mermaid
flowchart TD
    A["Mở rộng không gian cấu hình"] --> B["Nhiều ứng viên hơn"]
    B --> C["Nhiều bất đồng hơn"]
    B --> D["Nhiều cơ hội tình cờ đạt ngưỡng"]
    B --> E["Có thể tìm cấu hình nhẹ hơn"]

    C --> F["Tăng số nhãn cần kiểm"]
    D --> G["Nguy cơ trượt trên dữ liệu mới"]
    E --> H["Giảm dung lượng"]

    F --> I["Đánh đổi tổng thể"]
    G --> I
    H --> I
```

Đây là sơ đồ giả thuyết nguyên nhân. Mình chưa có bằng chứng để kết luận các quan hệ nhân quả này.

Thực nghiệm hiện tại còn một số biến gây nhiễu:

- `dim` có 4 cấu hình, `joint` có 20 cấu hình.
- Giảm mẫu đi kèm với thay đổi cách cân bằng lớp.
- Biểu diễn ảnh hiện tại còn đơn giản.
- Các seed có thể sử dụng lại ảnh.
- Số nhãn được tính bằng giả lập.
- Dung lượng được tính theo lý thuyết, chưa đo chi phí triển khai thực tế.

 X1_X2.html

Do đó, chưa thể kết luận giảm mẫu là nguyên nhân trực tiếp gây ra suy giảm chất lượng.

---

# XI. Năm Research Gap tiềm năng tao đề xuất cho nhóm

Sau khi phân tích vấn đề, tao sẽ phát triển thành năm hướng độc lập để tiếp tục rà soát.

## Gap 01. Khi nào việc mở rộng không gian tìm kiếm thực sự có lợi?

**Research Question**

> Under what conditions does joint prototype selection and dimensionality reduction provide sufficient storage savings to justify its additional validation cost?

Câu hỏi nghiên cứu:

Khi nào việc giảm đồng thời số mẫu và số chiều mang lại lợi ích đủ lớn để bù đắp chi phí xác minh?

### Giả thuyết

Lợi ích của việc tìm kiếm kết hợp phụ thuộc vào:

- Mức dư thừa dữ liệu.
- Cấu trúc phân bố từng lớp.
- Mức chồng lấn giữa các lớp.
- Số chiều nội tại.
- Ngưỡng suy giảm recall cho phép.

### Thực nghiệm

So sánh:

1. Chỉ giảm chiều.
2. Chỉ giảm mẫu.
3. Giảm đồng thời.
4. Giảm chiều trước, sau đó quyết định có giảm mẫu hay không.

Đóng góp tiềm năng là một quy tắc xác định khi nào nên mở rộng tìm kiếm.

---

## Gap 02. Mức độ bảo toàn thông tin có phản ánh mức độ bảo toàn quyết định không?

**Research Question**

> How does feature compression affect neighborhood structure and classification decisions across different image representations?

Các phương pháp cần khảo sát:

- PCA.
- Random projection.
- LDA.
- Autoencoder.
- Feature selection.

Đo đồng thời:

\[
R_{\text{neighbor}}=
\frac{1}{N}
\sum_{i=1}^{N}
\frac{|K_i\cap K'_i|}{k}
\]

Trong đó \(K_i\) và \(K'_i\) là tập k hàng xóm trước và sau biến đổi.

Đồng thời đo:

\[
R_{\text{decision}}=
\frac{1}{N}
\sum_{i=1}^{N}
\mathbb{1}(f(x_i)=f'(x_i))
\]

Từ đó kiểm tra:

- Giữ hàng xóm có giúp giữ quyết định không?
- Giữ quyết định có giúp duy trì độ chính xác không?
- Có thể dự đoán trước trường hợp suy giảm chất lượng không?

Lưu ý giữ nguyên quyết định của một mô hình yếu vẫn có thể giữ nguyên các lỗi của nó.

---

## Gap 03. Thứ tự thực hiện các phương pháp nén có quan trọng không?

**Research Question**

> How does the ordering of dimensionality reduction and prototype selection affect classification performance and resource efficiency?

```mermaid
flowchart TD
    A["Original Features"] --> B["PCA"]
    A --> C["Prototype Selection"]
    A --> D["Joint Optimization"]

    B --> E["Prototype Selection"]
    C --> F["PCA"]

    E --> G["Classification"]
    F --> G
    D --> G
```

Nếu gọi phép giảm chiều là \(D\) và phép chọn mẫu là \(S\), nhóm có thể khảo sát sự khác biệt giữa:

\[
S(D(X))
\]

và:

\[
D(S(X))
\]

Cần định nghĩa rõ PCA được fit lại trên tập con hay dùng cùng một cơ sở đã fit trước, vì đây là hai thiết kế thực nghiệm khác nhau.

Đóng góp tiềm năng là giải thích điều kiện mà thứ tự thực hiện ảnh hưởng đến hiệu năng.

Đây là hướng tao nghĩ dễ bắt đầu nhất để nhóm đào sâu về cơ chế.

---

## Gap 04. Phân bổ tài nguyên theo từng lớp

**Research Question**

> Can class-adaptive prototype budgets improve worst-class recall under a fixed memory budget?

Giả sử có 10 lớp và ngân sách 1.000 prototype.

Phương pháp đơn giản chia đều:

\[
n_c=100
\]

Nhưng các lớp có thể có độ đa dạng và mức chồng lấn khác nhau.

Có thể thử tối ưu:

\[
\max_{n_1,\ldots,n_C}
\min_c Recall_c
\]

Với:

\[
\sum_{c=1}^{C}n_c\le B
\]

Câu hỏi cần nghiên cứu là liệu có thể phân bổ tài nguyên dựa trên độ phức tạp của từng lớp để cải thiện chất lượng của lớp yếu nhất hay không.

Phải rà thêm literature về adaptive prototype allocation, class-balanced coresets, worst-group performance và class-aware compression.

---

## Gap 05. Chi phí lựa chọn mô hình có triệt tiêu lợi ích của mô hình nhẹ không?

**Research Question**

> When does the cost of selecting and validating a compressed classifier outweigh its deployment benefits?

Đây là hướng mang tính system engineering khá rõ.

Giả sử:

\[
C_{\text{total}}=
C_{\text{training}}+
C_{\text{selection}}+
C_{\text{validation}}+
N C_{\text{inference}}
\]

Một phương pháp nén yêu cầu thêm 1.000 giây xử lý ban đầu nhưng tiết kiệm 10 ms mỗi inference.

Điểm hòa vốn về thời gian:

\[
N_{\text{break-even}}=
\frac{1000}{0.01}=100000
\]

Phải thực hiện 100.000 lần inference mới bù được chi phí ban đầu.

Với hệ thống thường xuyên cập nhật dữ liệu, lợi ích thực tế có thể rất khác so với benchmark inference đơn thuần.

Nếu cần quy đổi cả nhãn, bộ nhớ và điện năng vào cùng hàm chi phí, nhóm phải xác định đơn vị và hệ số quy đổi có cơ sở, hoặc báo cáo chúng dưới dạng các mục tiêu riêng biệt.

---

# XII. Đánh giá năm hướng theo khả năng thực hiện

Đây là đánh giá sơ bộ của tao dựa trên dữ liệu, thời gian và năng lực hiện tại của nhóm. Mức độ mới vẫn phải được kiểm chứng thêm.

| Hướng | Khả thi | Chiều sâu | Rủi ro trùng nghiên cứu | Ưu tiên |
|---|---|---|---|---|
| G01. Khi nào nên mở rộng tìm kiếm | Cao | Cao | Trung bình–cao | 1 |
| G02. Bảo toàn thông tin và quyết định | Cao | Rất cao | Cao | 2 |
| G03. Thứ tự giảm chiều và chọn mẫu | Rất cao | Khá cao | Cao | 3 |
| G04. Phân bổ prototype theo lớp | Khá cao | Cao | Cao | 4 |
| G05. Chi phí toàn vòng đời | Cao | Cao | Trung bình–cao | 5 |

Tao nghiêng về việc sử dụng G01 làm câu hỏi chính, G02 và G03 làm hướng phân tích nguyên nhân.

Tuy nhiên, có một điều kiện quan trọng với G01. Nếu toàn bộ dữ liệu đánh giá đã có nhãn và việc truy cập nhãn không gây chi phí đáng kể, động cơ nghiên cứu về tiết kiệm nhãn sẽ yếu đi. Nhóm phải xác định rõ bối cảnh triển khai cần gán nhãn mới, hoặc chuyển trọng tâm sang chi phí tính toán và chất lượng quyết định.

---

# XIII. Giai đoạn 8. Thiết kế thí nghiệm để xác nhận Gap

Mỗi Research Gap cần có một thí nghiệm tối thiểu để kiểm tra khả năng tồn tại của hiện tượng.

## 1. Ma trận thực nghiệm đề xuất

| Thành phần | Các lựa chọn |
|---|---|
| Dataset | MNIST, Fashion-MNIST, CIFAR-10, CIFAR-100 |
| Feature | Raw pixel, HOG, CNN embedding, ViT embedding |
| Reduction | None, PCA, Random Projection |
| Selection | None, Random, Farthest-point, phương pháp prototype phù hợp |
| Classifier | k-NN, Linear SVM, Logistic Regression |
| Quality | Accuracy, macro-F1, worst-class recall |
| Geometry | Neighborhood preservation, distance distortion |
| Decision | Agreement, số quyết định đúng chuyển thành sai |
| Resource | Memory, latency, selection time, số nhãn |
| Robustness | Nhiều lần chia dữ liệu, nhiễu, mất cân bằng |

Không cần chạy toàn bộ tích Descartes ngay từ đầu. Làm từng nhóm thí nghiệm để cô lập nguyên nhân.

## 2. Thiết kế Ablation Study

| ID | Thí nghiệm | Mục đích |
|---|---|---|
| E0 | Original | Thiết lập baseline |
| E1 | PCA only | Cô lập ảnh hưởng giảm chiều |
| E2 | Prototype only | Cô lập ảnh hưởng giảm mẫu |
| E3 | PCA → Prototype | Kiểm tra tương tác theo thứ tự thứ nhất |
| E4 | Prototype → PCA | Kiểm tra tương tác theo thứ tự thứ hai |
| E5 | Joint search | Đánh giá lợi ích tìm kết hợp |
| E6 | Adaptive search | Đánh giá phương pháp đề xuất |
| E7 | Equal-size candidate grids | Cô lập ảnh hưởng của số ứng viên |
| E8 | Strong existing baseline | Kiểm tra giá trị so với nghiên cứu trước |

## 3. Kiểm soát tính hợp lệ

Nhóm cần đảm bảo:

- Fit PCA và các phép biến đổi học được trên tập huấn luyện.
- Tách tập lựa chọn cấu hình và tập kiểm tra cuối.
- Có tập xác nhận mới nếu đã sử dụng kết quả test để phát triển giả thuyết.
- So sánh trên cùng cách chia dữ liệu.
- Kiểm soát ngân sách bộ nhớ và số ứng viên.
- Báo cáo trung bình, trung vị, độ phân tán và khoảng tin cậy phù hợp.
- Báo cáo cả trường hợp thất bại.
- Không coi các lần chạy dùng lại dữ liệu là những bộ dữ liệu độc lập.
- Phân biệt ý nghĩa thống kê và ý nghĩa thực tế.

---

# XIV. Phân chia công việc cho nhóm ba người

Theo cách m đã chốt trước đó, m làm toàn bộ bản nền, hai bạn còn lại đào sâu từng phần và sau đó cả ba thảo luận. Literature_review_29-12_v4.md

Tao sẽ tổ chức như sau.

| Công việc | Đức | A | B |
|---|---|---|---|
| Tổng quan lịch sử phân loại ảnh | Chính | Bổ sung | Bổ sung |
| Data và preprocessing | Chính | Hỗ trợ | |
| Feature extraction | Review toàn bộ | Đào sâu | |
| Feature selection và reduction | Review toàn bộ | Đào sâu | |
| Classification | Review toàn bộ | | Đào sâu |
| Decision mechanism | Review toàn bộ | | Đào sâu |
| Interaction giữa các stage | Chính | Phản biện | Phản biện |
| Research Gap | Tổng hợp | Đề xuất | Đề xuất |
| Novelty verification | Chính | Tìm phản ví dụ | Tìm công trình tương đương |
| Experiment design | Chính | Review | Review |

### Mỗi thành viên phải bàn giao

- Một bảng Paper Extraction.
- Một bảng so sánh phương pháp.
- Những giả định quan trọng của các thuật toán.
- Những hạn chế có bằng chứng.
- Các trường hợp phản ví dụ.
- Ít nhất hai candidate research gap theo đề xuất quản lý của nhóm.
- Paper gần nhất có khả năng bác bỏ từng gap.
- Một thí nghiệm tối thiểu để kiểm chứng.

Khi tổng hợp, m đối chiếu các đầu ra theo vấn đề nghiên cứu, tránh ghép nguyên văn ba bản review riêng biệt.

---

# XV. Mẫu quản lý một Research Gap hoàn chỉnh

Đây là mẫu tao khuyên m sử dụng xuyên suốt quá trình nghiên cứu.

| Field | Nội dung minh họa |
|---|---|
| Gap ID | G01 |
| Research domain | Supervised Image Classification |
| Pipeline stage | Feature Reduction × Prototype Selection × Validation |
| Existing knowledge | Có thể nén k-NN bằng giảm chiều và prototype |
| Existing methods | PCA, ProtoNN, Active Testing, Pareto Testing |
| Observed problem | Chi phí xác minh tăng trong khi lợi ích dung lượng hạn chế |
| Evidence | Thực nghiệm trên ba dataset, 15 cặp so sánh mỗi ngưỡng |
| Suspected root cause | Search space, cấu trúc dữ liệu, selection bias |
| Research Gap | Thiếu bằng chứng về điều kiện đáng mở rộng tìm kiếm trong phạm vi đã rà |
| Research Question | Khi nào joint search đáng thực hiện? |
| Hypothesis | Cấu trúc đặc trưng và mức suy giảm cho phép dự báo được lợi ích |
| Proposed method | Adaptive search |
| Closest prior work | ProtoNN, CODA, Pareto Testing và các nghiên cứu liên quan |
| Baseline | Dim-only, joint, subset-only |
| Independent variables | Dimension, prototype count, candidate count |
| Dependent variables | Storage, labels, recall, latency |
| Controlled variables | Data split, feature, classifier, budget |
| Falsification | Không dự báo được lợi ích hoặc không vượt baseline đơn giản |
| Expected contribution | Xác định điều kiện áp dụng và đánh đổi |
| Novelty status | Chưa xác nhận |
| Current status | G1, đang tiến tới G2 |

---

# XVI. Từ giờ đến buổi báo cáo thứ Ba 29/12/2026

Vì hôm nay là thứ Bảy 26/12, tao nghĩ mục tiêu phù hợp cho buổi báo cáo lần này là hoàn thành nền tảng literature review và đưa ra được những gap có cơ sở để thảo luận với thầy.

| Ngày | Nội dung | Đầu ra |
|---|---|---|
| 26/12 | Phân rã pipeline, xác định phạm vi, rà phương pháp nền tảng | Knowledge map và Paper Matrix |
| 27/12 | Đọc công trình gần nhất, phân tích giả định và tương tác | Evidence Matrix và danh sách gap |
| 28/12 sáng | Tìm kiếm phản ví dụ và công trình tương đương | Novelty Matrix |
| 28/12 chiều | Tổng hợp kết quả của A và B, rà dữ liệu thực nghiệm | 2–3 gap có cơ sở |
| 28/12 tối | Thảo luận cả nhóm, chuẩn bị phản biện | Research Questions và thiết kế thí nghiệm |
| 29/12 | Báo cáo và nhận định hướng của giảng viên | Chốt hướng cần tiếp tục kiểm chứng |

---

# XVII. Kết luận của tao về hướng nghiên cứu của m

Tao nghĩ m nên duy trì tư duy phân tích toàn bộ hệ thống hiện tại, sau đó bổ sung ba tầng phân tích sâu hơn.

```mermaid
flowchart TD
    A["Hiểu từng thuật toán"] --> B["Hiểu giả định và hàm mục tiêu"]
    B --> C["Hiểu thông tin được giữ và bị mất"]
    C --> D["Hiểu tương tác giữa các giai đoạn"]
    D --> E["Phát hiện hiện tượng chưa giải thích"]
    E --> F["Đối chiếu nghiên cứu đã có"]
    F --> G["Xác định kiến thức còn thiếu"]
    G --> H["Thiết kế phép kiểm chứng"]
    H --> I["Đóng góp khoa học"]
```

Câu hỏi tao muốn m giữ xuyên suốt khi đọc bất kỳ paper nào là:

> **Phương pháp này đã giải quyết được điều gì, dựa trên giả định nào, phải đánh đổi cái gì, và điều gì sẽ xảy ra khi giả định đó không còn đúng?**

Với riêng đề tài hiện tại, tao đánh giá hướng có tiềm năng nhất là nghiên cứu **mối quan hệ giữa thông tin biểu diễn, cấu trúc dữ liệu, quyết định phân loại và chi phí tính toán**.

Nó cho phép nhóm bắt đầu bằng PCA và k-NN để phân tích cơ chế, sau đó mở rộng sang CNN, ViT, adaptive inference và Edge AI nếu bằng chứng ủng hộ.

Hiện tại nhóm đã có những quan sát thực nghiệm đáng nghiên cứu. Việc còn thiếu là xác minh tính mới, cô lập nguyên nhân và chứng minh những hiện tượng đó có thể tái lập. Đó mới là phần cần ưu tiên trước khi chốt thuật toán đề xuất. đây là những gì đã bàn ( m bỏ vào folder task đi) và ghi đúng ngày là 26/12/2026 nhé và sau đó re - review lại cho t nhé và dựa vào rules và những gì đã làm thì t chưa đọc ngày hôm qua nên hôm nay m tiếp tục adds thêm vào nhé chứ đừng xoá gì cả nhé và đồng thời áp dụng quy trình vào cả 5 gap vừa đề xuất tìm gg scholar đọc paper gốc rồi đối chiếu những cách tiếp cận đã có người làm cái nào thực sự mới và khả thi cũng như đối chiếu với cả hiện tại trong việc xử lý so với vấn đề hay được state lên ấy nghiên cứu đi nhé gô tức là dựa trên quá khứ xem cách ngta tìm gap apply tương tự và apply thử xem và phải apply dựa trên toàn bộ context ở đây gọi là môi trường tạo ra ví dụ em thấy cái này nó chỉ apply được cho 1 số trường hợp, vì sao lại thế thế trường hợp này k áp dụng được thì sử dụng gì đã có state lên chưa? nếu chưa thì laov ào làm và có nghiên cứu với vấn đề này tương tự có ng làm rồi nma trả hiệu quả ntn nếu khả thi thì làm k khả thi thì kiếm cái khác kiểu kiểu thế

---

## Tin nhắn 2 · 26/12/2026

search ở repo hiện tại ấy đừng dựa vào gg drive nhé

---

## Tin nhắn 3 · 26/12/2026

k xài co chat nhé

---

## Tin nhắn 4 · 26/12/2026

thì m vào arxiv tìm ấy

---

## Tin nhắn 5 · 26/12/2026

ok m ghi toàn bộ câu hỏi và toàn bộ context từ câu hỏi ra đi ghi lại phát để t review [@Ponytail](plugin://ponytail@ponytail)  và [@Egm](plugin://egm@egm)  cũng như [@Engineering-Suite-Research](plugin://engineering-suite-research@openai-curated-remote)
