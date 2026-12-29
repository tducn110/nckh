# Research gap là gì? Từ một quan sát đến câu hỏi đáng nghiên cứu

**26/12/2026 · Supervised Image Classification · Bản để thảo luận trước ngày 29/12**

> **Research gap là phần bằng chứng còn thiếu hoặc chưa đủ sức thuyết phục để đi đến kết luận cho một câu hỏi cụ thể.** Khi mô tả một gap, cần nói được kết luận nào còn bỏ ngỏ, trong điều kiện nào, và vì sao những bằng chứng tốt nhất hiện có vẫn cho phép nhiều câu trả lời.

Đây là cách diễn đạt theo [Robinson, Saldanha & McKoy, AHRQ 2011, *Background*](https://www.ncbi.nlm.nih.gov/books/NBK62483/). Các tác giả phân biệt thêm **research need**. Khoảng trống này cản trở ai đưa ra quyết định gì? Báo cáo gốc bàn về y tế. Phần dưới vận dụng cách hỏi đó vào CS. [Phụ lục nguồn](nguon-phuong-phap.md) ghi xuất xứ và giới hạn.

**Ví dụ ngay trong đề tài.** Giả sử đã biết cách nén k-NN từ 120 xuống 90 KiB. Nếu thiết bị chỉ chứa được 100 KiB, kết quả ấy có thể thay đổi quyết định triển khai. Nếu thiết bị chứa được 150 KiB, cả hai cấu hình đều vừa. Nếu chỉ chứa được 80 KiB, cả hai đều quá lớn. Vẫn cùng một mức tiết kiệm 30 KiB, nhưng giá trị của nó đối với quyết định “có vừa máy hay không?” thay đổi theo môi trường. Đó là lý do phải ghi điều kiện ngay trong câu hỏi nghiên cứu. Các số trên chỉ để minh họa, 1 KiB = 1.024 byte.

## 1. Xác định chính xác điều mình chưa biết

Có ba câu hỏi nên viết trước khi đặt tên cho thuật toán.

1. **Cộng đồng đã biết đến đâu?** Có phương pháp, định lý hay thực nghiệm nào giải quyết được vấn đề trong một môi trường xác định?
2. **Muốn ra quyết định, ta còn cần biết gì?** Điều gì thay đổi nếu câu trả lời là có, là không, hay chỉ đúng ở một số điều kiện?
3. **Vì sao chưa thể dùng ngay bằng chứng hiện có?** Chỉ ra giả định, đối chứng, đại lượng đo hoặc độ bất định cụ thể đang giới hạn kết luận.

Nếu câu trả lời thứ ba chỉ là “mình chưa thấy bài nào”, việc cần làm tiếp là tìm kiếm. Nếu có đủ bằng chứng cho kết luận nhưng ứng dụng của nhóm thiếu code hoặc thiếu dữ liệu, việc cần làm là triển khai hoặc thu thập dữ liệu. Nếu có hai lời giải thích cùng phù hợp với số liệu và chúng dẫn tới hai quyết định khác nhau, hãy thiết kế phép kiểm giúp phân biệt chúng.

### Cùng một đề tài, mỗi thành phần làm một việc

| Thành phần | Câu trả lời trong X1 × X2 |
|---|---|
| Research problem | Muốn lưu ít byte nhưng vẫn nhận đúng từng lớp, trong khi kiểm nhãn có thể tốn công. |
| Observation | Theo bản thảo luận, ở ngưỡng 5 pp, hai lần chọn cấu hình nhẹ hơn đều trượt trên lô mới. |
| Limitation | So sánh 4 với 20 cấu hình đồng thời thay số ứng viên và cách chọn mẫu. Chưa tách được hai tác động. |
| Candidate gap | Trong các nguồn đã rà, chưa đủ bằng chứng để biết khi nào cơ hội tìm thêm cấu hình phù hợp bù được khó khăn khi chọn cấu hình từ số nhãn hữu hạn. |
| Research need | Người quyết định phát hành cần biết có nên chi thêm công xác minh trước khi đóng gói model. Bối cảnh này còn cần xác nhận với người sử dụng. |
| Research question | Giữ cùng ngân sách nhãn, mở rộng từ giảm chiều sang cả giảm mẫu có làm tăng tỷ lệ chọn được cấu hình vừa giới hạn bộ nhớ và đạt yêu cầu từng lớp trên lô độc lập? |
| Hypothesis | Lợi ích tập trung ở các lô mà giảm chiều đơn thuần khó đáp ứng giới hạn byte, trong khi nhiều mẫu cùng lớp có thể thay thế nhau. |
| Method | So các tập ứng viên cố định, đo riêng cơ hội có sẵn và khả năng chọn trúng. |
| Novelty | Phải đối chiếu xem cách phân tích hoặc kết quả về điều kiện chuyển từ có lợi sang bất lợi đã được công bố đến đâu. |
| Contribution | Sau kiểm chứng, có thể là giới hạn áp dụng, một phản ví dụ, hoặc quy tắc chọn đã vượt baseline. |

**Điểm quan trọng khi viết đề cương.** Có thể đặt câu hỏi trước rồi mới biết nguyên nhân. Nếu nguyên nhân đã được chứng minh trước, phần cần nghiên cứu có thể chỉ còn phạm vi áp dụng hoặc hiệu quả can thiệp. Nếu chưa biết nguyên nhân, viết nó vào hypothesis và nêu ít nhất một giải thích cạnh tranh.

## 2. Vì sao đã có nhiều paper mà vẫn có thể thiếu bằng chứng?

[Bốn lý do trong framework của Robinson và cộng sự](https://pubmed.ncbi.nlm.nih.gov/21937195/) giúp quyết định **cần loại bằng chứng nào tiếp theo**. Các ví dụ CS dưới đây do nhóm vận dụng.

| Lý do | Dấu hiệu trong đề tài | Cần bổ sung gì? |
|---|---|---|
| **Insufficient or imprecise information** | Chỉ hai cặp nhẹ hơn ở 5 pp. Một ảnh có thể làm một lớp nhỏ đổi trạng thái đạt/trượt. | Nêu mẫu số, số nguồn độc lập, khoảng bất định và mức chênh tối thiểu có ích. |
| **Biased information** | Dùng kết quả test để sửa quy tắc rồi tiếp tục báo chính test ấy, hoặc chọn ảnh khó để mở nhãn rồi tính trung bình thô. | Lô xác nhận độc lập, lưu xác suất chọn mẫu nếu dùng estimator cần trọng số. |
| **Inconsistency or unknown consistency** | Các phép thử tương đương cho kết luận khác nhau, hoặc mới có một nguồn nên chưa biết khả năng lặp lại. | Khóa cùng protocol và tìm biến điều tiết. Hai bài khác task chưa đủ để gọi là mâu thuẫn. |
| **Not the right information** | Paper báo số phép tính, nhóm cần byte thực. Paper đo accuracy trung bình, nhóm cần mức mất recall lớn nhất. | Đo đúng đại lượng có thể làm thay đổi quyết định. |

[Tám hướng trong bản bàn](../task2612_2/cau-hoi-goc.md#L78) giúp chọn nơi quan sát. Chẳng hạn, cùng một XG01 có thể liên quan **integration** giữa tạo và chọn cấu hình, **evaluation** khi thiếu số liệu từng lớp và **practical** khi chưa đo byte. Ba nhãn này cùng mô tả một vấn đề. Bốn lý do phía trên giúp giải thích vì sao kết luận còn yếu.

### Ba lớp bằng chứng cần giữ riêng

- **Thiếu trong repo.** Chưa có `runs.csv` và `X1_X2.html` để tái tính 225 dòng. Việc này làm giảm khả năng kiểm chứng quan sát của nhóm.
- **Thiếu trong một paper.** Một tác giả có thể chủ động chỉ đo average accuracy vì đó là mục tiêu của bài. Muốn nói về worst-class recall phải tìm tiếp các công trình đo trực tiếp.
- **Thiếu trong phạm vi literature đã rà.** Sau khi tìm cả tên khác, phương pháp tương đương, bài dẫn trước và bài trích dẫn sau, vẫn phải chỉ ra mảnh bằng chứng nào thiếu và việc thiếu đó ảnh hưởng gì. Đây là mức phù hợp để viết một nhận định có giới hạn về gap.

Với câu hỏi lý thuyết, khoảng trống có thể là một điều kiện cần, một chứng minh hoặc một phản ví dụ. Khi đó giá trị nằm ở kết luận khoa học có thể thay đổi. Với câu hỏi thực nghiệm của nhóm, cần xác định thêm người sử dụng và chi phí của một quyết định sai.

## 3. Đọc lịch sử để tìm cơ chế, rồi tìm cách bác bỏ

### 3.1. Từ một kết quả đẹp đến câu hỏi khác

Trong [P06-C1, Csurka et al., Tables 1–2](../../topics/02_datasets_and_evaluation/datasets.md), đổi từ Naive Bayes sang linear SVM làm overall error giảm từ 28% xuống 15%. Cùng lúc, phone recall giảm từ 70% xuống 55%. Một người chỉ quan tâm tổng số dự đoán đúng và một người cần phát hiện điện thoại có thể chọn hai model khác nhau.

Từ đây có một cách đặt câu hỏi có thể áp dụng lại. Tìm **hai quyết định khác nhau mà cùng một bảng kết quả cho phép**. Xác định đại lượng bị bỏ sót, tìm nghiên cứu đã đo đại lượng ấy, rồi hỏi phần còn lại có đủ sức đổi quyết định hay chỉ làm bảng báo cáo chi tiết hơn.

Trong repo, [VIBES](../../topics/03_model_selection_and_research_gaps/vibes-ties.csv) có 12/24 nhóm đồng hạng ở validation, riêng k-NN là 2/4 nhóm. [Phép kiểm đã chạy lại](../task2612/check.py) cho thấy độ rộng test accuracy lớn nhất trong các nhóm k-NN là 4,3889 pp. Đó là tín hiệu về việc chọn giữa nhiều model đồng hạng. Bảng này không có prediction từng ảnh để tính mức mất recall từng lớp và cũng không phải dữ liệu X1 × X2.

### 3.2. Đọc paper gần nhất theo đúng câu mà nó trả lời

| Paper và vị trí | Phần đã giải quyết | Điều kiện cần đối chiếu trước khi áp dụng |
|---|---|---|
| [ProtoNN, ICML 2017, Table 2 và Remark 1](https://proceedings.mlr.press/v70/gupta17a/gupta17a.pdf) | Học projection và prototype trong giới hạn model size. Đã có hướng dẫn thu hẹp tham số theo số lớp và dung lượng. | Prototype học được có thể khác mẫu thật được giữ trong bank. Số byte, cách dự đoán và chi phí tìm cấu hình cần quy về cùng cách tính. |
| [ALT-MAS, 2021, §3.4 và Fig. 1](https://arxiv.org/pdf/2104.04999#page=4) | Active testing cho nhiều metric, gồm metric theo lớp. Trong các phép so sánh với BALD, tác giả báo lợi thế rõ ở per-class metric trên M-MNIST. | Mỗi tổ hợp trong phần này lặp ba lần. Độ chính xác của ước lượng cho model đang kiểm và xác suất chọn đúng cấu hình nhẹ nhất là hai outcome riêng. |
| [Pareto Testing, Eqs. 7–9 và Fig. 5](https://arxiv.org/pdf/2210.07913#page=7) | Tối ưu cost dưới nhiều ràng buộc, có cả kiểm soát theo lớp. | Phần kiểm soát theo lớp dùng positive part. Ví dụ MNLI tính compute của Transformer. Cần đối chiếu với mức giảm ròng và byte của k-NN. |
| [Xu et al., Assumption 1, Definition 1, §4.2](https://arxiv.org/pdf/2406.10490#page=4) | Kết hợp active labeling với risk control còn hiệu lực qua các thời điểm dừng. Thí nghiệm ImageNet kiểm miscoverage của prediction set. | Cần họ tham số có tính đơn điệu và các giả định về dữ liệu. Cấu hình nhỏ hơn theo byte có thể tốt hơn ở lớp này và kém hơn ở lớp khác. |
| [Kuboyama, Table 1](https://arxiv.org/pdf/2609.18622#page=14) | Tách số nhãn tối thiểu đủ chứng minh winner khỏi số nhãn thực sự đọc để tìm ra winner trên fixed pool. | Kết quả cho AUGRC phụ thuộc thứ hạng confidence. Chuyển sang recall theo lớp cần kiểm lại điều kiện dừng và mẫu số. |
| [Prediction-Powered Active Testing, §2, Fig. 4 và App. D.4](https://arxiv.org/pdf/2607.08347#page=35) | Dùng dự báo phụ để giảm variance khi ước lượng test-pool risk. Tác giả tách ảnh hưởng của estimator và acquisition. | Nếu surrogate kém calibration, trọng số có thể bất ổn và kết quả thua random. Phải tính dữ liệu dùng cho surrogate và giữ random làm baseline. |

Qua đối chiếu trên, ba phát biểu rộng “chưa có ai nén đồng thời”, “chưa có ai kiểm nhiều metric bằng ít nhãn” và “chưa có ai kiểm soát rủi ro theo lớp” đều có tiền lệ trực tiếp. Câu hỏi hẹp hơn là **giá trị của việc thêm ứng viên khi chính khả năng xác minh bị giới hạn**. Vẫn phải kiểm [bản thảo Certified Stopping](https://openreview.net/forum?id=n7HVyAoPNh) và các công trình tương đương. Chưa xác nhận novelty.

### 3.3. Từ tiếng Anh dễ bỏ qua khi skim

| Cụm từ | Nghĩa trong lập luận này |
|---|---|
| **For a given question** | Chỉ đánh giá bằng chứng đủ hay thiếu sau khi xác định câu hỏi và phạm vi. |
| **Under what conditions** | Kết quả cần chỉ ra khi nào tác dụng xuất hiện, biến mất hoặc đảo dấu. |
| **Expected proportion** | Ràng buộc tỷ lệ mở nhãn theo kỳ vọng. Có thể khác giới hạn cứng q nhãn mỗi lần chạy. |
| **Anytime-valid** | Mức bảo đảm vẫn có hiệu lực khi xem xét nhiều thời điểm theo các giả định của phương pháp. |
| **Fixed pool** | Chỉ các ảnh đã đóng băng. Cần bằng chứng riêng cho lô tương lai. |
| **Per-class** | Tính theo từng nhãn thật. Trung bình qua lớp và giá trị thấp nhất qua lớp có thể dẫn đến lựa chọn khác nhau. |
| **Positive part** | Lấy phần dương của chênh lệch trên từng ảnh trước khi tính trung bình. Cấu hình mới sửa một lỗi cũ sẽ không bù cho một lỗi mới trong phép đo này. |

## 4. Phân tích xuyên suốt XG01 bằng một ví dụ có thể tính tay

### 4.1. Quyết định nào là mục tiêu?

Theo [mục X của câu hỏi gốc](../task2612_2/cau-hoi-goc.md#L773), **X2** tạo các cấu hình, **X1** mở dần nhãn để chọn cấu hình ít byte nhất thỏa điều kiện. `dim` thay số chiều. `joint` còn thay số mẫu và cách chọn mẫu. Ký hiệu X1, X2 trong [ví dụ factorial](../task2612_2/cau-hoi-goc.md#L675) chỉ dùng minh họa tương tác.

Hai câu hỏi dưới đây cùng hợp lý. Nhóm phải ghi rõ đang trả lời câu nào.

| Câu hỏi | Khi nào có thể dừng? | Cần báo cáo |
|---|---|---|
| **Tìm cấu hình nhẹ nhất** theo mục tiêu X1 ban đầu | Khi đã xác nhận một cấu hình đạt và loại được mọi cấu hình xếp trước nó theo byte và tie-breaking, nếu yêu cầu exact trên pool. | Byte nhỏ nhất khả thi, chênh với lựa chọn khi có đủ nhãn, nhãn đã mở và số lần chưa thể kết luận. |
| **Tìm một cấu hình vừa máy** theo câu hỏi ứng dụng đề xuất | Khi đã xác nhận được một cấu hình đạt và vừa trần B. | Tỷ lệ thành công trong ngân sách q, tỷ lệ trượt trên lô mới, chi phí kiểm. |

Nếu chưa có trần B do ứng dụng đặt ra, giữ câu hỏi **nhẹ nhất** và báo trade-off theo q. Nếu thêm B để phân tích độ nhạy, ghi rõ đó là kịch bản giả định. Việc dùng B thay mục tiêu ban đầu sẽ làm thay đổi cả baseline và quy tắc dừng.

### 4.2. Làm rõ yêu cầu chất lượng

Trong ví dụ này, mỗi ảnh có một nhãn thật. Với lớp c, định nghĩa $R_c(f)$ là số ảnh thật thuộc c mà model f dự đoán đúng chia cho số ảnh thật thuộc c. So candidate f với baseline $f_0$ trên cùng ảnh.

- **Mức mất recall lớn nhất** là $D(f)=\max_c [R_c(f_0)-R_c(f)]$. D ≤ 0,05 nghĩa là từng lớp mất tối đa 5 điểm phần trăm (pp). Nếu thiếu ảnh của một lớp cần kiểm thì ghi chưa đủ bằng chứng.
- **Worst-class recall** là $W(f)=\min_c R_c(f)$. Chỉ số này cho biết mức tuyệt đối của lớp yếu nhất.
- **Tỷ lệ mất dự đoán đúng cũ** ở một lớp chỉ đếm đúng→sai trên tất cả ảnh thật của lớp. Với 100 ảnh, 8 đúng→sai và 4 sai→đúng, mức giảm ròng là 4 pp nhưng tỷ lệ mất đúng cũ là 8%. [Pareto Testing, Eq. 8](https://arxiv.org/pdf/2210.07913#page=7) dùng đại lượng có positive part này.

Nếu baseline có recall 40% ở một lớp thì giữ mức giảm dưới 5 pp vẫn có thể để lớp đó ở 35%. Một ứng dụng có yêu cầu tuyệt đối cần thêm điều kiện cho W. Phải kiểm định nghĩa cột trong dữ liệu gốc trước khi gán D cho số liệu của nhóm.

### 4.3. Một bảng, ba môi trường, ba cách kết luận

**Ví dụ giả định.** Bảng dưới mô tả cùng một lần đánh giá với đủ nhãn. Hai cột mức mất recall tính trên hai lô khác nhau. Đặt ngưỡng τ = 5 pp. Các chữ A–D là tên cấu hình trong ví dụ.

| Cấu hình | Tập ứng viên | Dung lượng | Mất lớn nhất trên selection | Mất lớn nhất trên lô mới |
|---|---|---:|---:|---:|
| A | dim và joint | 120 KiB | 1 pp | 2 pp |
| B | dim và joint | 105 KiB | 4 pp | 4 pp |
| C | Chỉ joint | 90 KiB | 4 pp | 5 pp |
| D | Chỉ joint | 75 KiB | 5 pp | 9 pp |

**Câu hỏi thứ nhất.** Nếu biết toàn bộ nhãn selection, thuật toán tối thiểu byte sẽ chọn gì? Dim chọn B, joint chọn D. Tiết kiệm 30 KiB. Trên lô mới, B vẫn đạt, D trượt. Kể cả đọc hết nhãn selection, việc chuyển sang lô khác vẫn có thể làm thay đổi kết quả.

**Câu hỏi thứ hai.** Nếu biết nhãn lô mới sau khi thí nghiệm đã kết thúc, tập nào thực sự có cấu hình vừa máy và đạt recall?

| Trần bộ nhớ | dim có lựa chọn? | joint có lựa chọn? | Điều học được |
|---|---|---|---|
| 110 KiB | Có B | Có B và C | Mở rộng có thể giảm thêm byte, trong khi dim đã đủ để triển khai. |
| 100 KiB | Không | Có C | X2 tạo ra một cơ hội có giá trị. X1 chọn D theo selection nên bỏ lỡ cơ hội ấy. |
| 80 KiB | Không | Không | Ngay cả đọc hết nhãn cũng không tạo ra ứng viên đạt. Cần đổi cách tạo candidate hoặc xem lại giới hạn. |

Cột hậu kiểm dùng nhãn lô mới chỉ để phân tích khi đã khóa mọi lựa chọn. Nếu nhìn bảng rồi sửa policy để chọn C, lô này trở thành dữ liệu phát triển. Cần một lô xác nhận khác.

**Câu hỏi thứ ba.** Chỉ biết rằng joint nhẹ hơn và trượt trên lô mới, có thể kết luận vì sao không? Tại 100 KiB và 80 KiB, biểu hiện bên ngoài giống nhau. Ở 100 KiB có ứng viên phù hợp bị bỏ lỡ. Ở 80 KiB toàn bộ tập ứng viên đều không đạt. Hai chẩn đoán dẫn tới hai việc phải làm khác nhau. Muốn phân biệt, cần prediction của cả những candidate **không được chọn**.

### 4.4. Tách lợi ích của X2 khỏi phần bỏ lỡ khi chọn

Đây là phép phân tích đề xuất cho câu hỏi **vừa máy**, chưa phải kết quả thực nghiệm của nhóm. Trên mỗi lần chọn đã ghép cặp, với tập ứng viên G và cùng q, B, τ, ghi ba biến nhị phân.

- $A_G=1$ nếu trong G tồn tại ít nhất một cấu hình vừa B và đạt D ≤ τ trên lô mới. Chỉ biết sau hậu kiểm đủ ứng viên.
- $S_G=1$ nếu policy thực sự chọn được cấu hình như vậy trong q nhãn selection. Hết ngân sách mà chưa chọn thì ghi 0 và lưu riêng lý do.
- $M_G=A_G-S_G$ bằng 1 khi có cơ hội nhưng bỏ lỡ. Luôn có $S_G\le A_G$ nếu policy chỉ được chọn trong G.

Lấy trung bình trên cùng các lần chọn, ký hiệu Δ là trung bình của joint trừ trung bình của dim. Khi đó

$$
\Delta S = \Delta A - \Delta M.
$$

Đây là hệ quả của định nghĩa. Nếu joint chứa nguyên vẹn mọi candidate của dim, với cùng dự đoán, cùng lô và cùng tiêu chí, $\Delta A\ge 0$. Dấu của $\Delta S$ vẫn có thể âm.

**Tính thử.** Trong 10 lần chọn giả định, dim có ứng viên đạt 5 lần và chọn trúng 4 lần. Joint có ứng viên đạt 8 lần và chọn trúng 3 lần. Cơ hội tăng 30 pp, phần bỏ lỡ tăng từ 1/10 lên 5/10, tức 40 pp. Tỷ lệ thành công cuối cùng giảm 10 pp. Nếu chỉ nhìn số lần có cấu hình phù hợp, nhóm sẽ đánh giá quá cao phương án mở rộng.

M gồm cả việc hết q, sai số ước lượng, chọn theo tiêu chí khác và sự khác biệt giữa hai lô. Để phân tách thêm, chạy đối chứng biết toàn bộ nhãn **selection** trên cùng G, khóa policy và đánh giá cả hai lựa chọn trên lô mới. Nếu hai policy chọn cùng model và cùng trượt, mở thêm nhãn selection theo quy tắc đó không sửa được lần trượt này. Cần kiểm lô, objective hoặc độ ổn định. Đối chứng đủ nhãn selection vẫn có thể thua policy ít nhãn trên một lô mới cụ thể.

### 4.5. Áp dụng vào số nhóm đã nêu

[Phần trao đổi ban đầu](../task2612_2/cau-hoi-goc.md#L801) mô tả 15 cặp mỗi ngưỡng. [Review trước](../task2612/review.md#L33) ghi rõ tình trạng dữ liệu.

| Quan sát do người dùng cung cấp | Kết luận cho phép | Còn thiếu để trả lời XG01 |
|---|---|---|
| 2 pp, 0/15 cặp nhẹ hơn | Trong mẫu quan sát, chưa thấy tiết kiệm thêm ở ngưỡng này. | Toàn bộ candidate có cùng thất bại, hay xác minh chưa đủ? |
| 5 pp, 2/15 nhẹ hơn, cả hai trượt lô mới | Có lý do hậu kiểm hai lần này. | Có candidate khác như C đạt hay không? Không thể ước lượng ổn định từ hai ca. |
| 10 pp, 6/7 cặp nhẹ hơn đạt | Trong tất cả cặp, 6/15 vừa nhẹ hơn vừa đạt. | Chưa biết số lần chỉ joint vừa trần B. Chưa biết dim ở cùng cặp đạt ra sao. |

6/7 trả lời câu hỏi có điều kiện “trong những lần nhẹ hơn”. 6/15 dùng mọi lần so sánh. Cả hai đều chưa đo $\Delta S$. Tăng τ sau khi nhìn các con số sẽ thay chính yêu cầu chất lượng. Muốn khẳng định joint hữu ích ở 10 pp cần lý do chấp nhận mức mất đó từ ứng dụng.

**Một giả thuyết cụ thể về chi phí mở nhãn.** Đã biết 19 ảnh thật của một lớp và có một lần mất ròng. Còn một ảnh mà hai model dự đoán giống nhau. Nếu ảnh thuộc lớp đó, tỷ lệ mất là 1/20 = 5%. Nếu thuộc lớp khác, tỷ lệ là 1/19 ≈ 5,26%. Một ảnh không có disagreement vẫn có thể quyết định đạt hay trượt. Nếu biết chính xác tổng số ảnh mỗi lớp ngay từ đầu, bất định mẫu số này biến mất. Đây là một điều kiện kiểm được của bài toán, chưa phải phát hiện mới trong literature.

Thử cùng prediction và cùng thứ tự query ở hai chế độ biết hoặc chưa biết class totals. Chỉ dùng totals được phép biết trước trong setting thực. Nếu dùng histogram từ nhãn ẩn, ghi đó là đối chứng có thêm thông tin. Sau đó mới đổi cách chọn ảnh để đo hiệu quả acquisition. Cách tách này cho biết nên cải thiện information, stopping hay acquisition.

## 5. Đưa cả năm hướng qua cùng một phép phản biện

### XG01 · Có đáng mở rộng search?

- **Đã biết.** Có thể nén đồng thời và chọn tham số dưới constraint. [GuideBO, §7 và Fig. C.4](https://arxiv.org/pdf/2312.01692) còn tập trung ngân sách tìm kiếm gần miền ngưỡng. Đơn vị ở đó là số cấu hình đánh giá.
- **Phần còn mở.** Với số **ảnh phải mở nhãn** cố định, cơ hội tăng thêm có vượt phần bỏ lỡ không? Điều này đáng kiểm khi việc mở nhãn có chi phí và một số candidate thực sự nằm quanh trần byte.
- **Đối chứng quyết định.** Luôn dim, luôn joint, chỉ mở khi dim chưa tìm được cấu hình vừa B, và full-label selection. Đếm nhãn bằng số ID duy nhất trên toàn policy, kể cả giai đoạn dim chạy trước. Nếu nhãn đã sẵn có, đo thời gian chọn và chất lượng trên lô mới. Nếu quy tắc đơn giản đã tương đương trong biên hữu ích đã chốt, dừng phát triển policy phức tạp.

### XG02 · Mất bao nhiêu hàng xóm thì đổi quyết định?

- **Đã biết.** [RAE, Definition 2](https://arxiv.org/pdf/2509.25839) đo mức giữ ID hàng xóm. [SqueezeFit, Table 1](https://arxiv.org/pdf/1812.02768#page=18) đánh giá compression theo phân lớp. Hai thước đo có thể cho kết luận khác nhau.
- **Cơ chế.** Với ba phiếu A,A,B, thay một A bằng B làm đổi winner. Thay B bằng một B khác vẫn giữ winner. Cả hai giữ 2/3 ID. Trong unweighted k-NN, đổi r hàng xóm làm chênh phiếu giữa hai lớp giảm nhiều nhất 2r. Vì vậy margin ban đầu lớn hơn 2r là điều kiện đủ giữ winner. Với distance weighting, trọng số có thể đổi ngay cả khi ID giữ nguyên.
- **Phép thử và điểm dừng.** So margin-only, overlap-only và kết hợp, giữ cùng số ảnh được kiểm. Đo tỷ lệ phát hiện đúng→sai, phân tầng theo lớp trên lô mới. Nếu thêm overlap không cải thiện lựa chọn hay ưu tiên ảnh, giữ margin làm baseline rẻ hơn. Nếu prototype tổng hợp không có ID tương ứng, chuyển sang so phân phối phiếu lớp.

### XG03 · Đổi thứ tự tác động qua đâu?

- **Đã biết.** [Kordos, tr. 160–161](https://kordos.com/pdf/2017_TFML_Data_Selection_Neural_Networks_Kordos.pdf#page=8) đã khảo sát thứ tự feature selection và instance selection cho neural network. PCA tạo trục mới, nên cần tách thêm việc fit basis.
- **Trường hợp giải được ngay.** Với cùng tập ID I và cùng phép biến đổi D tác động độc lập từng hàng, $D(X_I)=D(X)_I$. Hai đường cho cùng biểu diễn. Chi phí tính vẫn có thể khác vì số hàng được project khác.
- **Phép thử và điểm dừng.** Dùng [bốn nhánh và control](../task2612/review.md#L112) để đổi riêng ID do hình học và đổi riêng basis do refit. Bắt đầu bằng random selector giữ nguyên ID để kiểm code, sau đó dùng farthest-first. Nếu chỉ refit có tác dụng, thu hẹp câu hỏi vào refit. Nếu chỉ runtime đổi, chuyển kết quả sang XG05.

### XG04 · Thêm prototype có cứu lớp yếu?

- **Đã biết.** [NUCS, Tables 2–3](https://arxiv.org/pdf/2504.13234#page=8) đã thử phân bổ khác nhau giữa lớp khi fine-tuning. Với AUM và pruning 90%, chênh accuracy của NUCS-O so với uniform là +5,7 pp trên CIFAR100-LT và −0,4 pp trên Food101. Khác dataset, chưa tách được tác dụng của riêng imbalance. Table 3 đo worst-class accuracy với bộ đối chứng khác.
- **Cơ chế cần phân biệt.** Một lớp có thể yếu vì thiếu đại diện cho các cụm con, hoặc vì representation khiến nó chồng lấn với lớp khác. Trong k-NN, tăng quota có thể lấy mất phiếu của lớp lân cận.
- **Phép thử và điểm dừng.** Giữ cùng serialized bytes, thay riêng quota và đa dạng nội lớp. So equal quota, proportional, balanced random và cách cấp theo độ khó ước lượng trên train. Theo dõi lớp nhận, lớp bị giảm quota, W và D. Nếu không có lớp yếu ổn định hoặc lớp hiếm thiếu support thì hoãn. Nếu overlap chi phối, quay lại representation.

### XG05 · Giảm chi phí ở giai đoạn nào, trong bao lâu?

- **Đã biết.** [Li et al., Table 3](https://arxiv.org/pdf/2108.13465#page=6) đã đo chi phí GPU cả vòng đời. [Liu & Han, §4.4](https://arxiv.org/pdf/2609.22894) tách phần thời gian chọn dữ liệu ít thay đổi theo tỷ lệ giữ. Đây là tiền lệ cho việc tính chi phí ban đầu.
- **Điều kiện làm đổi kết luận.** Giả sử tốn thêm 1.000 giây mỗi lần cập nhật và tiết kiệm 10 ms mỗi inference. 50.000 lượt chỉ thu lại 500 giây. 200.000 lượt thu lại 2.000 giây. Cùng model, thay tần suất cập nhật làm đổi dấu lợi ích. Nếu latency tăng thì không có hòa vốn thời gian với chi phí ban đầu dương.
- **Phép thử và điểm dừng.** Đo trên cùng thiết bị, batch size, precision và vòng cập nhật. Báo riêng byte lưu trữ, peak RAM, thời gian, năng lượng và nhãn. Nếu mô hình cũ không vừa máy, so với baseline khả thi khác. Chưa có thiết bị và workload thì giữ XG05 như tiêu chí đánh giá.

**Khuyến nghị hiện tại.** Giữ XG01 ở mức candidate. XG03 là phép kiểm cơ chế dễ bắt đầu nhất. XG02 giải thích ảnh nào đổi quyết định. XG04 chỉ mở khi có bằng chứng một lớp yếu lặp lại. XG05 xác định lợi ích có còn sau khi tính đủ chi phí. Năm vai trò này là đề xuất để thảo luận, chưa phải năm đóng góp đã xác nhận.

## 6. Từ candidate gap đến một nghiên cứu có thể bị bác bỏ

### 6.1. Ba việc có thể bác bỏ ba nhận định khác nhau

| Nhận định cần kiểm | Bằng chứng khiến nhóm đổi kết luận | Hành động |
|---|---|---|
| Literature còn thiếu câu trả lời | Tìm được công trình khác tên nhưng cùng input, thông tin biết trước, objective, constraint, guarantee và kết quả đủ chính xác ở setting tương đương. | Rút claim về gap ở phạm vi đó. Dùng công trình làm baseline hoặc làm replication nếu có lý do. |
| Hypothesis của nhóm đúng | Khi khóa số ứng viên và class balancing, lợi ích dự đoán theo redundancy biến mất hoặc đảo dấu trên các lô độc lập đủ thông tin. | Bác bỏ hoặc thu hẹp hypothesis. Câu hỏi về điều kiện thành công vẫn có thể có giá trị. |
| Phương pháp mới đáng dùng | Mức cải thiện nằm trong vùng tương đương thực tiễn so với baseline rẻ hơn, hoặc không bù nổi chi phí phát sinh. | Dừng phương pháp đó. Báo rõ vùng mà baseline đủ tốt. |

Nếu khoảng bất định còn chứa cả lợi ích đáng kể lẫn tác hại đáng kể, kết quả là **chưa phân định được**. Muốn kết luận “tương đương”, cần chốt trước mức khác biệt nhỏ đến đâu thì không làm thay đổi hành động và thiết kế phân tích tương ứng.

### 6.2. Trình tự kiểm chứng tối thiểu

1. **Chốt quyết định và đơn vị.** Một ảnh là prediction unit. Một lần chọn cấu hình cho một lô là đơn vị đo thành công của policy. Chỉ rõ baseline, feature, classifier, q nhãn, τ theo pp và B theo byte nếu có. Ghi ai đặt ngưỡng và lý do.
2. **Tách dữ liệu.** Làm duplicate checks và source-aware split trước learned transforms hoặc data augmentation. Dùng writer-disjoint split khi có writer ID liên quan. Tách train, selection, phần calibration nếu phương pháp yêu cầu và lô xác nhận chưa dùng, theo [protocol hiện tại](../../notes/review-protocol.md).
3. **Đo cơ hội trước.** Trên dữ liệu phát triển, dựng lưới lồng nhau để kiểm phần lợi ích tối đa. Thêm đối chứng cùng số ứng viên, cùng phạm vi byte và cùng class balancing. Lưới cùng kích thước có thể không lồng nhau, nên không áp bất đẳng thức về A cho so sánh này.
4. **Đo khả năng chọn.** Dùng cùng bảng prediction, thay riêng chiến lược query và stopping. Đối chiếu random, disagreement, quy tắc mở khi cần và đủ nhãn selection. Lưu thứ tự query, ID nhãn dùng chung, candidate bị loại, lý do dừng, tie-breaking và thời gian. Tính riêng công tạo dự đoán cho toàn bộ lưới.
5. **Đánh giá sau khi khóa policy.** Với mỗi cặp, ghi cả hai đạt, chỉ joint đạt, chỉ dim đạt hoặc cả hai trượt. Hiệu tỷ lệ thành công bằng số cặp chỉ joint đạt trừ số cặp chỉ dim đạt, chia tổng số cặp. Tách hết ngân sách khỏi đã chọn nhưng trượt. Báo từng dataset và bất định theo nguồn độc lập. Seed dùng lại ảnh không tạo ra các population độc lập.
6. **Quay lại quyết định.** Nếu chỉ khác biệt ở chi phí mà chất lượng tương đương trong biên đã chốt, chọn cách rẻ hơn theo đúng đơn vị. Nếu hiệu quả phụ thuộc dữ liệu, mô tả điều kiện và kiểm lại trên nguồn mới. Nếu chưa có nguồn mới, giới hạn phát biểu vào dữ liệu đã quan sát.

### 6.3. Đoạn có thể dùng khi thảo luận với giảng viên

> Các nghiên cứu trước đã cho thấy có thể học đồng thời projection và prototype dưới giới hạn bộ nhớ ([ProtoNN](https://proceedings.mlr.press/v70/gupta17a.html)), ước lượng nhiều metric với nhãn được chọn chủ động ([ALT-MAS](https://arxiv.org/abs/2104.04999)) và kiểm soát rủi ro theo lớp khi tối ưu chi phí ([Pareto Testing](https://arxiv.org/abs/2210.07913)). Trong phạm vi tài liệu đã đối chiếu, nhóm chưa đủ bằng chứng để xác định khi nào mở rộng tập cấu hình k-NN từ giảm chiều sang cả giảm mẫu làm tăng khả năng chọn được cấu hình vừa bộ nhớ và duy trì recall từng lớp trên lô mới, với cùng ngân sách kiểm nhãn. Để trả lời, nhóm đề xuất đo riêng tỷ lệ tồn tại cấu hình đạt và tỷ lệ bỏ lỡ cấu hình đó, sau đó kiểm tác động của số ứng viên, thông tin về số mẫu từng lớp và cách chọn prototype.

Đoạn trên dành cho **kịch bản có trần B**. Nếu mục tiêu vẫn là tối thiểu byte, thay câu hỏi chính bằng “Với cùng q và τ, mở rộng tập cấu hình giúp giảm bao nhiêu byte trong các lần cả hai lựa chọn đều đạt trên lô độc lập, và đồng thời làm thay đổi tỷ lệ trượt hoặc không chọn được như thế nào?”. Báo số cặp bị loại khỏi phép so byte và kết quả trên toàn bộ cặp để người đọc thấy ảnh hưởng của điều kiện chọn.

**Bản tiếng Anh cho phần gap của kịch bản có B**

> Within the studies reviewed, it remains unclear when adding prototype selection to a dimensionality-only search improves the probability of finding a k-NN classifier that fits a fixed storage budget and meets per-class recall requirements on an independent batch, given the same labeling budget. Additional candidates can make a feasible classifier available, yet the selection procedure may fail to identify it. We propose to measure these two effects separately.

Cụm **within the studies reviewed** giới hạn claim theo phạm vi rà. **Given the same labeling budget** khóa điều kiện so sánh. **On an independent batch** chỉ rõ nơi đánh giá kết quả. **We propose** đánh dấu việc còn dự kiến.

### 6.4. Tự review trước khi nâng mức kết luận

- [ ] Có thể viết một câu nêu rõ điều chưa kết luận được và hai hành động khác nhau tùy câu trả lời.
- [ ] Đã tìm phương pháp tương đương dưới tên khác và đọc phần method, assumption, kết quả cùng giới hạn của công trình gần nhất.
- [ ] Biết vì sao khác biệt về dataset hoặc setting có thể làm đổi kết luận. Có phép kiểm riêng cho biến đó.
- [ ] Có baseline đơn giản, baseline gần nhất, số đo trực tiếp và mức thay đổi tối thiểu có ích.
- [ ] Có quyền dùng dữ liệu, prediction cần thiết, lô xác nhận và đủ mẫu cho từng lớp cần cam kết.
- [ ] Có tiêu chí rút claim novelty, bác bỏ hypothesis và ngừng phát triển phương pháp. Đã có người đọc độc lập kiểm nguồn.

Theo [PLAN §5, D4.5](../../.tmb/PLAN.md), hiện còn thiếu dữ liệu X1 × X2 để kiểm lại, trần tài nguyên có cơ sở ứng dụng, kiểm công trình có khả năng trùng và second reader. **Chưa đề xuất chuyển sang D5.** Kết luận hữu ích nhất hiện nay là đã xác định cụ thể cần thu thêm bằng chứng nào để quyết định có nên tiếp tục.

## 7. Dấu vết nguồn của bản bổ sung

Các số liệu E01–E25, địa chỉ bảng, phân biệt nhận xét tác giả và người đọc nằm ở [Evidence Matrix trước](../task2612/evidence.csv). Xem cả [search log](../task2612/search.md) và [phụ lục phương pháp](nguon-phuong-phap.md). Lượt này mở lại phần Background của AHRQ, E07 Eq. 7–9 và E09 Table 1. Ba bài bổ sung dưới đây được đọc theo mục liên quan. Các mã N chỉ dùng trong bản cá nhân này.

| Mã | Paper gốc và phần đã đọc | Ghi nhận từ tác giả | Nhận xét khi chuyển sang X1 |
|---|---|---|---|
| N01 | [Ha et al., ALT-MAS, RobustML workshop 2021](https://arxiv.org/pdf/2104.04999), §§3–4, Fig. 1 | Ước lượng nhiều metric qua BNN và chọn ảnh theo thông tin. Lợi thế so BALD thay đổi theo model và metric. | Kiểm riêng sai số đo và sai quyết định ở sát ngưỡng. |
| N02 | [Xu et al., Active, anytime-valid risk controlling prediction sets](https://arxiv.org/pdf/2406.10490), Assumption 1, Definition 1, §4.2, Fig. 3 | ImageNet 1.000 lớp, mỗi phương pháp chạy tới 3.000 nhãn. Tác giả báo các chiến lược học được cho giá trị tham số trung bình tốt hơn trong phép thử. | Kiểm xem họ cấu hình có monotonicity cần thiết. Miscoverage của prediction set khác mức giảm recall từng lớp của một classifier đơn nhãn. |
| N03 | [Ashouritaklimi et al., Prediction-Powered Active Testing](https://arxiv.org/pdf/2607.08347), §2, Figs. 3–5, App. D.4 | Phối hợp control variate và acquisition theo residual. Fig. 4 so median squared error qua 1.000 trials. Tác giả cảnh báo về calibration của surrogate. | Dùng để thiết kế ablation, tránh đồng nhất confidence interval của pool risk với bảo đảm trên lô tương lai. |

**Truy vấn bổ sung ngày 26/12/2026.** Tra cứu theo đoạn toàn văn arXiv, tìm trực tiếp theo domain và mở nguồn gốc. Đây là rà chọn lọc. Các đoạn trùng cùng paper được gộp. Tổng hit của cơ sở dữ liệu không xác định.

| ID | Truy vấn | Kết quả sử dụng |
|---|---|---|
| T1 | `"research gap" "research need" evidence conclusions Robinson framework site:ncbi.nlm.nih.gov` | AHRQ Background |
| T2 | `site:arxiv.org "active" "risk control" label efficient risk-controlling prediction active learn then test anytime risk` | N02 |
| T3 | `"active risk control" prediction risk labels` và `"active statistical inference" risk control model selection` | N02, N03 |
| T4 | `"model selection" "risk controlling" learn then test combinatorial risk labels` và `"active evaluation" recall class accuracy active sampling risk` | N01 |
| T5 | `"active testing" "model selection" cost-effective evaluation prediction accuracy fixed pool` và `"active model selection" test labels cost model comparison classifier budget stopping` | Kiểm lại E09, E05 đã có |
| T6 | `site:arxiv.org "Certified Stopping" "Active Model Selection" fixed pool accuracy cost constraints` | Chưa xác minh được bản gốc qua truy vấn này. Giữ trạng thái mở. |
| T7 | `site:arxiv.org "active" "Learn then Test" label efficient risk control active testing model selection certification accuracy finite pool` | Không thêm nguồn mới từ lượt này. |

Các ví dụ 120/90 KiB, bảng A–D và mười lần chọn là tình huống tự dựng để kiểm lập luận. Các số liệu dùng trong đó không được cộng vào [sổ bằng chứng chung](../../notes/evidence.csv).
