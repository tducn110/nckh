# Khi tập chọn quá nhỏ, luật bảo vệ lớp yếu nhất còn chọn được mô hình không?

**24/12/2026 · Truy cứu sơ bộ sau D1–D2.** [Bảng chứng cứ](evidence.csv) · [Nhật ký](protocol.md) · [Bản tổng hợp](review.md). G1–G3 trong tài liệu này là mã cục bộ, không thay thế số thứ tự ở bản khảo sát cũ.

## G1 · Hướng đáng kiểm tiếp

Một nhóm chỉ đủ nhãn để dành 1, 2 hoặc 4 ảnh mỗi lớp cho việc chọn bộ trích xuất đặc trưng có sẵn. Họ muốn bảo vệ cả lớp dễ bị bỏ sót. **Khi nào tối đa hóa recall thấp nhất trên tập chọn thực sự giúp lớp yếu nhất trên ảnh mới, và khi nào quyết định thực tế lại do quy tắc phá hòa?**

Đây là câu hỏi về chọn mô hình. Ta không đề xuất phát minh một bộ phân loại hoặc một thước đo. Bằng chứng hiện có đủ để bác một số tuyên bố quá rộng, chưa đủ để công bố tính mới cho câu hỏi hẹp.

### Vì sao xuất hiện câu hỏi này?

1. Trong [Csurka và cộng sự, Bảng 1–2](https://www.cse.psu.edu/~rtc12/CSE586/papers/bowCsurka-eccv-04.pdf#page=10), lỗi chung giảm khi thay cách phân lớp nhưng tỷ lệ nhận đúng của lớp điện thoại lại giảm. Một con số gộp có thể che thiệt hại của một lớp. Đây là động cơ kiểm tra từng lớp. Chưa có bằng chứng ở đây rằng mô hình hiện đại cũng sẽ mất đúng từng ấy điểm.
2. [Yang và cộng sự, ICML 2023, Bảng 5](https://proceedings.mlr.press/v202/yang23s/yang23s.pdf#page=7) đã chọn mô hình theo độ chính xác của lớp yếu nhất. Trong sáu cột được trình bày, chênh trung bình với cách chọn biết nhóm yếu nhất là −1,8 điểm khi chọn theo lớp yếu nhất, −15,0 khi chọn theo accuracy chung. Đích đo là **nhóm** yếu nhất, có thể là giao của nhãn và thuộc tính phụ. Không dùng các số đó để dự báo recall **lớp** yếu nhất trên CIFAR.
3. [Shimabucoro và cộng sự, bản arXiv §4.4, Bảng 4](https://arxiv.org/pdf/2307.02732#page=7) cho thấy cách chia ít nhãn ảnh hưởng lựa chọn thuật toán theo từng tác vụ. Với CIFAR-FS, độ chính xác gộp của hold-out là 71,65%, leave-one-out là 73,29%, bootstrap là 73,44%. Bảng này đo trung bình, không trả lời liệu lợi ích đến từ phá hòa khi dùng điểm thấp nhất. Các số theo bản arXiv. [Bản TMLR 2024](https://openreview.net/forum?id=dKKY2mDEnD) có tiêu đề khác, chưa đối chiếu được bảng cuối.

### Cơ chế có thể tự kiểm bằng tay

Recall của lớp c là số ảnh thật thuộc c được nhận đúng chia cho tổng số ảnh thật thuộc c. Lấy giá trị nhỏ nhất trên các lớp. Với một ảnh chọn mỗi lớp, chỉ cần sai một ảnh thì điểm thấp nhất bằng 0.

| Bộ trích xuất | Lớp A | Lớp B | Lớp C | Lớp D | Điểm thấp nhất | Trung bình |
|---|---:|---:|---:|---:|---:|---:|
| X | 1 | 1 | 1 | 0 | 0 | 75% |
| Y | 1 | 0 | 0 | 1 | 0 | 50% |
| Z | 0 | 1 | 1 | 1 | 0 | 75% |

Ví dụ tự dựng. Cả ba hòa theo lớp thấp nhất. Nếu phá hòa bằng trung bình, X và Z lại hòa. Đổi thứ tự danh sách có thể đổi kết quả nếu phần mềm lấy ứng viên đầu tiên.

**Kết quả suy ra được ngay.** Khi mỗi lớp có đúng một ảnh và các mô hình được đánh giá cùng tập, tối đa hóa điểm thấp nhất rồi phá hòa bằng accuracy luôn cho cùng tập người thắng như tối đa hóa accuracy. Nếu có mô hình đúng hết thì cả hai quy tắc chỉ lấy các mô hình đó. Nếu không, mọi điểm thấp nhất đều bằng 0 nên accuracy quyết định. Với cùng quy tắc cuối, hai bên chọn cùng một mô hình. Không cần chạy GPU để kiểm lại kết luận này.

Minh họa xác suất, giả sử mỗi dự đoán độc lập và xác suất đúng là p như nhau. Với C lớp và m ảnh mỗi lớp, xác suất có ít nhất một lớp sai toàn bộ là **1 − [1 − (1 − p)^m]^C**. Với p = 0,9 và C = 100, m = 1 cho khoảng 99,997%, m = 2 cho 63,40%, m = 4 cho 1,00%. Đây là xác suất **một mô hình** có điểm 0 dưới giả định đơn giản, không phải tỷ lệ hòa đo được giữa nhiều mô hình. Thực tế các lớp có độ khó khác nhau và lỗi giữa các mô hình có tương quan.

**Phần còn cần nghiên cứu** là vùng chuyển tiếp m ≥ 2. Tỷ lệ hòa cao chưa đủ chứng minh tổn thất. Cần đo việc đổi quy tắc phá hòa có làm thay đổi đáng kể chất lượng trên ảnh độc lập hay không.

## Những tiền lệ thu hẹp phạm vi

| Nguồn | Đã làm gì và bằng chứng cụ thể | Điều chưa suy ra được từ bằng chứng đó |
|---|---|---|
| [Renggli và cộng sự, CVPR 2022](https://arxiv.org/pdf/2010.06402#page=3), Hình 1–2, §3–4, phụ lục E | 46 mô hình, 19 tác vụ VTAB, 800 ảnh học và 200 ảnh chọn mỗi tác vụ. Dùng k-NN hoặc tuyến tính làm phép thử nhanh rồi tinh chỉnh. Đo tổn thất của quyết định chọn | Đã có khái niệm regret và so k-NN. Đích tinh chỉnh toàn mạng khác với giữ bộ trích xuất cố định và đo lớp yếu nhất |
| [Agostinelli và cộng sự, §6 Bảng 3](https://arxiv.org/pdf/2204.01403#page=11) | Đổi tiêu chí đánh giá có thể đổi người thắng. Với tương quan hạng có trọng số, NLEEP có tỷ lệ thắng 80%, LogME 8%. Với Rel@1, lần lượt 30% và 53% | Đây là tỷ lệ thắng giữa các cách đánh giá khả năng chuyển giao, không phải accuracy của mạng. Cần đo mô hình được chọn cuối |
| [Guerin và cộng sự, VIBES, BMVC 2025](https://bmva-archive.org.uk/bmvc/2025/assets/papers/Paper_788/paper.pdf#page=7), §5–7 | 1.322 bộ trích xuất, CIFAR-10, GTSRB, Flowers102, EuroSAT. Thí nghiệm chính có 10 ảnh học mỗi lớp. Xét thời gian tìm kiếm và hồi quy logistic. Thay bằng tâm lớp gần nhất không mang lại lợi ích như kỳ vọng | Số ảnh **học** khác số ảnh **chọn**. Tâm lớp gần nhất khác k-NN. Trước khi dùng [CSV của tác giả](https://github.com/jorisguerin/vibes-fsl) phải kiểm có dự đoán từng ảnh hay chỉ điểm gộp |
| [Jin và cộng sự, EGiME, bản thảo arXiv v1](https://arxiv.org/pdf/2610.27029#page=15), Bảng 1–4 | 9 mạng, 5 bộ ảnh, 4–20 nhãn mỗi lớp, 100 lần lấy mẫu. K-means dùng cả ảnh chưa nhãn. Hạng tham chiếu theo trung bình 1-NN, SVM tuyến tính và K-means. Trên CIFAR-10 với 4 nhãn mỗi lớp, số cặp đảo trung bình 3,66 so với 5,67 của CV(KNN) | Ít cặp đảo không bảo đảm chọn đúng hạng nhất hoặc bảo vệ được lớp yếu. Phải cân bằng quyền dùng ảnh không nhãn. Chưa xác minh phản biện |
| [Yang và cộng sự, Bảng 5 và phụ lục D.3](https://proceedings.mlr.press/v202/yang23s/yang23s.pdf) · [Shimabucoro và cộng sự, Bảng 4](https://arxiv.org/pdf/2307.02732) | Đã có cả chọn theo lớp thấp nhất và kiểm cách chia dữ liệu ít nhãn ở hai bối cảnh trên | Cần tìm đối chứng đồng thời báo số ảnh chọn trên lớp, tỷ lệ hòa của điểm thấp nhất, cách phá hòa và recall test sau chọn |

## Kiểm tra bằng dữ liệu công khai của VIBES

**Tính lại từ 8 CSV, không huấn luyện mô hình.** [Kết quả 24 nhóm](vibes-ties.csv) · [Dữ liệu gốc cố định tại 6e350f0](https://github.com/jorisguerin/vibes-fsl/tree/6e350f09ff620b5bf9a1f9363e616b53b21dfe6a/results). Từng cặp tệp và bộ phân loại có 1.322 tên mô hình riêng biệt. Trong 24 nhóm có 12 nhóm hòa vị trí đầu về accuracy validation. Đây là thống kê mô tả trên 8 tệp có chung nhiều mô hình, không phải 24 lần thử độc lập.

| Tệp, giữ hồi quy logistic | Điểm chọn cao nhất | Số mô hình đạt | Accuracy test thấp nhất–cao nhất trong nhóm | Khoảng cách |
|---|---:|---:|---:|---:|
| CIFAR-10, 10 shots | 100% | 39 | 94,18–98,80% | 4,62 điểm |
| EuroSAT, 10 shots | 87% | 4 | 89,02–91,63% | 2,61 điểm |
| EuroSAT, 20 shots | 95% | 1 | 93,91% | 0 điểm |
| Flowers102, 10 shots | 99,90% | 80 | 99,16–99,69% | 0,53 điểm |
| GTSRB, 40 shots | 95,76% | 2 | 91,44–91,48% | 0,04 điểm |

**Điều đáng chú ý.** Flowers102 có nhiều mô hình hòa hơn CIFAR-10 nhưng chênh lệch test nhỏ hơn. Khoảng cách giữa hai cực còn phụ thuộc số mô hình trong nhóm. Không thể coi 4,62 điểm là tổn thất kỳ vọng do phá hòa. Trên CIFAR-10, nếu chọn đều trong 39 ứng viên, kỳ vọng trên đúng bảng này là 97,2418%. Không dùng cột test để đề xuất chọn mô hình đạt 98,80%.

**Cách tính lại.** Đọc từng CSV riêng. Nhóm theo `classifier`, lấy tất cả dòng có `score_val_1` bằng giá trị cao nhất trước khi làm tròn. Đếm số dòng, tính min, trung bình, max của `score_test_1` cùng dòng, nhân 100. Cột cuối bằng 100 × (max − min). SQL dưới đây dùng với một bảng `scores` có cột tên tệp `dataset_shots` thêm lúc nhập.

```sql
WITH ranked AS (
  SELECT *, MAX(score_val_1) OVER (PARTITION BY dataset_shots, classifier) AS best
  FROM scores
)
SELECT dataset_shots, classifier, COUNT(*) AS n_top_tied,
       100 * MIN(score_test_1) AS test_min_pct,
       100 * AVG(score_test_1) AS test_mean_pct,
       100 * MAX(score_test_1) AS test_max_pct,
       100 * (MAX(score_test_1) - MIN(score_test_1)) AS test_range_pp
FROM ranked WHERE score_val_1 = best
GROUP BY dataset_shots, classifier
```

**Giới hạn đo.** [Mã chia tập và tính accuracy](https://github.com/jorisguerin/vibes-fsl/blob/6e350f09ff620b5bf9a1f9363e616b53b21dfe6a/helpers.py#L68) dùng stratify và random_state=42, Flowers102 dùng tệp chỉ số riêng. Tham số shots trên tên tệp không bảo đảm mỗi lớp mất cân bằng có đúng từng ấy ảnh. [Mã xuất kết quả](https://github.com/jorisguerin/vibes-fsl/blob/6e350f09ff620b5bf9a1f9363e616b53b21dfe6a/extract_all_backbone_performance.py#L31) lưu điểm gộp và thời gian. Tại phiên bản này cấu hình chạy chỉ bật hai classifier, nhưng một số CSV lưu bốn. Bảng này dùng đúng các dòng CSV. Ở [hàm tính đường cong của VIBES](https://github.com/jorisguerin/vibes-fsl/blob/6e350f09ff620b5bf9a1f9363e616b53b21dfe6a/helpers.py#L163), điểm đích lấy từ logistic ngay cả khi phép thử khác. Bảng phụ ở đây dùng cùng classifier ở hai cột, không tái lập đường cong của bài. Tệp chỉ có một cặp cột điểm mỗi dòng, không có dự đoán từng ảnh để tính recall tối thiểu.

[Marx và cộng sự, ICML 2020](https://proceedings.mlr.press/v119/marx20a.html) nghiên cứu việc nhiều mô hình có chất lượng gần nhau có thể dự đoán khác nhau trên cùng đối tượng. Tránh nhận hiện tượng này là đóng góp mới. Câu hỏi G1 hẹp hơn ở tác động của cách xử lý đồng hạng trên lớp yếu nhất khi nhãn chọn rất ít.

### Thiết kế có thể bác bỏ G1

Đây là đề nghị để duyệt. Không có kết quả mô hình mới trong kho.

- **Câu hỏi chính.** Với cùng dự đoán của cùng ứng viên, tăng m có làm luật chọn theo lớp yếu nhất dần khác luật theo trung bình và tăng recall thấp nhất ngoài mẫu hay chỉ đổi tên người thắng?
- **Cố định phần học.** Chọn trước ba bộ trích xuất công khai, một bộ phân loại tuyến tính và tiền xử lý phù hợp từng bộ. Giữ cố định tập học và mô hình đã học khi thay m. Tách trước ảnh chọn và test theo nguồn, kiểm ảnh trùng. Để so công bằng, mọi quy tắc cùng quan sát đúng m ảnh mỗi lớp ở mỗi lần chia. Thay m làm tăng ngân sách chọn. Không mô tả đây là so giữa các m ở tổng ngân sách cố định.
- **Tập thử đề xuất.** Chạy nhỏ trên CIFAR-10, sau đó CIFAR-100 nếu đủ tài nguyên. So m = 1, 2, 4, 8 với các tập lồng nhau. Điều kiện m = 1 dùng kiểm tính nhất quán của quy tắc. Cố định một điều kiện chính trước khi mở test. Hai bộ ảnh khác cả nội dung và độ khó. Muốn tách riêng số lớp phải lấy nhiều tập con từ cùng một nguồn.
- **Bốn cách chọn.** A dùng trung bình recall. B lấy recall thấp nhất rồi phá hòa bằng trung bình. C lấy recall thấp nhất rồi chọn ngẫu nhiên đều trong tập hòa. D dùng trung bình của nhóm 20% lớp thấp nhất như một đối chứng bớt nhạy với một lớp. A, B, D dùng chung quy tắc cuối khi vẫn hòa. Ghi trước seed hoặc lấy kỳ vọng đều trên tập hòa. Không xem test để phá hòa.
- **Tách hai tác động.** B trừ A đo giá trị tăng thêm của việc ưu tiên lớp thấp nhất. B trừ C đo phần do cách phá hòa. Với cùng tập hòa, có thể tính kỳ vọng của C bằng trung bình điểm test từng mô hình trong tập đó sau khi khóa lựa chọn. Không gộp dự đoán thành ensemble. Nếu mô hình thay đổi mà chất lượng không đổi, chưa có giá trị ứng dụng.
- **Chỉ số.** Chính là chênh lệch recall thấp nhất trên test theo điểm phần trăm. Báo thêm recall trung bình, tên lớp yếu nhất, số ứng viên đồng hạng nhất, tỷ lệ hòa, tỷ lệ đổi lựa chọn và tỷ lệ hòa làm đổi quyết định. Tính cả lượt hòa, không lọc chỉ những lần B thắng. Ước lượng bất định ghép cặp theo lần lấy mẫu nhãn, có điều kiện trên tập test cố định. Muốn suy rộng sang ảnh mới, cần đánh giá thêm bất định lấy mẫu theo lớp và nguồn ảnh.
- **Điều kiện loại.** Nếu tiền lệ đã đo đúng giao điểm trên thì bỏ tuyên bố mới. Nếu cận trên của lợi ích B so với A thấp hơn mức tối thiểu có giá trị do người dùng đặt trước, không khuyến nghị B cho điều kiện đó. Nếu B chỉ thắng C nhưng không hơn A, ghi rõ lợi ích do phá hòa. Nếu độ bất định còn lớn, kết luận chưa phân định. Không chọn mức cải thiện sau khi xem kết quả.

## Hai hướng còn lại

**G2 · k-NN so với tuyến tính để chọn bộ trích xuất.** Hạ ưu tiên câu hỏi chung vì Renggli và cộng sự đã so hai phép thử và regret. [DINOv2, Bảng 1](https://arxiv.org/pdf/2304.07193#page=8) chỉ cho thấy hai phép đo đổi ngược chiều ở một bước huấn luyện. Muốn giữ hướng này phải chứng minh chọn khác thật sự làm giảm kết quả với cùng nhãn và cùng bộ phân loại triển khai.

**G3 · Hiệu chỉnh độ tin cậy trên LAION-C.** Tạm hoãn. [Nghiên cứu chọn mô hình và calibration](https://arxiv.org/pdf/2307.08187), [benchmark LAION-C](https://proceedings.mlr.press/v267/li25x.html) và [nghiên cứu độ tin cậy khi dịch chuyển dữ liệu](https://arxiv.org/pdf/2507.07780) đã bao phủ nhiều phần. Chỉ thay bộ ảnh chưa tạo đóng góp rõ. Cần kiểm ảnh gốc trùng giữa các mức biến dạng và cách gộp xác suất lớp.

**Quyết định đề xuất.** Giữ G1 ở mức ứng viên có cơ chế kiểm được. Chưa qua D4.5 vì chưa có hai nguồn độc lập đo trực tiếp tác động phá hòa trong cấu hình này, chưa hoàn tất truy xuôi từng bài và tám CSV của VIBES thiếu dự đoán từng ảnh. Muốn quyết định có theo hướng này phải có dự đoán kèm nhãn, ID ảnh, phân chia và mã mô hình trên nhiều lần lấy mẫu. Các kết quả vừa xem chỉ phục vụ thăm dò. Dùng tập kiểm tra độc lập khác cho kiểm chứng mới.
