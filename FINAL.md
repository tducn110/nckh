# Phân loại ảnh khi thiếu nhãn và tài nguyên

Bản bàn giao cập nhật ngày 29/12/2026. Báo cáo đối chiếu sáu câu hỏi nghiên cứu với bằng chứng hiện có, các phép đo cần làm và điều kiện dừng. [§5](#5-đủ-16-mã-ứng-viên-và-trạng-thái-từng-hướng) ghi trạng thái của cả 16 mã. [§6](#6-kiểm-kê-hồ-sơ-và-các-điểm-cần-sửa-khi-trích-dẫn) giữ lịch sử kiểm kê.

## Tóm tắt bàn giao

**Chưa hướng nào qua D4.5.** Ưu tiên kiểm G1 trong D4 vì có thể đo trực tiếp hậu quả của việc đổi quy tắc chọn mô hình. G4 là phương án dự phòng trong phạm vi hiện tại. G6, G7 và G9 cần quyết định mở rộng phạm vi theo [PLAN §7](.tmb/PLAN.md) trước D5. XG01 đang hoãn. Các RQ nêu câu hỏi cần trả lời. Các RG nêu phần bằng chứng còn thiếu trong phạm vi đã rà. Novelty của từng hướng vẫn cần được xác minh.

| Hướng | Quyết định cần đưa ra | Tiêu chí để đổi lựa chọn |
|---|---|---|
| [G1](#33-research-gap-và-novelty-của-g1) | Chọn backbone theo trung bình hay ưu tiên lớp yếu nhất? | Mức tăng `test worst-class recall` sau refit, mức giảm `mean recall` và chi phí chọn |
| [G4](#41-g4-và-cách-phân-bổ-compute-downstream) | Dùng compute để lọc dữ liệu hay thử backbone khác? | `Worst-group accuracy` ở cùng trần compute và giới hạn giảm accuracy chung |
| [G6](#42-g6-và-ba-nghĩa-của-coverage) | Ảnh nào nhận prediction set, ảnh nào chuyển cho người kiểm tra? | Coverage thấp nhất theo lớp trên ảnh được nhận, tỷ lệ nhận từng lớp và kích thước tập |
| [G7](#43-g7--khi-nào-nên-adapt-keep-hoặc-reset) | Cập nhật, tạm dùng zero-shot hay xóa trạng thái đã tích lũy? | ECE và recall lớp yếu trên luồng mới, cùng accuracy và chi phí |
| [G9](#44-g9--lipcache-chứng-nhận-điều-gì-tiết-kiệm-ở-đâu) | Khi nào tái sử dụng nhãn cache thay vì gọi MainNet? | Latency toàn luồng tại cùng giới hạn giảm recall từng lớp |
| [XG01](#45-xg01--nén-k-nn-và-kiểm-tra-lại-bằng-nhãn) | Có nên thêm cấu hình nén khi chỉ được mở ít nhãn? | Tỷ lệ chọn được cấu hình vừa dung lượng và đạt yêu cầu trên lô mới |

### Kết quả nổi bật của G1

**Đính chính CIFAR-10.** Lần tính trước đã chia dữ liệu thành các khối liên tiếp dù nhãn lớp nằm xen kẽ. [§3.8](#38-kiểm-tra-rule-b-trên-zoo-cifar-10-công-khai) thay thế bảng cũ bằng kết quả đã nhóm theo nhãn thật. Ở ba mức validation đã kiểm, B tăng `worst-class recall` trung bình so với A từ **0,79 đến 3,28 pp** trên `cifar10_4070`. Trên `cifar10_5592`, chênh lệch lần lượt gần 0, −0,17 và −0,41 pp. Hai pool dùng chung ảnh. Kết quả cho thấy **đổi pool có thể đổi khuyến nghị**, còn hiệu quả với frozen backbone và head refit vẫn cần kiểm.

**Vì sao đổi chiều?** Ở m = 8, khi B loại hết các model dẫn đầu về trung bình, mức thấp nhất trên ảnh giữ lại tăng **5,33 pp** trên 4070 và giảm **2,21 pp** trên 5592. Tính cả những lần giữ nguyên hoặc chỉ loại bớt, hiệu quả là **+3,28** và **−0,41 pp**. [§3.9](#39-vì-sao-b-hơn-a-trên-4070-và-kém-a-trên-5592) cho thấy model nào bị loại, lớp nào chịu thiệt và cách kiểm tra lại trên hai nửa ảnh cố định.

| Câu hỏi bàn giao | Kết luận hiện tại |
|---|---|
| Có paper đã giải quyết G1 chưa? | Chưa tìm thấy bài trả lời trọn câu hỏi trong phạm vi rà. P13 và CCDB đã so mục tiêu lớp yếu với trung bình. P50 v2 dùng cách phá hòa gần Rule B. Zhang đã xét chọn backbone hai bước. Marchenko và Somov đã tách ảnh hưởng của cách phá hòa trong bài toán chọn prompt. [Đối chứng chi tiết](#36-phản-biện-g1-từ-các-công-trình-gần-nhất). |
| Khoảng trống còn lại là gì? | Khi hai tiêu chí xung đột, có thể dùng dữ liệu phát triển để biết trước lúc nào đáng bỏ toàn bộ nhóm dẫn đầu về mean recall không? Cần kiểm dự báo đó trên pool mới sau refit và tách lợi ích của hai cách xử lý hòa ở §3.9 và §3.4. |
| Bằng chứng nào giới hạn kết luận? | Hai pool CIFAR-10 cho hiệu quả khác nhau trên cùng ảnh. [ImageNet-X](#37-kiểm-tra-độc-lập-trên-dự-đoán-công-khai) cho thấy A và B gần như luôn trùng khi mỗi lớp có 4 ảnh trong phép kiểm đó. |
| Cần gì để giữ đề tài? | Cần bằng chứng gần thiết lập mục tiêu cho thấy **có cơ hội đổi quyết định**, đọc chéo độc lập, lý do thực tế để đổi và nguồn lực khả thi. [Bốn điều kiện D4.5](#72-g1-còn-thiếu-gì-để-qua-d45) chưa được đáp ứng đầy đủ. |

**Đề xuất đóng góp.** Kiểm tra liệu điểm yếu trên validation có lặp lại trên ảnh khác và việc đổi model có tạo ra lớp yếu mới hay không. Dùng hai tín hiệu này để giải thích và dự báo hướng tác động của B. D4.5 là vòng quyết định giữ đề tài, D5 là đề cương thí nghiệm.

**Đọc theo nhu cầu** · [P50 v2](#32-p50-v2-đã-trả-lời-đến-đâu) · [Research gap và novelty](#33-research-gap-và-novelty-của-g1) · [Ví dụ tính tay](#34-khi-nào-phá-hòa-làm-đổi-quyết-định) · [Thiết kế kiểm chứng](#35-thiết-kế-kiểm-chứng-g1) · [Phản biện và novelty](#36-phản-biện-g1-từ-các-công-trình-gần-nhất) · [Phạm vi rà cứu](#64-phạm-vi-rà-thêm-cho-phản-biện-g1) · [Quyết định và điều kiện dừng](#7-quyết-định-trước-d5)

**Tra cứu bằng chứng** · [Các thí nghiệm gốc](#2-đọc-lại-các-thí-nghiệm-nền-tảng) · [VIBES](#31-đã-tái-tính-được-gì-từ-vibes) · [16 ứng viên](#5-đủ-16-mã-ứng-viên-và-trạng-thái-từng-hướng) · [Các đính chính](#62-những-khác-biệt-giữa-sổ-bản-dán-và-nguồn-gốc)

| Điểm quyết định | Kết quả sau kiểm chứng | Hệ quả |
|---|---|---|
| P06 có chứng minh lớp yếu nhất bị kéo xuống? | `phones` giảm 15 pp nhưng `worst-class recall` **tăng 11 pp**. Lớp thấp nhất đổi từ `buildings` sang `phones`. | Muốn bảo vệ một lớp cụ thể thì phải theo dõi riêng lớp đó. |
| VIBES có đo đồng hạng của lớp yếu nhất? | Tính lại 8 CSV gốc cho **12/24 nhóm** đồng hạng ở đỉnh `validation accuracy`. Khoảng cách `test accuracy` lớn nhất là **5,22 pp**. | Chưa biết tần suất đồng hạng khi chấm bằng `worst-class recall`. |
| Chênh lệch 15,7 pp của P50 đo gì? | [Bảng 1](https://arxiv.org/pdf/2610.06846v2#page=8) so hai cách huấn luyện backbone khi thay bằng `raw head`. | Muốn đo tác động của `tie-breaking`, phải giữ nguyên các ứng viên và chỉ thay cách giải quyết đồng hạng. |
| Có thể kết luận quy trình đơn giản hơn và vẫn giữ hiệu năng? | Hồ sơ có thiết kế so sánh, chưa có phép đo chi phí và hiệu năng ghép cặp của nhóm. | Chọn trước chi phí chính, đối chứng, mức cải thiện hữu ích và mức giảm chấp nhận được. |

**Cách đọc.** [A] là hiện trạng kiểm được từ tệp, mã hoặc dữ liệu. [B] là kết quả tác giả báo cáo tại nguồn được dẫn. [C] là phép tính lại hoặc suy luận có nêu điều kiện. [D] là đề xuất cho bước sau. `pp` là điểm phần trăm. Chẳng hạn từ 70% xuống 55% là giảm 15 pp. Mã P tra ở [sổ chính](notes/evidence.csv), mã E và N thuộc [nhánh nén](tasks/task2612/evidence.csv) và [ghi chú bổ sung](tasks/task2612_3/research-gap.md).

## 1. Cần đơn giản hóa khâu nào và giữ điều gì?

[Hai câu hỏi gốc](latex/TAO.md) đặt ra hai mục tiêu có thể đo riêng. Câu thứ nhất hỏi có giảm được chi phí mà vẫn giữ hiệu năng chấp nhận được hay không. Câu thứ hai hỏi phương pháp nào giúp các lớp khó. [Bản đối chiếu TAO](latex/REVIEW_TAO.md) và [đề xuất D5](D5_reason.md) thu hẹp về việc chọn một `frozen backbone` và một `linear probe`. G1 trực tiếp kiểm tra câu thứ hai. Muốn trả lời thêm câu thứ nhất cần đo cả chi phí của phương án so sánh.

### 1.1. Đơn vị đo và giới hạn so sánh

[A] Theo [review protocol, D1.1](notes/review-protocol.md), một `prediction unit` là một ảnh tĩnh với `prespecified boundary` và một nhãn đích trong `closed-vocabulary`. Mẫu số của lỗi toàn tập là số `valid labelled images`. Với ảnh có cùng người, cảnh hoặc vật thể, thực hiện `duplicate checks`, chia theo nguồn bằng `source-aware split` hoặc theo người viết bằng `writer-disjoint split` khi có ID. Chia trước `learned transforms` và `data augmentation`.

[D] Có thể chọn một trong bốn nhóm chi phí dưới đây làm mục tiêu chính. Các nhóm liên quan với nhau, chẳng hạn tăng số ứng viên thường tăng cả chi phí trích xuất lẫn chi phí chọn.

| Khâu | Đo gì | Điều dễ bỏ sót |
|---|---|---|
| Huấn luyện và chọn mô hình | Số tham số cập nhật, giờ GPU, thời gian CPU, số lần fit | `Frozen` nghĩa là giữ nguyên trọng số backbone. Vẫn phải trích đặc trưng cho từng ứng viên và fit đầu tuyến tính. |
| Suy luận | `wall-clock latency` ở batch xác định, throughput, số lần gọi mạng lớn, năng lượng nếu đo được | Ghi thiết bị, batch, tiền xử lý và truyền dữ liệu. Với cascade hai tầng, tỷ lệ tránh gọi mạng lớn bằng 1 trừ `deferral rate` khi `defer` là chuyển cho mạng lớn. |
| Bộ nhớ | `serialized bytes` của cấu hình triển khai, đo riêng peak RAM | Khóa ranh giới B cho riêng index hoặc cả encoder và index. Với tìm kiếm vét cạn, bank N vector d chiều tốn cỡ N × d giá trị, còn PCA có thêm mean và basis. |
| Nhãn và vận hành | Nhãn dùng cho fit, chọn, calibration và kiểm định, số tập phải tách | `m_val` là số ảnh validation mỗi lớp, `m_cal` là số ảnh calibration mỗi lớp, `q` là số nhãn được mở để xác minh. Luồng online không nhãn vẫn cần nhãn để đánh giá sau đó. |

**Chốt nghĩa của “giữ hiệu năng”.** So với một baseline khả thi, chọn trước một metric chính, một mức cải thiện hữu ích δ và một `guardrail` với mức giảm tối đa ε. Ví dụ G1 dùng mức tăng `test worst-class recall` và giới hạn giảm `test mean recall`. Một `oracle` dùng nhãn đích để biết trước lựa chọn tốt nhất chỉ là mốc tham chiếu. Nếu mục tiêu là giữ gần mức tốt nhất, cần khóa cả cách định nghĩa “tốt nhất” và mức thua tối đa trước khi xem test.

### 1.2. Chỉ số và mẫu số

| Đại lượng | Cách tính và câu hỏi nó trả lời |
|---|---|
| `Recall` của lớp c, ký hiệu R_c | Số ảnh nhãn thật c được đoán đúng chia cho số ảnh nhãn thật c. Nếu thiếu lớp trong tập đánh giá, tỷ lệ này chưa xác định. |
| `Mean recall` và `overall accuracy` | Trung bình đều các R_c và trung bình có trọng số theo số ảnh từng lớp. Hai số bằng nhau khi các lớp có cùng số ảnh. |
| `Worst-class recall` và `bottom-k% recall` | Giá trị nhỏ nhất và trung bình của k% lớp thấp nhất. Danh tính các lớp có thể đổi giữa mô hình hoặc giữa validation và test. |
| `Worst-group accuracy` (WGA) | Accuracy thấp nhất trên các nhóm đã định nghĩa, chẳng hạn tổ hợp nhãn và phông nền. Một lớp có thể chứa nhiều nhóm. |
| Mức giảm lớn nhất theo lớp D(f) | Lấy giá trị lớn nhất của R_c ở mô hình gốc trừ R_c ở mô hình f, so cùng lớp. XG01 kiểm tra D(f) ≤ τ. |
| `Automatic coverage` và `conditional error` | Tỷ lệ được chấp nhận trên toàn tập và tỷ lệ sai trong số được chấp nhận. Nếu từ chối hết, `conditional error` chưa xác định. |
| `Conformal coverage` | Tỷ lệ tập dự đoán chứa nhãn thật. Cần nói rõ tính trên mọi ảnh hay chỉ trên ảnh được chấp nhận, theo lớp hay gộp. |
| `Expected Calibration Error` (ECE) | Trung bình có trọng số của độ lệch tuyệt đối giữa confidence và accuracy theo từng bin. Cần giữ cùng cách chia bin khi so sánh. |

[C] Một ví dụ từ [check.py, XG04](tasks/task2612/check.py) cho thấy vì sao phải chọn đúng metric. Hai lớp ban đầu có recall 100% và 60%. Sau nén còn 87% và 65%. Mức thấp nhất tăng 5 pp nhưng lớp đầu mất 13 pp. Nếu τ = 5 pp thì cấu hình vẫn trượt tiêu chí của XG01.

### 1.3. Bỏ một khâu thì điều gì thay đổi?

[C] Cần tách điều tất yếu khi thay quy trình khỏi tác động phải đo bằng `ablation`, tức thử thay một yếu tố khi giữ cố định các yếu tố còn lại.

| Khâu đang dùng | Khi bỏ hoặc thay khâu này | Cách kiểm |
|---|---|---|
| Căn hình và chuẩn hóa | Thay đổi hình học đầu vào, khoảng cách hoặc mức phạt tương đối khi fit. | Giữ classifier, đổi riêng phép biến đổi. Xem P08 và P40 ở §2. |
| Chọn một backbone có sẵn | Dùng cố định một backbone tiết kiệm chi phí tìm kiếm. Nếu fine-tune, số tham số phải cập nhật tăng. | So cùng nhãn và cùng đầu ra với một backbone chốt từ trước. Ghi thời gian chọn và hiệu năng từng lớp. |
| Giảm chiều và số prototype | Bank gốc cần lưu nhiều vector hoặc nhiều chiều hơn. Có vượt trần B hay không còn phụ thuộc encoder và index. | Đo byte thực và D(f) cho từng nhánh ở §4.5. |
| Cascade hoặc cache | Nếu chuyển sang all-MainNet thì mọi ảnh đều phải qua mạng lớn, đồng thời bỏ chi phí định tuyến và tra cứu. | Đo thời gian đầu cuối tại từng batch. Xem §4.4. |
| Test-time adaptation (TTA) và abstention | Giữ mô hình gốc tránh cập nhật sai nhưng có thể bỏ lỡ lợi ích khi gặp nhiễu. Nếu buộc trả một nhãn trên mọi ảnh thì automatic coverage bằng 100%. | Tách thử nghiệm thích nghi khỏi thử nghiệm từ chối. So accuracy, ECE và lỗi trên mẫu được giữ ở §4.2–4.3. |

## 2. Đọc lại các thí nghiệm nền tảng

### 2.1. P05 và P07 giới hạn những kết luận nào?

- **P05.** [Cover & Hart, §VII, phương trình 41–44](https://isl.stanford.edu/people/cover/papers/transIT/0021cove.pdf#page=6) xét hai mật độ tam giác với xác suất tiên nghiệm bằng nhau. Bayes error là 1/4, còn lỗi 1-NN tiến tới 1/3. Với hai lớp, cận trên tiệm cận là 2R* (1 − R*), bằng 3/8 trong ví dụ này, với R* là Bayes error. Từ cần giữ là `asymptotic`. Cận này không dự báo lỗi trên vài ảnh chữ số khi dùng khoảng cách pixel.
- **P07.** [Deng và cộng sự, §§4.1–4.2, Hình 8–9](https://vision.stanford.edu/documents/ImageNet_CVPR2009.pdf#page=5) giới thiệu tài nguyên ImageNet năm 2009 gồm 3,2 triệu ảnh thuộc 5.247 `synsets` trong 12 nhánh. Thí nghiệm lọc kho truy hồi dùng ROC trên 16 lớp giao với Caltech256. Thí nghiệm phân cấp đo AUC cho hiện diện của từng khái niệm, gộp theo độ sâu nút. Quy mô kho, ROC/AUC và `multiclass top-1 accuracy` trả lời ba câu hỏi khác nhau.

### 2.2. P06 cho thấy mất gì khi chỉ nhìn điểm tổng?

[B] [Csurka và cộng sự, §3.1, Bảng 1](https://www.cse.psu.edu/~rtc12/CSE586/papers/bowCsurka-eccv-04.pdf#page=10) và [§3.2, Bảng 2](https://www.cse.psu.edu/~rtc12/CSE586/papers/bowCsurka-eccv-04.pdf#page=13) dùng 1.776 ảnh, 7 lớp, `10-fold cross-validation` và cùng bộ 1.000 `visual words`. Trong hai ma trận, **cột là nhãn thật**, hàng là dự đoán. Đọc đường chéo để lấy recall. Số ảnh ở đây là tổng mỗi lớp trong bộ dữ liệu, chưa có số cụ thể của từng test fold.

| Lớp thật | Số ảnh | Naive Bayes | Linear SVM | SVM trừ NB |
|---|---:|---:|---:|---:|
| faces | 792 | 76% | 98% | +22 pp |
| buildings | 150 | 44% | 63% | +19 pp |
| trees | 150 | 80% | 81% | +1 pp |
| cars | 201 | 75% | 85% | +10 pp |
| phones | 216 | 70% | 55% | −15 pp |
| bikes | 125 | 73% | 91% | +18 pp |
| books | 142 | 69% | 73% | +4 pp |
| **Min theo từng cột mô hình** | | **44%** | **55%** | **+11 pp** |

[B] Tác giả báo `overall error` giảm từ 28% xuống 15%. Trong cột `phones`, hàng `faces` tăng từ 4% lên 34%, tức tăng 30 pp. Tác giả liên hệ xu hướng dự đoán nhầm sang `faces` với số ảnh mặt người lớn trong tập huấn luyện.

[C] Bằng chứng cho thấy **điểm tổng và cả mức thấp nhất đều có thể tăng trong khi một lớp cụ thể xấu đi**. Các tỷ lệ trong bảng đã làm tròn. Không suy ra số lỗi chính xác theo fold. Bài không kiểm riêng sự xuất hiện của bàn tay, khuôn mặt trong ảnh điện thoại hay chuyển động của siêu phẳng. Những cơ chế này chỉ là giả thuyết. Nếu `phones` là lớp ưu tiên, cần đặt điều kiện riêng cho nó từ đầu.

### 2.3. P03 và P08 thay đổi đồng thời những gì?

| Điều kiện | [P03, 1989, §§2 và 5](https://henriquetmaia.github.io/pdf/papers/lecun1989.pdf#page=2) | [P08, 1998, §III](https://princetonuniversity.github.io/NEU-PSY-502/_static/pdf/Class%204/LeCunn1998.pdf#page=10) |
|---|---|---|
| Dữ liệu | 9.298 chữ số đã tách từ thư qua Buffalo, cỡ 16 × 16 | MNIST từ SD-3 và SD-1. Bản regular căn theo tâm khối lượng trong 28 × 28. |
| Train và test sử dụng | 7.291 và 2.007. Chưa xác nhận tách theo người viết hay phong bì. | 60.000 và 10.000. Test có 5.000 ảnh mỗi nguồn. |
| Kết quả | CNN in 5,0% và 102 lỗi. Tính lại 102/2.007 ≈ 5,082%. | LeNet-5 đạt 0,95% khi không thêm biến dạng và 82/10.000 = 0,82% khi thêm biến dạng vào train. |

- **Nguồn và người viết.** SD-3 từ nhân viên Census Bureau, SD-1 từ học sinh trung học. Tác giả chia 500 người viết SD-1 thành 250 và 250 rồi bổ sung SD-3 theo các khối dữ liệu. Chỉ khẳng định `writer-disjoint split` theo ID cho phần SD-1.
- **Thao tác hình học.** P08 tính moment bậc hai rồi dịch ngang từng dòng pixel bằng phép `shear` để trục chính thẳng đứng. Bản `deslanted` còn được crop về 20 × 20. [Kết quả k-NN và Hình 6–9](https://princetonuniversity.github.io/NEU-PSY-502/_static/pdf/Class%204/LeCunn1998.pdf#page=12) cho lỗi 5,0% ở bản regular và 2,4% ở bản deslanted, giảm 2,6 pp hay 52% tương đối. Phép so sánh gộp cả thay đổi độ nghiêng và khung ảnh.
- **Mẫu số khi có rejection.** [P03, tr. 547–549](https://henriquetmaia.github.io/pdf/papers/lecun1989.pdf#page=7) báo `rejection` 12,1% cho mạng chính để đạt lỗi 1% trên phần còn lại, tức `automatic coverage` 87,9%. Ngưỡng lấy từ test nên chỉ dùng để mô tả hồi cứu. DSP xử lý hơn 30 chữ số đã chuẩn hóa mỗi giây, còn toàn hệ thống gồm thu ảnh đạt 10–12. Bài nêu bước chuẩn hóa là nút thắt chính.

[C] Phép trừ 5,0 − 0,95 = 4,05 pp đúng số học. Dữ liệu, người viết, số mẫu, tiền xử lý, kiến trúc và cách train cùng thay đổi nên chưa tách được tác động riêng của kiến trúc.

### 2.4. P40 giải thích thế nào về việc PCA và SVM đổi thứ hạng?

[B] [Bruna & Mallat, §4.2 và Bảng 4, tr. 13](https://arxiv.org/pdf/1203.1513v2#page=13) so hai cách ra quyết định trên MNIST, cùng họ `order-2 scattering` và cùng test set. `Affine PCA classifier` học một không gian affine riêng cho mỗi lớp rồi chọn lớp có sai số chiếu nhỏ nhất. `RBF SVM` học biên phân loại dùng Gaussian kernel. PCA ở đây đóng vai trò classifier. Ở XG03, PCA dùng để chiếu vector trước khi chạy k-NN.

[C] Đặt Δ = error(PCA) − error(SVM). Δ âm nghĩa là PCA ít lỗi hơn. N là tổng số ảnh train, không phải số ảnh mỗi lớp.

| N | PCA | SVM | Δ |
|---:|---:|---:|---:|
| 300 | 4,70% | 5,60% | −0,90 pp |
| 1.000 | 2,30% | 2,60% | −0,30 pp |
| 2.000 | 1,30% | 1,80% | −0,50 pp |
| 5.000 | 1,03% | 1,40% | −0,37 pp |
| 10.000 | 0,88% | 1,00% | −0,12 pp |
| 20.000 | 0,79% | 0,58% | +0,21 pp |
| 40.000 | 0,74% | 0,53% | +0,21 pp |
| 60.000 | 0,70% | 0,43% | +0,27 pp |

**Kết luận giữ được.** Trong các mốc đã đo, 20.000 là mốc đầu tiên SVM ít lỗi hơn. Chưa biết điểm giao chính xác, độ ổn định qua nhiều split hay ngưỡng tương ứng trên dữ liệu khác. Tác giả giải thích bằng `bias–variance trade-off`. Bảng không đo trực tiếp việc SVM thiếu điểm sát biên.

Đọc ngang cùng Bảng 4 cho đối chứng D3.1. Ở 60.000 ảnh train, giữ RBF SVM và lần lượt dùng pixel, windowed Fourier, scattering bậc 1 và bậc 2 cho lỗi 1,40%, 0,80%, 0,62% và 0,43%. Ở 300 ảnh, scattering bậc 1 lại có lỗi 8,0%, cao hơn windowed Fourier 7,4%. Vì vậy phải ghi kèm ngân sách train khi xếp hạng biểu diễn.

**Điều kiện cần sửa.** [Tr. 11, phương trình 19](https://arxiv.org/pdf/1203.1513v2#page=11) cho thấy PCA chia theo chuẩn lớn nhất của từng đường scattering trên tập train, còn SVM đưa các hệ số về [−1, 1]. Hai pipeline dùng chung họ đặc trưng nhưng có bước chuẩn hóa khác nhau. [Bảng 6, tr. 12](https://arxiv.org/pdf/1203.1513v2#page=12) mới là đối chiếu USPS cho cùng `order-2 scattering + PCA` với hai cách chuẩn hóa. Lỗi là 2,6% khi dùng `supremum` và 2,3% khi dùng `standard deviation`, chênh −0,30 pp. Cả hai đều có chuẩn hóa.

[D] Với G1, scale ảnh hưởng tương quan giữa đặc trưng và mức phạt L2. Khóa cách xử lý trước khi so sánh. [L2 normalization theo từng ảnh](https://scikit-learn.org/stable/modules/generated/sklearn.preprocessing.Normalizer.html) không cần ước lượng thống kê liên ảnh. Với `StandardScaler`, PCA và các `learned transforms`, chỉ fit trên phần train của từng fold rồi dùng lại để transform validation và test, kể cả trong LOO-CV. Đây là cách tránh [data leakage](https://scikit-learn.org/stable/common_pitfalls.html#data-leakage). P40 chưa xác lập một tổ hợp chuẩn hóa tối ưu cho mọi backbone.

### 2.5. Ba đối chứng bổ sung của D3

| So sánh từ nguồn gốc | Điều rút ra được |
|---|---|
| [P41, ResNet, Bảng 2](https://arxiv.org/pdf/1512.03385#page=5) | Trên ImageNet, top-1 error của plain-34 và ResNet-34 là 28,54% và 25,03%, chênh 3,51 pp. Nếu so ResNet-18 với ResNet-34 thì chênh 27,88 − 25,03 = 2,85 pp. Hai phép trừ thay đổi hai yếu tố khác nhau. |
| [P42, ConvNeXt, §2.1](https://arxiv.org/pdf/2201.03545#page=3) | Giữ ResNet-50 và cập nhật `training recipe` đưa top-1 accuracy từ 76,1% lên 78,8%, tăng 2,7 pp. Muốn đo riêng kiến trúc phải kiểm soát cả recipe. |
| [P43, DINOv2, Bảng 1](https://arxiv.org/pdf/2304.07193#page=8) | Bước thêm LayerScale và Stochastic Depth đưa k-NN từ 74,5% lên 75,4%, trong khi linear probe từ 83,2% xuống 82,0%. Đây là một trường hợp hai cách đánh giá thay đổi ngược chiều. |

## 3. G1 có đủ bằng chứng để làm đề tài chưa?

### 3.1. Đã tái tính được gì từ VIBES?

[A/C] Từ [cây dữ liệu tại commit 6e350f0](https://github.com/jorisguerin/vibes-fsl/tree/6e350f09ff620b5bf9a1f9363e616b53b21dfe6a/results), lấy đủ 8 CSV, nhóm theo tên tệp và classifier. Mỗi nhóm có 1.322 tên mô hình khác nhau, tổng cộng 31.728 dòng. Giữ mọi dòng có `score_val_1` đúng bằng giá trị cao nhất của nhóm, rồi tính khoảng biến thiên `100 × (max score_test_1 − min score_test_1)` trong tập đó. Đã đối chiếu cả số điểm validation phân biệt, điểm đỉnh, số mô hình đồng hạng và min/mean/max/range của test với [24 dòng tổng hợp](topics/03_model_selection_and_research_gaps/vibes-ties.csv). Các giá trị khớp ở độ chính xác lưu trong bảng.

| Classifier | Nhóm đồng hạng / tổng nhóm | Khoảng test lớn nhất |
|---|---:|---:|
| k-NN | 2/4 | 4,3889 pp |
| Logistic regression | 5/8 | 4,6200 pp |
| Nearest centroid | 3/8 | 5,2200 pp |
| SVM | 2/4 | 3,3600 pp |
| **Tất cả** | **12/24** | **5,2200 pp** |

**Ví dụ cụ thể.** Trong [CIFAR-10, 10 shots](https://github.com/jorisguerin/vibes-fsl/blob/6e350f09ff620b5bf9a1f9363e616b53b21dfe6a/results/cifar10_10shots.csv), 26 mô hình `nearest_centroid` cùng đạt 100% validation. Test của chúng trải từ 93,38% đến 98,60%. Khoảng 5,22 pp là chênh lệch giữa hai cực. Chọn mô hình bằng test cao nhất sẽ làm lộ đáp án.

[Hàm đánh giá](https://github.com/jorisguerin/vibes-fsl/blob/6e350f09ff620b5bf9a1f9363e616b53b21dfe6a/helpers.py#L110-L133) trả hai scalar `accuracy_score` và thời gian. [Script xuất kết quả](https://github.com/jorisguerin/vibes-fsl/blob/6e350f09ff620b5bf9a1f9363e616b53b21dfe6a/extract_all_backbone_performance.py#L30-L40) đặt một replicate. Hai tệp HDF5 chứa chỉ số split. Không có dự đoán từng ảnh trong bộ kết quả đã kiểm. Không có căn cứ nói tác giả đã xóa dữ liệu. [Bài VIBES, §5.2](https://bmva-archive.org.uk/bmvc/2025/assets/papers/Paper_788/paper.pdf) mô tả logistic regression và nearest centroid. Hai classifier còn lại có trong CSV. Tỷ lệ 12/24 thuộc phép tái tính trên kho mã.

### 3.2. P50 v2 đã trả lời đến đâu?

[B] Trong [*Does Group Robustness Survive a New Classifier Head?*, v2 ngày 09/12/2026](https://arxiv.org/abs/2610.06846v2), Deng, Lin và Yang nghiên cứu mức độ duy trì khả năng dự đoán ở nhóm yếu nhất khi thay `classifier head` và giữ cố định biểu diễn. Bài so sánh nhiều backbone có cách huấn luyện khác nhau. Điểm cần phân biệt là **tác giả so sánh nhiều backbone, còn quy tắc gần Rule B chọn L2 cho từng backbone**.

| Thành phần | P50 v2 trên CelebA-Std, quy trình chính | G1 dự kiến |
|---|---|---|
| Đối tượng lựa chọn | Giữ từng biểu diễn cố định, chọn hệ số phạt L2 cho head trong 7 giá trị từ 0 đến 10. | Giữ quy trình fit và L2 cố định, chọn một trong 8 backbone. |
| Nhãn được dùng | Chia validation 50/50 theo nhãn đích `y`. Một nửa fit head, nửa kia chọn L2. | Dự kiến 10 ảnh để fit head mỗi lớp. Mỗi quy tắc dùng cùng m ảnh validation mỗi lớp tại từng mức `m = m_val > 1`. |
| Cách chọn | `Raw head` và `class-balanced head` dùng `validation worst-class accuracy`, rồi `overall accuracy` nếu hòa. `Group-balanced head` dùng nhãn nhóm và chọn bằng validation WGA. | Rule B dùng `validation worst-class recall`, rồi `mean recall` nếu hòa. A chỉ xét trung bình. C chọn đều giữa các ứng viên cùng đỉnh. |
| Kết quả cần giải thích | `Test worst-group accuracy` (WGA) sau khi thay head, xét cả nhóm con trong cùng lớp. | `Test worst-class recall` của backbone được chọn, có ràng buộc về `test mean recall`. |
| Đối chứng quyết định | Giữ L2 cố định hoặc thay quy trình chọn L2 để xem kết quả so sánh cách huấn luyện backbone có bền không. | Giữ nguyên điểm của từng ứng viên, thay đúng một bước chọn, đo mức đổi quyết định và kết quả test ghép cặp. |

**Ba cụm từ cần đọc sát.** [§3.2, tr. 5](https://arxiv.org/pdf/2610.06846v2#page=5) và [Phụ lục A, tr. 16](https://arxiv.org/pdf/2610.06846v2#page=16) mô tả head dùng logistic regression trên đặc trưng đã chuẩn hóa. Lưới L2 gồm `0, 10⁻⁴, 10⁻³, 10⁻², 10⁻¹, 1, 10`.

- `Stratified solely by the task label` nghĩa là giữ cơ cấu nhãn đích khi chia. Số ảnh hai lớp vẫn có thể khác nhau. `Class-balanced` mô tả trọng số mẫu khi fit head. Cụm này không đảm bảo số ảnh mỗi lớp bằng nhau ở phần chọn L2.
- `Tie-broken by overall accuracy` nghĩa là chỉ dùng điểm phụ nếu nhiều ứng viên cùng đạt điểm chính cao nhất. Tiêu chí chính là giá trị nhỏ nhất trong các tỷ lệ đoán đúng theo nhãn thật, cùng dạng với min recall ở G1.
- `Worst-group` xét thêm thuộc tính nhóm. Trên CelebA-Std, một lớp tóc vàng chứa nhiều nhóm. [P50, tr. 6](https://arxiv.org/pdf/2610.06846v2#page=6) cho biết 94% mẫu tóc vàng trong validation là nữ. Điểm cả lớp có thể ít phản ánh nhóm nam tóc vàng. Tỷ lệ 94% mô tả cơ cấu nhóm trong lớp, chưa cho biết tần suất hòa giữa các giá trị L2.

[C] **Mức trùng với Rule B phụ thuộc vào mẫu số.** Với cùng m ở mọi lớp, `overall accuracy` bằng `mean recall`. Trong trường hợp này hai quy tắc xếp ứng viên theo cùng cặp tiêu chí. Với 10 ảnh lớp thứ nhất và 90 ảnh lớp thứ hai, giả sử hai ứng viên có recall lần lượt (100%, 50%) và (50%, 80%). Cả hai có min 50%. `Mean recall` chọn ứng viên đầu vì 75% > 65%, còn `overall accuracy` chọn ứng viên sau vì 77% > 55%. Đây là ví dụ tính tay. Chưa có bằng chứng P50 gặp chính lần đảo hạng này.

#### Đọc đúng ba chênh lệch của P50

[B/C] Cùng CelebA-Std, cùng `raw head` và 6 seed ghép cặp. Các cột giữa là **test WGA** trung bình do tác giả báo cáo. Cột cuối lấy BFR+GroupDRO trừ GroupDRO trong từng hàng.

| Xử lý L2 | GroupDRO | BFR+GroupDRO | Chênh lệch |
|---|---:|---:|---:|
| [Chọn trên validation, Bảng 1, tr. 8](https://arxiv.org/pdf/2610.06846v2#page=8) | 45,5% | 61,2% | +15,7 pp |
| [Giữ L2 = 0,1, Bảng 7, tr. 17](https://arxiv.org/pdf/2610.06846v2#page=17) | 44,8% | 65,7% | +20,9 pp |
| [Giữ L2 = 1,0, Bảng 7, tr. 17](https://arxiv.org/pdf/2610.06846v2#page=17) | 37,7% | 68,9% | +31,2 pp |

[Bảng 8, tr. 18](https://arxiv.org/pdf/2610.06846v2#page=18) cho phép kiểm từng cặp seed. Riêng GroupDRO đạt 85,7% với head gốc và 45,5% với `raw head` đã chọn L2. Đây lại là một so sánh khác, giữ cách huấn luyện backbone và thay head.

**Hệ quả cho G1.** Chênh lệch giữa hai cách huấn luyện backbone vẫn dương khi khóa L2, còn độ lớn thay đổi theo L2. Khóa một giá trị L2 bỏ cả bước chọn tham số. Ngay cả khi chẳng lần nào hòa, đổi L2 vẫn có thể đổi dự đoán. Do đó lấy 20,9 trừ 15,7 cũng không đo được tác động của phá hòa. Muốn đo tác động ấy phải giữ đúng tập ứng viên cùng đỉnh và thay cách chọn bên trong tập đó. Đây là phép B − C ở §3.4.

### 3.3. Research gap và novelty của G1

**Bối cảnh.** Mỗi `backbone` đã học cách biến ảnh thành vector đặc trưng. Giữ trọng số của nó cố định (`frozen`) và fit một classifier tuyến tính (`linear probe`) riêng cho từng backbone bằng cùng quy trình. Validation giúp chọn một ứng viên. Sau khi chọn, có thể fit lại head bằng cả train và validation. Test dùng để đánh giá lựa chọn đó trên ảnh mới.

**RQ1** — Khi mỗi lớp chỉ có ít ảnh validation có nhãn (`m_val > 1`), trong điều kiện nào việc chọn `frozen backbone` theo `worst-class recall` rồi phá hòa bằng `mean recall` (B) cải thiện `test worst-class recall` sau refit so với chọn theo `mean recall` (A) đủ để chấp nhận mức giảm `test mean recall` và chi phí lựa chọn?

**RG1** — Trong phạm vi tài liệu đã rà, còn thiếu bằng chứng để quyết định **khi nào nên để điểm của một lớp loại hết các backbone đang dẫn đầu về trung bình**. Với cùng ngân sách nhãn và cùng quy trình `linear probe`, cần phân biệt hai tình huống. Một lớp có thể liên tục bị dự đoán sai dù trung bình cao. Cũng có thể chỉ vài ảnh validation khiến backbone tốt bị loại, hoặc backbone thay thế cải thiện lớp ấy nhưng tạo ra một lớp yếu hơn. Chưa rõ có thể nhận diện trước tình huống nào chiếm ưu thế ở một pool mới và liệu dự báo ấy còn đúng sau khi refit head. [Hai pool CIFAR-10](#39-vì-sao-b-hơn-a-trên-4070-và-kém-a-trên-5592) gợi ra giả thuyết này.

`m_val` là **số ảnh validation có nhãn trên mỗi lớp**. Giữ `m_val = 1` làm kiểm tra riêng vì A và B đồng nhất theo thiết kế. Các mức cụ thể lớn hơn 1 sẽ được xác định trong protocol thực nghiệm.

#### Các nghiên cứu gần nhất đã giải quyết phần nào?

| Nguồn | Đã làm | Phần còn cần kiểm cho G1 |
|---|---|---|
| [P13, Yang và cộng sự, Bảng 5](https://proceedings.mlr.press/v202/yang23s/yang23s.pdf#page=7) | Trên 6 bộ dữ liệu, khoảng cách trung bình tới oracle trên **test WGA** khi chọn theo worst-class, balanced và overall accuracy lần lượt là −1,8, −2,7 và −15,0 pp. Balanced accuracy là đối chứng sát A nhất, xem §3.6. | Đổi sang mục tiêu `test worst-class recall`, cùng pool backbone và cùng ngân sách nhãn nhỏ. |
| [P13-C2, model_selection.py](https://github.com/YyzHarry/SubpopBench/blob/main/subpopbench/learning/model_selection.py#L218-L257) và [query.py](https://github.com/YyzHarry/SubpopBench/blob/main/subpopbench/utils/query.py#L135-L180) | Dòng 247 khai báo lớp ValWorstAccAttributeNo. Điểm là min recall theo lớp. Hàm kế thừa dùng `argmax` ở dòng 222, gọi `max` trên danh sách. Xếp hạng hyperparameter còn [sort rồi đảo thứ tự](https://github.com/YyzHarry/SubpopBench/blob/main/subpopbench/learning/model_selection.py#L20-L32). | Kết quả hòa có thể phụ thuộc thứ tự. Chưa đo độ lớn ảnh hưởng bằng việc chỉ đọc code. |
| [P14, Shimabucoro và cộng sự, bản arXiv, Bảng 4](https://arxiv.org/pdf/2307.02732v1#page=7) | CIFAR-FS có accuracy 71,65% với hold-out, 73,29% với LOO-CV, 73,44% với bootstrap và 80,11% với oracle. | Cần so cách tận dụng nhãn ở cùng tổng ngân sách. Bảng này đo accuracy. |
| [P50 v2, §3.2 và Phụ lục B](https://arxiv.org/pdf/2610.06846v2#page=17) | Đã dùng hai tiêu chí gần Rule B và thử giữ L2 cố định. | Đo trực tiếp hệ quả của việc đổi cách phá hòa trong cùng tập backbone đồng hạng. |
| [P19, MARLA, tr. 30](https://arxiv.org/pdf/2602.06924v3#page=30) | Chọn hyperparameter bằng `validation worst-class accuracy` khi thiếu nhãn nhóm, báo cáo WGA cho các phương án hiệu chỉnh. | Cần tách thay đổi do cách chọn khỏi thay đổi do chính phương pháp hiệu chỉnh. |
| [P15, VIBES, dữ liệu ở §3.1](https://github.com/jorisguerin/vibes-fsl/tree/6e350f09ff620b5bf9a1f9363e616b53b21dfe6a/results) và [P10, EGiME, tr. 17](https://arxiv.org/pdf/2610.27029v1#page=17) | Đã có bài toán chọn hoặc xếp hạng nhiều backbone khi ít nhãn. EGiME cho hạng trung bình khi hòa ở thứ hạng tham chiếu của 9 mô hình. | Cần biết lựa chọn cuối cùng có đổi và min recall trên test của **một mô hình** thay đổi bao nhiêu. |
| [Liu và cộng sự, tr. 5](https://arxiv.org/pdf/2609.39934v2#page=5) và [tr. 21](https://arxiv.org/pdf/2609.39934v2#page=21) | Lọc checkpoint theo source accuracy, xét độ tin cậy qua negative log-likelihood (NLL) và class-wise calibration error (CwECE), ưu tiên accuracy rồi bước sớm hơn nếu hòa. Có báo `worst-class accuracy`. | Các đối chứng ở tr. 21 giữ cùng cách phá hòa khi đổi metric. G1 giữ cùng metric chính khi so B với C. |
| [Nikolaou, tr. 6](https://arxiv.org/pdf/2612.00586v1#page=6) và [tr. 24](https://arxiv.org/pdf/2612.00586v1#page=24) | Tính `selection regret` với kết quả trung bình khi hòa. Tác giả còn thử dùng meta-model để chọn trong vòng một `standard error` so với điểm tốt nhất. Kết quả tùy cách validation. | Đã có tiền lệ đo hệ quả của `tie-breaking`. G1 xét **đồng hạng chính xác** do số ảnh đúng theo từng lớp nhận ít giá trị và đo hệ quả trên lớp thấp nhất. |

[C] **Điều còn thiếu trong phạm vi đã đọc** là mối liên hệ giữa ba đại lượng sau trên cùng các lần chọn. Mối liên hệ này quyết định liệu người đang dùng tiêu chí trung bình có lý do để thay đổi.

1. **Khả năng phân biệt.** Với m nhãn mỗi lớp, tiêu chí min loại được bao nhiêu ứng viên và có loại ứng viên dẫn đầu về trung bình hay không? Số lần đồng hạng tự nó chưa trả lời được.
2. **Khả năng chọn đúng.** Khi tiêu chí min làm đổi quyết định, backbone mới có thực sự nâng mức thấp nhất trên ảnh chưa dùng để chọn hay chỉ thắng ở vài ảnh validation? Cần tính cả lần có hại và lần không đổi.
3. **Giá trị riêng của tiêu chí phụ.** Trong tập đã lọc, ưu tiên trung bình cao hơn có tốt hơn chọn đều không? Nếu có, mức lợi có còn đáng kể khi tính cả những lần tiêu chí phụ không có cơ hội tác động?

**Vì sao kết quả từ P50 có thể thay đổi khi chuyển sang G1?** Trong một lần chọn L2, các head cùng nhìn một biểu diễn. Khi đổi backbone, biểu diễn cũng thay đổi. Hai backbone có thể phân biệt tốt những lớp khác nhau, nên lớp quyết định điểm min có thể thay đổi. Với rất ít ảnh, chỉ một dự đoán sai cũng có thể đẩy một ứng viên ra khỏi tập đứng đầu. Cần kiểm xem thứ hạng này có lặp lại trên mẫu validation khác và mức thấp nhất có tăng trên test hay không. Đó là giả thuyết về cơ chế có thể kiểm tra.

#### Đóng góp nào có thể bảo vệ?

- **Novelty thực nghiệm đề xuất.** Xác định khi nào nên chấp nhận giảm `mean recall` (M) validation để tăng `worst-class recall` (W) validation. So A với H (chỉ thu hẹp tập dẫn đầu nếu còn ứng viên đứng đầu cả hai điểm), rồi so H với B (cho phép loại hết tập dẫn đầu). Đo riêng B − C để biết giá trị của việc phá hòa bằng mean sau khi đã ưu tiên min. P50 v2 chọn L2 cho từng biểu diễn. G1 kiểm tra quyết định đổi biểu diễn và kết quả sau refit.
- **Giả thuyết có thể bác bỏ.** Ở cùng ngân sách nhãn, B − H sẽ lớn hơn trên các pool mà lớp yếu của ứng viên dẫn đầu lặp lại qua các mẫu ảnh và có ứng viên thay thế tốt trên lớp ấy mà không tạo ra điểm thấp hơn ở lớp khác. Nếu quan hệ này biến mất trên pool chưa dùng xây dựng giả thuyết, chỉ báo cáo kết quả từng pool. Không khuyến nghị chọn rule theo dấu hiệu đó.
- **Đóng góp về cách đánh giá.** Giữ nguyên dự đoán, tách hiệu quả toàn quy tắc khỏi hiệu quả của bước phụ, rồi so với cách dùng xác suất và cách tái sử dụng nhãn. Có thể bàn giao bảng kết quả ghép cặp cùng dữ liệu theo ảnh trong giới hạn giấy phép. Phép trừ, cách lấy trung bình khi hòa và từng metric riêng đều đã có cơ sở sẵn.

[D] **Cách kiểm dự báo trước khi mở test.** Trong dữ liệu phát triển, mô phỏng cùng quy trình chọn trên các fold tách ảnh. Ở các lần loại hết, ghi (i) tần suất lớp yếu của A trên validation tiếp tục ở đáy trên fold khác và (ii) mức thay đổi recall trên chính lớp đó so với mức thay đổi W khi tính lại lớp thấp nhất. Dùng cùng cách chia trọng số khi hòa như §3.9. Tách biệt trường hợp không có lần loại hết với trường hợp có nhưng hiệu quả gần 0. Khóa cách dự báo dấu và độ lớn B − H theo pool, rồi đánh giá trên task hoặc pool giữ riêng. So với dự báo chỉ dùng m và tỷ lệ hòa. Mọi nhãn dùng để dự báo phải nằm trong ngân sách hoặc được hạch toán riêng. Nếu chỉ có dữ liệu để giải thích hồi cứu thì dừng ở mức mô tả.

Kết quả chính vẫn là **B − A trên mọi lần chọn sau refit**. Một dự báo đúng dấu ở các lần loại hết chưa đủ để đổi quy tắc nếu chúng quá hiếm, lợi ích chung nhỏ hơn δ, mức giảm M vượt ε hoặc chi phí vượt ngân sách. Đối chiếu thêm với worst-class cross-entropy, Brier và LOO-CV ở §3.5.

**Giới hạn của tuyên bố.** Chưa đủ cơ sở nhận G1 là thuật toán mới, Rule B là phát minh đầu tiên, Rule E chắc chắn tốt hơn hay mọi bộ dữ liệu đều gặp hiện tượng này. Chỉ đổi tên dataset, số backbone hoặc m sẽ là đóng góp yếu. Một bảng xếp hạng A–E trên một split cũng chưa giải thích được cơ chế.

[C] Độ tin cậy **cao** với kết luận P50 đã dùng cấu trúc chọn rất gần B, **có giới hạn** với nhận định còn khoảng trống trong văn liệu. Chưa có ước lượng cho hiệu quả G1 trên dữ liệu dự kiến. Phạm vi rà cứu và giới hạn trích dẫn ở §6.3–6.4.

### 3.4. Khi nào phá hòa làm đổi quyết định?

[C] Trong một lần chọn, gọi `r(f,c)` là số ảnh lớp c mà backbone f cùng head của nó đoán đúng chia cho m. Gọi `W(f)` là giá trị nhỏ nhất trong các `r(f,c)` và `M(f)` là trung bình đều trên các lớp. **S là tập tất cả backbone có W cao nhất**. Điểm được tính từ số đúng gốc, tránh làm tròn phần trăm trước khi xét hòa.

| Quy tắc | Tập được xét | Chọn thế nào? |
|---|---|---|
| A | Mọi backbone | Chọn M cao nhất. |
| B | Chỉ trong S | Chọn M cao nhất trong S. |
| C | Chỉ trong S | Chọn đều giữa tất cả thành viên S. |

Với A và B, nếu bước cuối còn nhiều ứng viên thì cũng chọn đều. Vì vậy nói hai quy tắc “giống nhau” ở đây nghĩa là mọi ứng viên nhận cùng xác suất chọn dưới hai quy tắc. Khi đánh giá, có thể tính chính xác kỳ vọng thay vì rút ngẫu nhiên một lần.

| Trạng thái của S | Điều biết ngay từ validation | Điều còn phải đo trên test |
|---|---|---|
| Một ứng viên duy nhất | B = C. B vẫn có thể khác A. | Nếu B khác A, chọn theo min có giúp lớp yếu nhất không? |
| Một phần pool đồng hạng ở đỉnh | B khác C khi các M trong S khác nhau. B vẫn bằng A nếu mọi ứng viên đứng đầu theo M đều thuộc S. | Lợi ích do lọc và do phá hòa cùng chiều hay triệt tiêu nhau? |
| Toàn bộ pool đồng hạng | B = A, kể cả khi điểm chung lớn hơn 0. C chọn đều cả pool. | B có thể hơn C dù dùng min không đem lại lợi ích nào so với A. |

**Trường hợp đáng chú ý nhất.** Muốn cả bước lọc và bước phá hòa đều làm thay đổi lựa chọn trong cùng một lần, phải đồng thời có hai điều kiện. Ít nhất một ứng viên dẫn đầu về M bị loại khỏi S, và các ứng viên trong S có điểm M khác nhau. Nếu chỉ có một ứng viên đứng đầu theo M, điều kiện thứ nhất nghĩa là chính ứng viên ấy bị loại. Có thể đếm trực tiếp các lần này bằng validation, rồi kiểm tra tác động trên test. Trường hợp này chỉ có thể xảy ra khi một phần pool đồng hạng ở đỉnh.

**Vì sao ít nhãn có thể làm tiêu chí min mất tác dụng?** Mỗi lớp chỉ có m + 1 mức recall từ 0 đến 1, nên W cũng chỉ có m + 1 mức. Với m = 2 và 8 ứng viên, chắc chắn có điểm lặp ở đâu đó. Đỉnh vẫn có thể chỉ có một ứng viên. Ngược lại, để W bằng 0, mỗi backbone chỉ cần trượt toàn bộ ảnh của **một** lớp. Lớp đó có thể khác nhau giữa các backbone.

[C] **Minh họa theo xác suất, chưa dùng dữ liệu thực.** Giả sử một backbone có xác suất đúng 80% trên từng ảnh ở cả 100 lớp và các lần đoán đúng sai độc lập. Xác suất trượt cả m ảnh của một lớp là `0,2^m`. Xác suất có ít nhất một lớp như vậy là `P(W = 0) = 1 − (1 − 0,2^m)^100`.

| Ảnh validation mỗi lớp | Mức tăng khi đúng thêm một ảnh trong lớp | Xác suất W = 0 của một backbone trong ví dụ |
|---:|---:|---:|
| 2 | 50 pp | 98,31% |
| 4 | 25 pp | 14,80% |
| 8 | 12,5 pp | 0,026% |

Nếu cả 8 backbone đều thỏa giả định trên, tại m = 2, xác suất có ít nhất một backbone đạt W > 0 tối đa bằng tổng 8 xác suất riêng. Vì thế xác suất **cả tám cùng bằng 0** ít nhất là `1 − 8 × 0,96^100 ≈ 86,50%`. Cận này không đòi hỏi các backbone độc lập với nhau. Trên dữ liệu thật, độ khó từng lớp khác nhau và ảnh có thể phụ thuộc cùng nguồn. Các con số chỉ minh họa vì sao số lớp và số nhãn có thể thay đổi khả năng phân biệt, không dự báo tỷ lệ trên CIFAR-100.

#### Ví dụ tính tay với ba backbone

[C] Giả sử có 3 lớp và 4 ảnh validation mỗi lớp. Cột cuối là kết quả test **giả định** để minh họa cách tính. Chỉ mở cột này sau khi đã chốt lựa chọn.

| Backbone | Số ảnh đúng trong 3 lớp | W trên validation | M trên validation | Min recall trên test |
|---|---|---:|---:|---:|
| X | 4, 4, 1 | 25% | 75,00% | 50% |
| Y | 3, 3, 2 | 50% | 66,67% | 60% |
| Z | 2, 2, 3 | 50% | 58,33% | 30% |

A chọn X vì có 9/12 ảnh đúng. Điểm W loại X nên S còn Y và Z. B chọn Y vì 8/12 lớn hơn 7/12. C cho Y và Z mỗi bên xác suất 1/2. Gọi T là kỳ vọng `test worst-class recall` của một lần chọn một backbone. Ta có `T(A) = 50%`, `T(B) = 60%` và `T(C) = (60% + 30%)/2 = 45%`. Tính min từng backbone rồi mới lấy kỳ vọng. Gộp dự đoán thành ensemble sẽ đánh giá một hệ thống khác.

**Cách đọc kết quả** dùng đẳng thức `T(B) − T(A) = [T(C) − T(A)] + [T(B) − T(C)]`.

| So sánh | Kết quả ví dụ | Ý nghĩa |
|---|---:|---|
| B − A | **+10 pp** | Lợi ích ròng khi thay quy tắc đang dùng. |
| C − A | −5 pp | Chuyển từ chọn theo trung bình sang lọc theo min rồi chọn đều. |
| B − C | +15 pp | Trong đúng S, dùng trung bình để phá hòa thay cho chọn đều. |

B tốt hơn A 10 pp trong ví dụ dù C kém A 5 pp. Vì hai thành phần có thể trái dấu, báo giá trị bằng pp và ghi rõ mốc C. Không diễn giải B − C như một phần trăm đóng góp nhân quả cố định.

**Đổi một chi tiết.** Giữ cột test, đổi số đúng của Y thành (4, 3, 1) và Z thành (3, 3, 1). Nay cả ba đều có W = 25%. A và B cùng chọn X nên B − A bằng 0. C đạt kỳ vọng (50% + 60% + 30%)/3 = 46,67%, do đó B − C vẫn dương 3,33 pp. **Chỉ báo B hơn C sẽ dẫn đến khuyến nghị đổi baseline thiếu căn cứ.**

[D] Với mỗi m, báo cả tỷ lệ xuất hiện của từng trạng thái, số ứng viên cùng đỉnh và chênh lệch trong từng trạng thái. Kết quả chung là tổng các chênh lệch có trọng số bằng tần suất từng trạng thái, tính trên cùng tập lần chọn. Trạng thái không xuất hiện thì ghi “không có quan sát”. Luôn báo B − A và B − C trên toàn bộ lần chọn để biết lợi ích thực tế, bên cạnh kết quả riêng khi có hòa.

### 3.5. Thiết kế kiểm chứng G1

[D] Cụ thể hóa [Pathway A](topics/03_model_selection_and_research_gaps/research-pathways.md) và [D5_reason, §3](D5_reason.md). Các thông số dưới đây là **đề xuất**. Chưa có pilot hay kết quả của nhóm.

#### Giữ cố định những gì?

1. **Dữ liệu và ngân sách.** [CIFAR-100](https://www.cs.toronto.edu/~kriz/cifar.html) có 100 lớp, 500 ảnh train và 100 ảnh test mỗi lớp. Lấy train và validation từ phần train chính thức, giữ nguyên test đến khi khóa quy trình. Kiểm tra trùng ảnh và nguồn trước khi chia. Nếu đủ nguồn lực, dùng FGVC-Aircraft hoặc DTD để xem kết luận có lặp lại khi độ khó giữa lớp thay đổi. Báo riêng từng bộ.
2. **Pool và head.** Khóa phiên bản, checkpoint, tầng lấy feature và preprocessing cho ResNet-50, ConvNeXt-B, ViT-B/16, DINOv2 B/14 và L/14, CLIP B/16 và L/14, SigLIP B/16. Giữ backbone cố định. Chuẩn hóa L2 từng vector, fit `StandardScaler` chỉ trên phần train của từng fold. Giữ cùng solver và hệ số L2 của `logistic regression`. Việc chọn thêm L2 cho riêng một quy tắc sẽ tạo thêm một biến.
3. **So sánh ghép cặp.** Dự kiến 5 train split, mỗi split 10 ảnh train mỗi lớp. Trong mỗi split, lấy 200 mẫu validation phân tầng với các tập lồng nhau tại các mức m > 1. Các mức cụ thể sẽ được xác định trong protocol thực nghiệm và khóa trước khi xem test. Từng lần so A–E dùng đúng cùng ảnh và cùng dự đoán ứng viên. Lưu cả xác suất chọn cuối cùng của từng ứng viên trước khi mở test. Kiểm tra m = 1 riêng. Nếu có ứng viên đúng hết, cả A và B cùng giữ toàn bộ ứng viên hoàn hảo. Nếu không, mọi W đều bằng 0. Hai trường hợp đều phải có A = B.
4. **Kết quả sau chọn.** Đề xuất dùng kết quả sau khi refit head trên toàn bộ 10 + m ảnh mỗi lớp làm kết quả chính. Refit riêng từng ứng viên có xác suất được chọn dương để tính kỳ vọng đúng cho mỗi rule. Cùng ứng viên và split dùng chung một kết quả refit. Báo thêm kết quả giữ nguyên head fit trên 10 ảnh để xem quyết định có còn hữu ích sau refit. Khi tăng m, số ảnh refit cũng tăng. Vì thế so A và B tại cùng m trước khi diễn giải xu hướng theo m.

#### Đối chứng nào trả lời câu hỏi nào?

| Đối chứng | Cách thực hiện | Ý nghĩa và giới hạn |
|---|---|---|
| A, B, C | Dùng quy tắc ở §3.4. Chỉ B và C cùng giới hạn trong S. | B − A là so sánh chính. B − C đo tác động của tiêu chí phụ so với chọn đều trong S. |
| H (đề xuất sau §3.9) | Chọn đều trong giao của nhóm dẫn đầu M với S nếu giao khác rỗng. Nếu giao rỗng, dùng A. | H − A chỉ đo những lần lọc bớt nhóm dẫn đầu. B − H chỉ đo những lần loại hết nhóm ấy. Dùng lại kết quả ứng viên của A và B. |
| D | Tối đa hóa trung bình recall của 20% lớp thấp nhất, tức 20 lớp với CIFAR-100. | Kiểm tra xem dựa vào nhiều lớp thấp điểm có ổn định hơn dựa vào một cực tiểu. |
| E | Tính `cross-entropy` trung bình từng lớp. Với mỗi backbone lấy giá trị lớn nhất rồi chọn backbone có giá trị đó thấp nhất. Dùng `multiclass Brier score` làm đối chứng về loss. | Hai mô hình đoán sai cùng số ảnh có thể gán xác suất nhãn thật rất khác nhau. E có thể phân biệt chúng, nhưng vẫn có thể hòa và thay cả tiêu chí chính. Lớp có loss lớn nhất có thể khác lớp có recall thấp nhất. |
| `Leave-one-out cross-validation` (LOO-CV) | Trên đúng 10 + m ảnh mỗi lớp, giữ lại lần lượt một ảnh, fit lại trên phần còn lại. Gộp dự đoán ngoài fold rồi áp dụng cùng tiêu chí và cách xử lý hòa đã chốt, chẳng hạn B. | Đối chiếu cách dùng nhãn với hold-out. Số lần fit tăng và số ảnh tham gia fit từng fold thay đổi. |
| Một backbone định trước | Nếu muốn trả lời thêm câu hỏi về chi phí, chốt một checkpoint khả thi trước khi xem điểm. Cho nó cùng ngân sách nhãn cuối. | Đo giá trị của việc tìm kiếm trong pool so với bỏ hẳn bước tìm kiếm. |

[D] Với D và E, khóa cùng quy ước chọn đều khi còn hòa. Nếu muốn biết `cross-entropy` có phá hòa tốt hơn `mean recall`, chỉ áp dụng loss trong S và so với B. Dùng E trên cả pool trả lời câu hỏi rộng hơn. Cần tách hai phép thử này khi diễn giải đề xuất coi E là phương pháp chủ lực trong `D5_reason.md`.

#### Đo gì trước và sau khi mở test?

- **Chỉ cần validation.** Ghi tỷ lệ đồng hạng ở đỉnh, tỷ lệ toàn pool cùng W = 0, số ứng viên trong S, tỷ lệ A khác B và B khác C. So phân bố xác suất chọn để tránh nhầm hai lần rút ngẫu nhiên khác nhau với hai chính sách khác nhau. Nếu A = B ở mọi lần, B − A bằng 0 trên các lần đó với mọi test, miễn cùng head và cùng chế độ refit.
- **Một cận kiểm tra nhanh [C].** Gọi d là tỷ lệ lần chọn có A khác B, tính từ 0 đến 1. Độ lớn của chênh lệch trung bình B − A trên toàn bộ lần chọn tối đa là `100 × d` pp. Các lần giống nhau đóng góp 0, các lần còn lại lệch tối đa 100 pp. Ví dụ chỉ 1% lần khác nhau thì lợi ích trung bình tối đa là 1 pp. Đây là cận trên những lần đã xét, còn tần suất trên mẫu mới có độ bất định riêng.
- **Sau khi khóa và mở test.** Báo chênh lệch ghép cặp của `test worst-class recall` theo pp, `test mean recall`, tỷ lệ tốt hơn, ngang nhau và kém hơn. Lưu tên lớp chạm min, kể cả nhiều lớp cùng min, và thay đổi recall của cùng từng lớp. Cách này phát hiện trường hợp min tăng nhưng một lớp cụ thể giảm như P06. Bảo vệ một lớp được chỉ định từ đầu là mục tiêu riêng.
- **Độ bất định.** Khóa một dataset và một m làm điều kiện chính trước test. Chọn trước δ là mức tăng tối thiểu đáng đổi và ε là mức giảm trung bình tối đa chịu được, cả hai tính bằng pp. Dùng khoảng tin cậy ghép cặp 95% cho chênh lệch. Khi ước lượng sai số, giữ các lần lấy mẫu thuộc cùng train split trong cùng cụm, luôn so các rule trên cùng ảnh test và xem xét độ chồng lặp giữa các split. 5 × 200 lần chọn không tạo ra 1.000 train split độc lập. Năm split có thể chưa đủ cho khoảng chính xác. Phân biệt kết luận trên test cố định với suy rộng sang ảnh mới, khi đó cần đánh giá cả biến thiên do lấy mẫu ảnh và tính lại min trên từng mẫu.
- **Khả năng tái kiểm.** Lưu phiên bản dữ liệu, ID ảnh và nguồn, nhãn thật, nhãn dự đoán, split, lần lấy mẫu, m, backbone, chế độ refit, seed, lỗi fit và xác suất nhãn thật. Để tính Brier cần thêm vector xác suất hoặc tổng bình phương các xác suất. Chỉ `max_prob` và `true_class_prob` chưa đủ trong trường hợp tổng quát. Chốt trước xử lý lần fit thất bại để các rule giữ cùng pool.
- **Chi phí.** Đo thời gian trích feature, fit, chọn, refit và dung lượng cache trên cùng thiết bị. Với K lớp, tập mức validation L và thiết kế trên, số lượt fit trực tiếp của LOO-CV trước refit là `5 × 200 × 8 × K × Σ(m thuộc L) (10 + m)` nếu không tái sử dụng. Dự toán phụ thuộc L. Có thể cân nhắc stratified k-fold nếu cần giảm số lần fit và báo riêng lựa chọn đó.

### 3.6. Phản biện G1 từ các công trình gần nhất

**Phán quyết của reviewer [C] — Yêu cầu sửa lớn, chưa qua D4.5.** Nếu bài báo chỉ đề xuất Rule B rồi so năm quy tắc trên CIFAR-100, tôi sẽ đề nghị từ chối vì đóng góp quá hẹp. Trong phạm vi đã kiểm đến 28/12/2026, **chưa tìm thấy một công trình trả lời đồng thời** hai câu hỏi sau trên lựa chọn một `frozen backbone` cho phân loại ảnh nhiều lớp với ít nhãn.

1. Khi nào lọc theo min recall làm thay đổi quyết định so với `mean recall` và mang lại mức tăng hữu ích trên `test worst-class recall` sau cùng quy trình refit?
2. Trên đúng tập đồng hạng ở đỉnh, phá hòa bằng `mean recall` thay vì chọn đều có thay đổi kết quả test đủ lớn để ảnh hưởng đến quyết định trên toàn bộ lần chọn không?

Các thành phần riêng lẻ đều có tiền lệ gần. Một nghiên cứu dùng tên khác hoặc số nhãn khác vẫn có thể giải quyết G1 nếu kết quả của nó đủ để ra hai quyết định trên.

#### R1. So với đúng baseline thì tiền lệ mạnh đến đâu?

[B/C] [P13, Phụ lục B.3, tr. 17](https://proceedings.mlr.press/v202/yang23s/yang23s.pdf#page=17) định nghĩa `balanced accuracy` là trung bình recall theo lớp. Mã [ValBalancedAcc](https://github.com/YyzHarry/SubpopBench/blob/4d3dbbe21029666ef19d040e110ec22908640c5b/subpopbench/learning/model_selection.py#L358-L365) dùng đúng metric của A. [ValWorstAccAttributeNo](https://github.com/YyzHarry/SubpopBench/blob/4d3dbbe21029666ef19d040e110ec22908640c5b/subpopbench/learning/model_selection.py#L247-L255) dùng min recall. **Bản đối chiếu trước đã bỏ sót hàng sát Rule A nhất.** Ba cột điểm dưới đây ghi chênh lệch với oracle trên test WGA theo pp, càng gần 0 càng tốt. Hiệu số cuối là Max worst-class trừ Max balanced. Cột cuối lấy hiệu giữa hai tiêu chí.

| Nguồn | Max worst-class | Max balanced, gần A | Max overall | Worst-class trừ balanced |
|---|---:|---:|---:|---:|
| [Bảng 5, 6 bộ, tr. 7](https://proceedings.mlr.press/v202/yang23s/yang23s.pdf#page=7) | −1,8 | −2,7 | −15,0 | **+0,9 pp** |
| [Bảng 12, 12 bộ, tr. 21](https://proceedings.mlr.press/v202/yang23s/yang23s.pdf#page=21) | −2,4 | −3,4 | −10,2 | **+1,0 pp** |

Trừ hai trung bình đã làm tròn trong Bảng 5 cho +13,2 pp nếu lấy `overall accuracy` làm mốc. Đổi sang `balanced accuracy` chỉ còn +0,9 pp. Trong Bảng 12, theo điểm công bố, min hơn trung bình ở 10 bộ, ngang ở CXRMultisite và kém 0,6 pp ở CelebA. Hai bảng có dữ liệu chồng lặp. Chưa có khoảng tin cậy ghép cặp của các hiệu số này từ bảng tổng hợp. Các số trên **không ước lượng B − A của G1** vì đích là WGA, cách xử lý hòa khác và P13 chọn cấu hình trong quá trình huấn luyện. Cũng chưa thể dùng chúng để đặt δ cho G1.

#### R2. Các paper khác đã giải quyết phần nào?

| Đối chứng đã đọc [B] | Bằng chứng có thể bác bỏ tuyên bố rộng | Phần còn phân biệt được với G1 [C] |
|---|---|---|
| [Zhao và cộng sự, CCDB, Hình 7 và §10.1, tr. 14](https://arxiv.org/pdf/2504.17314v3#page=14) | Trên validation cân bằng lớp, tác giả đã đối chiếu điểm trung bình và `worst-class accuracy` theo quá trình huấn luyện trên bốn bộ dữ liệu. Cả hai có thể chọn được vùng có test WGA cao. | **Đã có so sánh hai mục tiêu trên validation cân bằng.** Còn thiếu chênh lệch khi chọn backbone từ pool cố định và thay đúng bước phá hòa ở m nhỏ. |
| [LaBonte và cộng sự, NeurIPS 2024, Bảng 1, tr. 7](https://papers.nips.cc/paper_files/paper/2024/file/dc4db2ff2c1aefce3b594f821ea82fe6-Paper-Conference.pdf#page=7) | Chọn theo worst-class và theo WGA dẫn đến cùng phương án cân bằng lớp trên Waterbirds, CelebA và CivilComments trong bảng. | **Có tiền lệ hai tiêu chí cho cùng lựa chọn.** Phải báo tỷ lệ chọn khác. Đây là lựa chọn cách cân bằng lớp và có đối chứng dùng nhãn nhóm. |
| [Zhang và cộng sự, *Boundary Mass*, §5.2.4, tr. 9](https://arxiv.org/pdf/2611.11525v1#page=9) và [Bảng 27–28, Hình 7, tr. 22](https://arxiv.org/pdf/2611.11525v1#page=22) | Trên 40 cặp lớp CIFAR-100, 4 frozen backbone, tác giả đã xét chọn hai bước, `near ties` và độ ổn định khi refit với 2, 5, 10 nhãn mỗi lớp. Với 2 nhãn, mức đồng thuận về backbone của phương án kết hợp là 57,2%, về ngân sách là 92,0%. | **Đây là tiền lệ gần nhất về chọn backbone.** [Mã shortlist_policy](https://github.com/qqaqq-code/boundary_mass/blob/93f2f54114fe5e5c176bc5eebf7b69e0ee103d56/experiments/near_tie_selection.py#L87-L111) giữ k ứng viên theo ngân sách dự đoán rồi dùng điểm hình học. Regret tính bằng số ảnh mỗi lớp để đạt mục tiêu accuracy. G1 giữ mọi ứng viên có min cao nhất, đo pp trên lớp thấp nhất. |
| [Marchenko và Somov, Phụ lục F, Bảng 17, tr. 24](https://arxiv.org/pdf/2611.40858v1#page=24) | Trên pool prompt cố định, 72 quy trình kết hợp cách phân bổ nhãn, metric, phạt độ dài và ba cách phá hòa. Mỗi quy trình dùng 200 lần lấy mẫu. Trên MultiNLI, tỷ lệ thắng có ý nghĩa theo `worst-group balanced accuracy` dao động từ 0 đến 93,5%. Phạt độ dài giải thích 92,2% biến thiên này, tác giả không ghi nhận phần đóng góp của cách phá hòa. | **Đã có tiền lệ tách ảnh hưởng của tie-breaking.** Kết quả bằng 0 giới hạn ở phân tích đó. Ba cách là lấy prompt đầu, ngẫu nhiên hoặc ngắn nhất. Đối chứng trung bình trong S và mức tăng recall khi chọn backbone ảnh vẫn cần kiểm. |
| [Wang và cộng sự, ProME, thuật toán tr. 6–7](https://arxiv.org/pdf/2608.13190v1#page=7) | Fit cùng họ head cho từng encoder ứng viên rồi xếp hạng cặp encoder–head bằng validation WGA có nhãn nhóm. | **Đã có tiền lệ căn chỉnh bước chọn với head dùng sau cùng.** G1 phải báo trước và sau refit, kiểm tra mức phụ thuộc vào nhãn nhóm và lượng nhãn cho phép. |
| [Narasimhan và Menon, thuật toán 1, tr. 3](https://papers.neurips.cc/paper_files/paper/2021/file/9713faa264b94e2bf346a1bb52587fd8-Paper.pdf#page=3), [thiết kế, tr. 7–8](https://papers.neurips.cc/paper_files/paper/2021/file/9713faa264b94e2bf346a1bb52587fd8-Paper.pdf#page=7) và [Wang và cộng sự, *Robust Distillation*, tr. 7–9](https://arxiv.org/pdf/2206.06479v1#page=7) | Tối ưu `worst-case recall`, điều chỉnh theo lớp bằng validation và chọn tham số hiệu chỉnh để nâng điểm lớp yếu đều có tiền lệ. | **Mục tiêu min và sử dụng validation đã có.** Các phương pháp thay đổi quá trình học hoặc hiệu chỉnh dự đoán. G1 cần chứng minh giá trị của việc chỉ đổi quy tắc chọn trong pool. |

[B] Hai đối chứng khác cũng giới hạn tuyên bố về quy tắc hai bước. [CAPRA, tr. 4](https://arxiv.org/pdf/2607.09102v1#page=4) dùng macro-F1 để phá hòa sau tiêu chí bảo vệ nhóm yếu theo trục phân tích. [Fisher-Glass, tr. 35](https://arxiv.org/pdf/2611.12702v1#page=35) xét các ứng viên cách WGA validation tốt nhất tối đa 0,02 rồi dùng tiêu chí phụ. Đọc `near tie` là gần điểm theo một ngưỡng. `Exact tie` trong G1 là bằng nhau đúng theo số ảnh đúng ở lớp có recall thấp nhất.

**Novelty còn lại, có điều kiện [D].** Các tiền lệ trên giới hạn mức có thể tuyên bố về metric, cách phá hòa và chọn hai bước. Giá trị đề xuất ở §3.3 là kiểm tra xem có dự báo được **lúc nào nên bỏ cả nhóm dẫn đầu về trung bình** trên pool mới sau refit. Đẳng thức B − A = (H − A) + (B − H) là công cụ đo. Hai kết quả trái dấu ở §3.9 mới đủ để đặt giả thuyết.

### 3.7. Kiểm tra độc lập trên dự đoán công khai

**Phát hiện [C].** Nếu chỉ có 4 ảnh mỗi lớp, bốn mô hình trong kho ImageNet-X gần như chắc chắn cùng có `worst-class recall` bằng 0 theo cách lấy mẫu dưới đây. Khi đó B = A. Đây là bằng chứng thực tế cho **nguy cơ tiêu chí min mất tác dụng**, chưa cho biết B có cải thiện kết quả trên CIFAR-100.

#### Dữ liệu và phép tính

[A] Dùng [ImageNet-X của Idrissi và cộng sự](https://arxiv.org/abs/2211.01866), bản ghi GitHub `df7fd54`. Ghép [nhãn gốc](https://github.com/facebookresearch/imagenetx/blob/df7fd54e8379f916b8fca793069a011ead0164bb/imagenet_x/annotations/filename_label.csv) với [cả bốn CSV dự đoán](https://github.com/facebookresearch/imagenetx/tree/df7fd54e8379f916b8fca793069a011ead0164bb/model_predictions/base) bằng `file_name`. Mỗi tệp có cùng 50.000 tên ảnh duy nhất. Dùng `predicted_class` so với `label` của 1.000 lớp, mỗi lớp 50 ảnh. Không dùng nhãn yếu tố biến đổi hoặc nhãn ReaL. Đây là phép tính lại trên đầu ra có sẵn của ImageNet validation.

| Mô hình trong tệp | Mean recall trên đủ 50 ảnh/lớp | Số đúng ở lớp thấp nhất | Worst-class recall |
|---|---:|---:|---:|
| DINO | 76,754% | 3/50 | 6% |
| ResNet50 | 76,130% | 9/50 | 18% |
| SimCLR | 68,142% | 6/50 | 12% |
| ViT | 78,006% | 10/50 | 20% |

[C] Giả định lấy đều m ảnh **không hoàn lại** trong từng lớp, độc lập giữa các lớp. Bốn mô hình dùng đúng cùng các ảnh đó. Gọi N là số mô hình có ít nhất một dự đoán đúng ở **mọi** lớp, tức số mô hình có W > 0. Xác suất dưới đây tính trên mọi tập con thỏa cách lấy mẫu, có điều kiện trên các CSV cố định. Không tạo split thí nghiệm hay sinh dự đoán mới.

| m | P(N = 0), cả bốn có W = 0 | P(N = 1), chỉ một mô hình có W > 0 | P(N ≥ 2), ít nhất hai mô hình có W > 0 |
|---:|---:|---:|---:|
| 2 | 1 − 5,40 × 10⁻³⁵ | 5,40 × 10⁻³⁵ | 4,46 × 10⁻⁶⁰ |
| 4 | 0,999998961 | 1,03905 × 10⁻⁶ | 1,055 × 10⁻¹² |
| 8 | 0,640544 | 0,309264 | 0,050192 |

**Hệ quả trực tiếp cho phản biện.**

- **N = 0.** Tất cả có min bằng 0, B = A. Ở m = 4, xác suất B có thể khác A tối đa khoảng 0,000104%. Theo cận §3.5, độ lớn chênh lệch **kỳ vọng** giữa B và A tối đa khoảng 0,000104 pp với cùng quy trình đánh giá cho mỗi ứng viên. Đây là cận toán học trên pool này, không phải mức tăng đo được trên test.
- **N = 1.** Chỉ một mô hình đứng đầu theo min, B = C. Với m = 8, tình huống này xảy ra khoảng 30,93% theo phân phối lấy mẫu đã nêu.
- **N ≥ 2.** Điều kiện cần để B vừa khác A vừa khác C trong cùng lần chọn. Ở m = 8, xác suất xảy ra đồng thời hai khác biệt ấy **tối đa 5,02%**. N ≥ 2 vẫn có thể cho một ứng viên dẫn đầu duy nhất. Không lấy 5,02% làm tỷ lệ đồng hạng thực đo.
- **Đủ 50 ảnh mỗi lớp.** ViT đứng đầu cả hai chỉ số nên A = B = C dù điểm min phân biệt được cả bốn mô hình. Tăng m có thể khắc phục điểm bằng 0 mà vẫn không đổi lựa chọn.

**Cách kiểm lại.** Với một mô hình đúng h ảnh trong một lớp, xác suất trượt cả m ảnh là `C(50 − h, m) / C(50, m)`, trong đó `C(n, m)` là số cách chọn m phần tử từ n, bằng 0 nếu n < m. Các mô hình có thể sai trên cùng ảnh nên không nhân các xác suất riêng giữa mô hình. Đã tính phân phối chung bằng `inclusion–exclusion` trên các tập mô hình và kiểm lại bằng phép đếm sau. Hai phép tính cho cùng phân phối sau làm tròn.

Đoạn Python chỉ dùng thư viện chuẩn. Chạy từ thư mục gốc của bản [ImageNet-X đã ghim](https://github.com/facebookresearch/imagenetx/tree/df7fd54e8379f916b8fca793069a011ead0164bb) với Python 3.10 trở lên. Mỗi bit ứng với một mô hình. Phép OR giữ các mô hình đúng ít nhất một ảnh trong lớp. Phép AND giữ các mô hình đã đúng ở mọi lớp xét đến thời điểm đó.

```python
import csv
from collections import Counter, defaultdict
from math import comb

def read_column(path, field):
    with open(path, encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    values = {r["file_name"]: int(r[field]) for r in rows}
    assert len(values) == len(rows) == 50000
    return values

labels = read_column("imagenet_x/annotations/filename_label.csv", "label")
models = ["DINO", "ResNet50", "SimCLR", "ViT"]
pred = [read_column(f"model_predictions/base/{f}.csv", "predicted_class") for f in models]
assert all(p.keys() == labels.keys() for p in pred)
classes = defaultdict(list)
for image, y in labels.items():
    classes[y].append(sum(1 << i for i, p in enumerate(pred) if p[image] == y))
assert len(classes) == 1000 and all(len(v) == 50 for v in classes.values())

all_models = (1 << len(models)) - 1
counts = {m: Counter({all_models: 1}) for m in (2, 4, 8)}
for images in classes.values():
    hits = [Counter() for _ in range(9)]
    hits[0][0] = 1
    for correct in images:
        for k in range(8, 0, -1):
            for mask, ways in hits[k - 1].items():
                hits[k][mask | correct] += ways
    for m, previous in counts.items():
        assert sum(hits[m].values()) == comb(50, m)
        current = Counter()
        for a, u in previous.items():
            for b, v in hits[m].items():
                current[a & b] += u * v
        counts[m] = current

for m, hist in counts.items():
    total = comb(50, m) ** len(classes)
    assert sum(hist.values()) == total
    one = sum(n for mask, n in hist.items() if mask.bit_count() == 1)
    many = total - hist[0] - one
    print(m, "P(N>0), P(N=1), P(N>=2)", (one + many) / total, one / total, many / total)
```

**Đối chiếu thêm trên dữ liệu khác [A/C].** Với hai thư mục [cifar10_4070](https://github.com/DS3Lab/online-active-model-selection/tree/b56c7386e240f220600b3e1559b47993c8632c91/resources/datasets/cifar10_4070) và [cifar10_5592](https://github.com/DS3Lab/online-active-model-selection/tree/b56c7386e240f220600b3e1559b47993c8632c91/resources/datasets/cifar10_5592) của DS3Lab, so từng cột `predictions.npy` với `oracle.npy`. Accuracy cả 80 cột mỗi pool khớp `overview.txt`. Trên đủ 10.000 ảnh, cột 79 tính từ 0 đứng đầu cả trung bình và min trong từng pool, lần lượt đạt (69,18%, 52,8%) và (91,85%, 82,3%). Hai pool dùng cùng dãy nhãn, cột 79 lần lượt là DenseNet19 và VGG13-BN theo tên tệp tổng hợp. Đây là phép kiểm trên toàn tập. §3.8 xét việc chọn bằng một phần nhỏ ảnh và chấm trên phần còn lại.

**Giới hạn [C].** Các kho này không tái hiện pool tám backbone, head fit bằng 10 nhãn mỗi lớp, số lớp hay bước refit của G1. Một nghìn lớp khiến chỉ cần trượt một lớp là W về 0. Hiện tượng có thể yếu hơn hoặc mạnh hơn khi độ khó và tương quan lỗi thay đổi. Không dùng lại các ảnh đã kiểm như test độc lập để xác nhận lợi ích và không ngoại suy các tỷ lệ này sang CIFAR-100.


### 3.8. Kiểm tra Rule B trên zoo CIFAR-10 công khai

**CIFAR là gì?** CIFAR viết tắt của [Canadian Institute for Advanced Research](https://proceedings.iclr.cc/paper_files/paper/2024/file/a875c5600e933e56aad7d63439b11b35-Paper-Conference.pdf#page=20). [CIFAR-10 và CIFAR-100](https://www.cs.toronto.edu/~kriz/cifar.html) là hai bộ ảnh màu 32 × 32 pixel dùng cho `image classification`. Con số cho biết số lớp. Với CIFAR-10, mỗi ảnh có một nhãn trong [10 lớp](https://www.tensorflow.org/api_docs/python/tf/keras/datasets/cifar10/load_data) như cat, dog hoặc airplane. Bộ dữ liệu có 50.000 ảnh train và 10.000 ảnh test, mỗi lớp có 1.000 ảnh test.

**4070 và 5592 là gì?** Đây là tên rút gọn của hai thư mục DS3Lab, mỗi thư mục chứa một `model pool` (danh sách ứng viên). Có thể hình dung hai bảng cùng 10.000 hàng ảnh, mỗi bảng có 80 cột dự đoán. Một cột là kết quả của một model ở một `checkpoint` (trọng số lưu tại một thời điểm huấn luyện). Nhiều cột có thể cùng kiến trúc hoặc cùng lần train. Accuracy toàn tập của các cột trải từ 41,12% đến 69,18% ở 4070 và từ 55,17% đến 91,85% ở 5592. So A với B **bên trong từng bảng**. Hai bảng dùng chung ảnh nên chỉ cho biết kết quả thay đổi thế nào khi thay danh sách ứng viên.

**Đính chính và phạm vi.** Dữ liệu của [DS3Lab](https://github.com/DS3Lab/online-active-model-selection/tree/b56c7386e240f220600b3e1559b47993c8632c91/resources/datasets) gồm hai pool ở §3.7. Mỗi pool có 80 cột dự đoán trên cùng 10.000 ảnh. Mọi cột đều khớp accuracy trong `overview.txt`. Các nhãn đầu là 3, 8, 8, 0, 6. Cách cũ dùng `reshape(10, 1000, 80)` trực tiếp nên đã đo giá trị thấp nhất giữa mười khối ảnh trộn lớp. Tái tạo cách chia ấy cho ra các số cũ. **Rút lại kết luận B kém A ở cả ba mức trên 4070.** Bảng dưới dùng đúng nhãn từng ảnh.

#### Quy trình so sánh

[A/C] Tạo danh sách ID riêng cho mỗi lớp từ `oracle.npy`, kiểm đủ 1.000 ảnh mỗi lớp. Với seed 261229, mỗi lần xáo trộn ID trong từng lớp, lấy m ảnh đầu cho validation và phần còn lại để chấm. Dùng chung thứ tự cho hai pool, mọi ứng viên và các mức m lồng nhau. Mỗi pool có 5.000 lần chia. Các mức trong bảng chỉ mô tả phép kiểm với dữ liệu công khai. RQ1 xét `m_val > 1` khi nhãn khan hiếm.

Áp dụng A, B, C ở §3.4. Đo W trên phần giữ lại của từng model rồi lấy trung bình đều trong tập thắng của từng rule. Một lần **A khác B** khi hai phân phối chọn khác nhau. Do mọi ứng viên cùng thắng được chia đều xác suất, chỉ cần so hai tập ID. So dấu B − A bằng số đếm nguyên trước khi làm tròn.

#### Kết quả

| Pool | m | Số lần A khác B / 5.000 | Tỷ lệ | W(B) cao hơn | Bằng nhau | W(B) thấp hơn |
|---|---:|---:|---:|---:|---:|---:|
| 4070 | 2 | 2.277 | 45,54% | 1.310 | 2.726 | 964 |
| 4070 | 4 | 2.859 | 57,18% | 1.796 | 2.142 | 1.062 |
| 4070 | 8 | 3.194 | 63,88% | 2.097 | 1.809 | 1.094 |
| 5592 | 2 | 134 | 2,68% | 70 | 4.866 | 64 |
| 5592 | 4 | 1.010 | 20,20% | 442 | 3.991 | 567 |
| 5592 | 8 | 1.766 | 35,32% | 691 | 3.236 | 1.073 |

Ba cột cuối so W kỳ vọng của B với A trên **tất cả** lần chia. Có thể đổi tập ứng viên mà W vẫn bằng nhau. Trên 4070 ở m = 2, có 2.277 lần đổi tập, gồm 1.310 lần tăng, 964 lần giảm và 3 lần bằng nhau.

| Pool | m | W(A) | W(B) | W(C) | B − A (pp) | B − C (pp) | Mean recall B − A (pp) | MCSE B − A (pp) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 4070 | 2 | 33,49% | 34,28% | 32,13% | **+0,789** | +2,146 | −0,141 | 0,106 |
| 4070 | 4 | 35,61% | 37,61% | 35,86% | **+2,003** | +1,752 | −0,145 | 0,137 |
| 4070 | 8 | 38,18% | 41,46% | 40,01% | **+3,282** | +1,449 | −0,106 | 0,149 |
| 5592 | 2 | 74,63% | 74,64% | 69,38% | **+0,007** | +5,253 | +0,002 | 0,016 |
| 5592 | 4 | 77,38% | 77,21% | 73,96% | **−0,166** | +3,249 | −0,121 | 0,033 |
| 5592 | 8 | 79,01% | 78,60% | 76,78% | **−0,411** | +1,821 | −0,314 | 0,040 |

Các hiệu được tính trước khi làm tròn. MCSE là sai số chuẩn Monte Carlo của trung bình chênh lệch W do lấy mẫu lại trên kho cố định. Tại m = 2 trên 5592, chênh lệch nhỏ hơn một MCSE. Ảnh test chính thức được dùng lại giữa các lần chia. Hai pool dùng chung nhãn và ảnh, các checkpoint có thể liên quan nhau. Chưa thể suy rộng các sai số này sang pool hoặc dataset mới.

**Kiểm tra cách đếm.** Với m = 1, A và B trùng phân phối trong cả 5.000 lần ở mỗi pool. Nếu rút hai model độc lập khi hòa, xác suất khác ID vẫn là 45,41% và 72,50%. Vì vậy cần phân biệt tỷ lệ đổi phân phối với cả khoảng cách TV trung bình (mức khác biệt về xác suất) và xác suất khác ID khi rút độc lập.

| Pool | m | TV trung bình | Khác ID khi rút độc lập |
|---|---:|---:|---:|
| 4070 | 2 | 33,68% | 47,30% |
| 4070 | 4 | 47,54% | 53,00% |
| 4070 | 8 | 57,79% | 59,61% |
| 5592 | 2 | 1,13% | 49,81% |
| 5592 | 4 | 12,33% | 35,17% |
| 5592 | 8 | 27,16% | 34,91% |

#### Ý nghĩa đối với D4.5

[C] **Có lý do kiểm tiếp G1.** B hơn C ở cả sáu dòng. So với A, lợi ích của B thay đổi theo pool. §3.9 phân tích riêng những lần B chấp nhận M validation thấp hơn và kiểm tra trên một tập chấm cố định.

[D] **Giữ ở D4.** Đây là các classifier có sẵn. Cần kiểm trên pool frozen backbone dùng cùng cách fit và refit head, kèm ngưỡng lợi ích, giới hạn giảm trung bình và chi phí có căn cứ. Không dùng lại dữ liệu đã xem để xác nhận giả thuyết mới. Xem [§7.2](#72-g1-còn-thiếu-gì-để-qua-d45).

<details>
<summary>Mã tái tính các bảng kết quả và kiểm tra m = 1</summary>

Chạy từ thư mục chứa hai thư mục dữ liệu được dẫn tại §3.7. Đã đối chiếu với cách tính thứ hai dùng ma trận đúng/sai theo nhãn rồi cộng dồn. Mã dưới kiểm tra thêm phần giữ lại trực tiếp cứ 100 lần chia. Mỗi dòng in tên pool, m, số lần đổi phân phối, số lần B kém/ngang/hơn, sau đó là TV, xác suất khác ID, W(A), W(B), W(C), B − A, B − C, chênh lệch mean recall và MCSE. Các tỷ lệ dùng %, các chênh lệch và MCSE dùng pp.

```python
from pathlib import Path
import numpy as np

def audit(folder):
    p = np.load(folder / "predictions.npy", allow_pickle=False)
    y = np.load(folder / "oracle.npy", allow_pickle=False).ravel()
    ref = np.loadtxt(folder / "overview.txt", delimiter=";", skiprows=1, usecols=2)
    assert p.shape == (10000, 80) and np.array_equal((p == y[:, None]).mean(0), ref)
    groups = [np.flatnonzero(y == c) for c in range(10)]
    assert all(len(g) == 1000 for g in groups)
    total = np.array([(p[g] == c).sum(0) for c, g in enumerate(groups)])
    rng = np.random.default_rng(261229)
    rows = {m: [] for m in (1, 2, 4, 8)}
    for rep in range(5000):
        ids = np.stack([rng.permutation(g) for g in groups])
        for m in rows:
            v = (p[ids[:, :m]] == np.arange(10)[:, None, None]).sum(1)
            t = total - v
            if rep % 100 == 0:
                assert np.array_equal(t, (p[ids[:, m:]] == np.arange(10)[:, None, None]).sum(1))
            w, s = v.min(0), v.sum(0)
            A = np.flatnonzero(s == s.max())
            C = np.flatnonzero(w == w.max())
            B = C[s[C] == s[C].max()]
            changed = not np.array_equal(A, B)
            if m == 1:
                assert not changed
            overlap = len(np.intersect1d(A, B))
            tv = 1 - overlap / max(len(A), len(B))
            independent = 1 - overlap / (len(A) * len(B))
            lo = t.min(0)
            a, b, c = [100 * lo[j].mean() / (1000 - m) for j in (A, B, C)]
            sign = np.sign(lo[B].sum() * len(A) - lo[A].sum() * len(B))
            mean_diff = 100 * (t[:, B].mean() - t[:, A].mean()) / (1000 - m)
            rows[m].append([changed, sign, tv*100, independent*100, a, b, c, b-a, b-c, mean_diff])
    for m, data in rows.items():
        x = np.asarray(data)
        print(folder, m, int(x[:, 0].sum()), np.bincount(x[:, 1].astype(int)+1, minlength=3),
              x[:, 2:].mean(0).round(5), x[:, 7].std(ddof=1)/np.sqrt(len(x)))

for name in ("cifar10_4070", "cifar10_5592"):
    audit(Path(name))
```

</details>

### 3.9. Vì sao B hơn A trên 4070 và kém A trên 5592?

**Câu trả lời ngắn.** Trên 4070, một số model đúng nhiều ảnh tổng cộng nhưng bỏ sót phần lớn ảnh của một lớp. B thường tránh được những model đó. Trên 5592, A đã hay chọn được model mạnh cả về trung bình lẫn lớp yếu. B có lúc loại chúng vì vài lỗi validation. **Điểm phân biệt hai pool là hậu quả của việc bỏ toàn bộ nhóm dẫn đầu về trung bình.** Điều này thể hiện rõ ở m = 4 và 8. Riêng m = 2 trên 5592 gần như hòa. Các số dưới đây là phân tích sau khi xem kết quả §3.8.

#### Theo dõi một lần chọn từ validation đến ảnh giữ lại

[A] Ở lần chia thứ 97 (đếm từ 1, seed như §3.8), hai pool nhìn đúng cùng 80 ảnh validation, mỗi lớp 8 ảnh. A chỉ cần đếm tổng số đúng vì các lớp có cùng số ảnh. B xét trước số đúng ở lớp thấp nhất. Chấm riêng trên 992 ảnh còn lại mỗi lớp. ID là số cột từ 0 trong từng pool.

| Pool | Rule và model được chọn | Tổng đúng validation | Ít nhất đúng trong một lớp | W trên ảnh giữ lại | Lớp thấp nhất khi chấm |
|---|---|---:|---:|---:|---|
| 4070 | A · #71 DenseNet10 | 59/80 | 3/8 | 32,96% | bird |
| 4070 | B · #78 PreResNet26 | 58/80 | 4/8 | 41,83% | deer |
| 5592 | A · #77 VGG13-BN | 72/80 | 4/8 | 79,64% | cat |
| 5592 | B · #72 ResNet26 | 70/80 | 6/8 | 75,00% | airplane |

- **4070.** #71 chỉ đúng 3/8 ảnh bird và 3/8 ảnh horse. Khi chấm, hai lớp ấy vẫn thấp, lần lượt 32,96% và 33,47%. #78 đạt 69,25% và 88,71% trên hai lớp ấy. Dù deer trở thành lớp thấp nhất, mức thấp nhất mới vẫn cao hơn trước.
- **5592.** #77 chỉ đúng 4/8 ảnh cat. #72 đúng 6/8 ảnh cat và 8/8 ảnh airplane. Khi chấm, #72 vẫn hơn #77 ở cat (82,46% so với 79,64%), nhưng recall airplane giảm từ 93,75% xuống 75,00%. **Sửa được lớp bị cảnh báo vẫn có thể làm W giảm** vì lớp khác trở thành lớp yếu nhất.

Đây là ví dụ chọn để minh họa hai chiều, có một ứng viên thắng cuối cùng cho mỗi rule. Kết luận về tần suất và mức lợi dưới đây dùng đủ 5.000 lần chia, kể cả mọi lần hòa.

#### B làm thay đổi lựa chọn bằng cách nào?

Gọi A và B ở đây là hai tập ID cùng thắng cuối cùng. Có đúng ba trường hợp. Nếu hai tập bằng nhau thì đóng góp bằng 0. Nếu chúng giao nhau, B giữ mọi model vừa đạt M tối đa vừa đạt W tối đa. Nếu chúng rời nhau, B buộc phải chấp nhận M validation thấp hơn.

[D] Để tách hai quyết định, thêm đối chứng **H** chỉ dùng validation. Nếu có model cùng dẫn đầu cả M và W, H chọn đều trong nhóm này. Nếu hai mục tiêu xung đột đến mức không còn model nào cùng dẫn đầu, H giữ A.

- **Lọc bớt** xảy ra khi B giữ một phần nhóm dẫn đầu của A. Lúc ấy H = B. Hiệu H − A đo giá trị của việc thu hẹp nhóm đồng hạng mà vẫn giữ M validation cao nhất.
- **Loại hết** xảy ra khi B bỏ toàn bộ nhóm dẫn đầu của A. Lúc ấy H = A. Hiệu B − H đo hệ quả của việc chấp nhận giảm M validation để tăng W validation.

[A] Mỗi cột đóng góp bằng tổng chênh lệch W trên ảnh giữ lại của trường hợp đó **chia cho 5.000**. Hai cột cộng lại thành B − A trước khi làm tròn. Đơn vị pp là điểm phần trăm.

| Pool | m | Số lần lọc bớt | Số lần loại hết | Lọc bớt (pp) | Loại hết (pp) | Tổng (pp) |
|---|---:|---:|---:|---:|---:|---:|
| 4070 | 2 | 1.223 | 1.054 | +0,501 | +0,288 | +0,789 |
| 4070 | 4 | 1.021 | 1.838 | +0,617 | +1,386 | +2,003 |
| 4070 | 8 | 654 | 2.540 | +0,575 | +2,707 | +3,282 |
| 5592 | 2 | 122 | 12 | +0,006 | +0,001 | +0,007 |
| 5592 | 4 | 730 | 280 | +0,009 | −0,175 | −0,166 |
| 5592 | 8 | 829 | 937 | +0,004 | −0,415 | −0,411 |

Ở m = 8 trên 4070, việc loại hết đóng góp khoảng 82% mức tăng. Trên 5592, lọc bớt gần như hòa vốn, còn loại hết giải thích toàn bộ mức giảm ròng. Tại m = 2 trên 5592 chỉ có 12 lần loại hết. Vì vậy chênh lệch nhỏ ở mức này cung cấp rất ít thông tin về hậu quả của việc bỏ nhóm dẫn đầu. So với C, B vẫn hơn 1,821 pp trên 5592 ở m = 8. **B − C** trả lời câu hỏi khác, cụ thể là cách chọn trong tập đã tối đa hóa W.

#### Vì sao loại hết dẫn đến kết quả trái chiều?

[A] Chỉ xét các lần **loại hết** ở m = 8. Bảng này chia riêng cho 2.540 và 937, nên mức thay đổi có điều kiện lớn hơn mức đóng góp ở bảng trên. Mỗi ô ghi A → B.

| Pool | W validation | W trên ảnh giữ lại | M trên ảnh giữ lại | ΔW trên ảnh giữ lại |
|---|---:|---:|---:|---:|
| 4070 | 28,77% → 47,97% | 34,95% → 40,28% | 65,85% → 65,53% | **+5,329 pp** |
| 5592 | 66,31% → 80,38% | 78,89% → 76,68% | 90,27% → 88,70% | **−2,213 pp** |

**1. Model nào mất cơ hội được chọn?** Các mức M và W toàn tập dưới đây chỉ dùng mô tả hồi cứu. Xác suất chọn là trung bình trọng số của các ID khi hòa, trong đúng các lần loại hết.

- **4070.** Các cột #73–75 có M từ 65,83% đến 66,29%, gần #76 ở 66,84%. Tuy vậy, W của chúng lần lượt chỉ 21,8%, 26,4% và 28,3%, so với 41,5% của #76. Xác suất chọn nhóm #73–75 giảm từ **18,44% xuống 4,87%**. Ở đây hai ứng viên gần bằng điểm trung bình có thể chênh nhau hàng chục pp ở lớp thấp nhất.
- **5592.** Ba checkpoint VGG #77–79 đạt M từ 90,51% đến 91,85% và W từ 79,4% đến 82,3%. Cả ba có lớp thấp nhất là cat. Xác suất chọn ba cột này giảm từ **68,14% xuống 34,04%**. B thường bỏ qua một nhóm vốn mạnh ở cả hai metric. Các ID này minh họa thay đổi trong phân phối chọn, chưa định lượng tác động riêng của kiến trúc VGG.

**2. B có sửa đúng lớp bị cảnh báo không?** Với từng model của A, đánh dấu lớp có recall validation thấp nhất, chia đều nếu nhiều lớp cùng thấp nhất. Trên ảnh giữ lại, tính recall của B trừ recall của chính model A trên đúng lớp đã đánh dấu, rồi lấy kỳ vọng theo xác suất chọn. Ở 4070 mức tăng là **22,86 pp**. Ở 5592 chỉ **0,23 pp**. Trong khi đó, W validation của B tăng tương ứng 19,19 và 14,07 pp. Hai phép đo khác nhau vì W của B lấy min lại trên mọi lớp. Trên 5592, mức tăng validation lớn chuyển thành rất ít cải thiện ngay cả trên lớp khiến A bị loại.

**3. Có lớp nào chịu thiệt không?** Trở lại **toàn bộ** 5.000 lần ở m = 8, B trên 4070 tăng recall của cat 4,86 pp và dog 2,67 pp, nhưng giảm deer 2,53 pp và automobile 2,08 pp. Trên 5592 cả mười lớp đều giảm trung bình, từ 0,09 đến 0,49 pp. W được tính theo từng model trước khi lấy kỳ vọng. Lấy min sau khi gộp recall qua nhiều model sẽ trả lời một câu hỏi khác.

#### Kết quả có phụ thuộc cách chia ảnh không?

[A] Trong từng lớp, dùng 500 ID đầu theo thứ tự tệp để lấy validation và chấm trên 500 ID cuối cố định, sau đó đổi vai hai nửa. Mỗi chiều dùng 5.000 lần lấy mẫu, cùng seed. Dưới đây là ΔW của B so với A trên tất cả lần chọn, đơn vị pp.

| Pool | Nửa dùng để chấm | m = 2 | m = 4 | m = 8 |
|---|---|---:|---:|---:|
| 4070 | Cuối | +0,762 | +2,048 | +3,377 |
| 4070 | Đầu | +0,941 | +1,827 | +2,459 |
| 5592 | Cuối | −0,034 | −0,181 | −0,358 |
| 5592 | Đầu | −0,013 | −0,243 | −0,490 |

[C] Dấu tại m = 4 và 8 giữ nguyên khi cố định tập chấm. Tại m = 2 trên 5592, dấu thay đổi quanh 0. Hai lượt vẫn dùng lại cùng kho ảnh. Việc B ưu tiên W cao trên validation là hệ quả của quy tắc chọn. Với tám ảnh mỗi lớp, chỉ một ảnh đã đổi recall lớp đó 12,5 pp. Kết quả phù hợp với giả thuyết rằng B có ích khi phát hiện điểm yếu lặp lại được và dễ gây hại khi loại model mạnh vì dao động lấy mẫu. Chưa tách được ảnh hưởng riêng của độ khó, độ chính xác, kiến trúc, epoch hay tương quan lỗi giữa các checkpoint.

[D] **Hệ quả cho G1.** Cần dự báo trước khi mở test liệu việc loại hết có đáng giá trên pool mới, đồng thời kiểm tra lựa chọn ít thay đổi hơn là H. Nếu chỉ lọc bớt đã giữ phần lợi đáng kể với ít rủi ro hơn, nhóm có lý do giữ ưu tiên cho mean khi hai mục tiêu xung đột. H được đề xuất sau khi xem hai pool, cần đánh giá trên dữ liệu riêng. Xem [RG1 và giả thuyết kiểm chứng](#33-research-gap-và-novelty-của-g1).

<details>
<summary>Mã tái tính phân tích ở §3.9</summary>

Chạy trong cùng thư mục dữ liệu như §3.8. Hai mảng đầu là M, W toàn tập theo ID. Các dòng tiếp theo lần lượt ghi m, số lần lọc bớt, số lần loại hết, hai đóng góp và tổng. Ở m = 8, ghi lần lượt kết quả A rồi B trong nhóm loại hết, xác suất chọn #73–75 và #77–79, ví dụ lần chia 97, chênh lệch từng lớp trên mọi lần và chênh lệch trên lớp đã đánh dấu trong nhóm loại hết. Các dòng `fixed` tương ứng chấm nửa cuối rồi nửa đầu.

```python
from pathlib import Path
import numpy as np

def diagnose(g, fixed=None):
    n = g.shape[1]
    rng = np.random.default_rng(261229)
    ids = np.array([[rng.permutation(n)[:8].copy() for _ in range(10)] for _ in range(5000)])
    counts = g[np.arange(10)[None, :, None], ids].cumsum(2, dtype=np.int8)
    for m in (2, 4, 8):
        v = counts[:, :, m-1]
        s, w = v.sum(1), v.min(1)
        a = s == s.max(1, keepdims=True)
        c = w == w.max(1, keepdims=True)
        b = c & (s == np.where(c, s, -1).max(1, keepdims=True))
        A, B = [x / x.sum(1, keepdims=True) for x in (a, b)]
        d = B - A
        if fixed is not None:
            print(m, "fixed", (d @ (100 * fixed.mean(1).min(0))).mean())
            continue
        r = 100 * (g.sum(1) - v) / (n-m)
        W = r.min(1)
        t = (d * W).sum(1)
        drop = ~(a & b).any(1)
        part = ~drop & (a != b).any(1)
        assert np.array_equal(drop, (s*b).max(1) < s.max(1))
        assert np.isclose((t*part).mean() + (t*drop).mean(), t.mean())
        print(m, part.sum(), drop.sum(), (t*part).mean(), (t*drop).mean(), t.mean())
        if m == 8:
            for x in (A, B):
                print("drop Wval, W, M", [(x*z).sum(1)[drop].mean()
                      for z in (w*100.0/m, W, r.mean(1))])
                print("drop IDs", [100*x[drop, j:j+3].sum(1).mean() for j in (73, 77)])
                for j in np.flatnonzero(x[96]):
                    print("split 97", j, s[96,j], v[96,:,j], r[96,:,j])
            print("classes", (d[:,None,:] * r).sum(2).mean(0))
            low = v == w[:,None,:]
            weight = A[:,None,:] * low / low.sum(1, keepdims=True)
            gain = (B[:,None,:] * r).sum(2, keepdims=True) - r
            print("same class", (weight*gain).sum((1,2))[drop].mean())

for folder in map(Path, ("cifar10_4070", "cifar10_5592")):
    y = np.load(folder / "oracle.npy").ravel()
    p = np.load(folder / "predictions.npy")
    g = (p == y[:,None])[np.stack([np.flatnonzero(y == i) for i in range(10)])]
    assert g.shape == (10, 1000, 80)
    print(folder, g.mean((0,1))*100, g.mean(1).min(0)*100)
    diagnose(g)
    diagnose(g[:, :500], g[:, 500:])
    diagnose(g[:, 500:], g[:, :500])
```

</details>

## 4. Kiểm chứng các phương pháp và hướng còn lại

### 4.1. G4 và cách phân bổ compute downstream

**RQ4** — Với cùng tập dữ liệu có nhãn ban đầu và cùng trần compute downstream, dùng ngân sách để chọn hoặc lọc ảnh train tự động trên một backbone cố định hay để chọn giữa các pretrained backbone đem lại `test worst-group accuracy` (WGA) cao hơn, trong giới hạn giảm accuracy chung cho phép? Khi ngân sách thay đổi, lựa chọn có lợi hơn có đổi không?

**RG4** — Đã có nghiên cứu về tác động của data pruning lên WGA và lợi ích của việc chọn backbone. Phần cần xác minh là khi nào một trong hai cách sử dụng compute đem lại lợi ích lớn hơn trên cùng downstream task, khi tính cả quá trình tìm kiếm và huấn luyện cuối cùng. Kết quả hữu ích phải giúp một nhóm quyết định nên chi phần tài nguyên tiếp theo vào đâu.

**Bối cảnh.** Khi phân loại chim nước và chim cạn, ảnh train có thể khiến mô hình dựa vào phông nền. Đây là một `spurious correlation`. Chim nước trên nền đất là một nhóm con của lớp chim nước. Recall của cả lớp có thể cao dù mô hình thường sai ở nhóm này. WGA lấy accuracy nhỏ nhất trên các nhóm được xác định trước bằng tổ hợp lớp và nền.

**Bằng chứng và giới hạn.** [P21](https://arxiv.org/pdf/2607.28211v1) so 194 vision-language models (VLM). Trên UrbanCars, hai nhóm DFNDR-2B và CommonCrawl-2.5B đạt WGA trung bình 78,7% và 54,1%, chênh 24,6 pp. Tương quan giữa kích thước mô hình và WGA ở đây là ρ = 0,05, không có ý nghĩa thống kê. Các nhóm khác nhau về pretraining nên chênh lệch này chưa ước lượng tác động của lọc ảnh downstream.

[P48](https://arxiv.org/abs/2503.18258) đã xét pruning để giảm phụ thuộc vào tín hiệu giả. [RCAP, P49](https://arxiv.org/abs/2606.11761) điều chỉnh lượng mẫu giữ theo lớp. [The Impact of Coreset Selection on Spurious Correlations and Group Robustness](https://arxiv.org/html/2507.11690v1#S4) cho thấy giữ một tập con nhỏ có thể duy trì accuracy chung trong khi WGA giảm. Vì vậy cần so trực tiếp với phương án dùng cùng nguồn lực để tìm backbone.

| Phương án đề xuất | Giữ cố định | Dùng compute cho việc gì? |
|---|---|---|
| Mốc chung | Backbone định trước, toàn bộ train | Trích feature và fit head theo quy trình chuẩn |
| Curation | Cùng backbone với mốc chung | Chấm điểm, chọn hoặc loại mẫu, thử mức lọc, fit và chọn head |
| Backbone selection | Toàn bộ train, cùng quy trình head | Trích feature, fit và đánh giá từng backbone để chọn một ứng viên |

[D] So trên cùng split, phần cứng và trần thời gian tính toán. Tính cả validation, ứng viên bị loại và refit. Báo chi phí thực dùng của từng nhánh. Quy định cùng điều kiện tái sử dụng feature. Chỉ dùng class labels để phát triển và chọn, chẳng hạn bằng `validation mean recall` đã chốt cho cả hai nhánh. Giữ group labels để chấm cuối. Lượt so này xét lọc tự động trên dữ liệu sẵn có. Thu thập hoặc sửa nhãn thủ công đòi hỏi thêm cách tính giờ công.

**Điều kiện giữ G4.** Kiểm tra mức tăng WGA ghép cặp so với mốc chung ở từng ngân sách và giới hạn giảm accuracy. Nếu ưu thế chỉ xuất hiện khi bỏ qua chi phí chấm điểm ảnh hoặc thử model, kết luận phân bổ ngân sách chưa đứng vững. G4 là dự phòng T1, còn thiếu đối chứng trực tiếp lặp lại và căn cứ chọn trần compute.

#### Các kết quả về backbone và các hướng T1 liên quan

[B] [P51, Bảng 1](https://arxiv.org/pdf/2307.08187v4#page=1) so `Best Model` với `Best Alg.` trên ResNet-50 ở bốn tác vụ trong bảng. Chênh lệch từ +4,7 pp trên VLCS đến +22,7 pp trên OfficeHome. Nghiên cứu có fine-tuning, xét 100 mô hình và báo hơn 120.000 giờ GPU. Không thể lấy dải này làm mức thiệt hại chắc chắn nếu G1 dùng cố định một backbone. Giữ trọng số cố định giảm số tham số cần cập nhật, còn mức overfitting và accuracy phải đo ở từng thiết lập.

- **G2 và G3.** [P11, Renggli và cộng sự](https://arxiv.org/pdf/2010.06402) đã nghiên cứu regret khi chọn mô hình trên 19 tác vụ, trong đó có proxy k-NN và linear với mục tiêu sau fine-tuning. [P52](https://arxiv.org/pdf/2507.07780v2) đánh giá calibration trên tám bộ dữ liệu có shift. [LAION-C, P22](https://proceedings.mlr.press/v267/li25aw.html) cung cấp benchmark với sáu dạng biến đổi. Muốn mở lại G3, cần giải thích thuộc tính nào của shift có thể làm đổi kết luận về ECE.
- **G5.** [CDIM, P25](https://arxiv.org/pdf/2611.04489v1) kết hợp CLIP và DINOv2 cho online TTA trên dữ liệu có corruption, có đánh giá ECE. [A², P26](https://arxiv.org/pdf/2606.03148v2) dùng ViT nhỏ định vị vùng để mô hình khác biểu diễn, đánh giá WGA và có biến thể OpenCLIP. Hai bài ghi NeurIPS 2026, nhưng phạm vi thí nghiệm khác nhau. Ý tưởng chung “ghép hai họ mô hình” chưa đủ để phân biệt đóng góp.
- **G8.** [PatchML, P36, Bảng 3](https://arxiv.org/pdf/2412.18409v2#page=21) khảo sát 315 mạng, có mô hình tăng 71 bậc. [ReGT, P37, tr. 3–4](https://arxiv.org/pdf/2603.06578v3#page=3) gán lại nhãn cho 31.250 ảnh thuộc 625 lớp và ghi nhãn chưa mở công khai tại thời điểm bản v3. Chưa xác nhận tình trạng phát hành hiện nay.

### 4.2. G6 và ba nghĩa của coverage

**RQ6** — Khi VLM phân loại nhiều lớp gặp `distribution shift` và chỉ có ít nhãn target để calibration, có thể nâng `test worst-class accepted coverage` so với các baseline ở cùng tỷ lệ chấp nhận chung, đồng thời giữ sàn chấp nhận từng lớp, hạn chế chênh lệch abstention và giữ kích thước prediction set trong giới hạn định trước không?

**RG6** — Các phương pháp hiện có đã kết hợp abstention với conformal prediction và bảo vệ lớp có coverage thấp dưới shift. Cần xác minh chúng còn đáp ứng đồng thời các yêu cầu trên ở mức ngân sách nhãn nào. Câu hỏi thực tế là khi nào hệ thống còn trả được một tập nhãn đủ gọn và có ích cho cả những lớp khó.

**Bối cảnh.** Một VLM như CLIP chấm mức phù hợp giữa ảnh và tên lớp. Khi ảnh chụp chuyển thành tranh phác họa, phân phối ảnh thay đổi. Dùng dữ liệu có nhãn để calibration, tức xác định các ngưỡng trước khi vận hành. Hệ thống có thể trả một `prediction set` gồm nhiều nhãn hoặc `abstain` và chuyển ảnh cho người kiểm tra. Nếu nhãn thật là mèo, cả tập {mèo} lẫn {mèo, chó} đều chứa nhãn thật.

| Đại lượng | Tử số | Mẫu số |
|---|---|---|
| Marginal coverage của quy tắc tạo tập trên mọi ảnh | Số tập chứa nhãn thật | Tất cả ảnh được chấm trước bước từ chối |
| Per-class acceptance của lớp c | Số ảnh thật thuộc c được chấp nhận | Tất cả ảnh thật thuộc c |
| Accepted coverage của lớp c | Số ảnh thật thuộc c được chấp nhận và có tập chứa c | Số ảnh thật thuộc c được chấp nhận |

Lấy giá trị nhỏ nhất của hàng cuối qua các lớp để tính `worst-class accepted coverage`. Chênh lệch abstention là tỷ lệ từ chối lớn nhất trừ tỷ lệ nhỏ nhất giữa các lớp. Tính trung bình kích thước tập trên ảnh được chấp nhận.

[C] Ví dụ một lớp có 100 ảnh. Nhận 10 ảnh và chứa nhãn đúng ở 9 ảnh cho cùng accepted coverage 90% như nhận 80 ảnh và chứa nhãn đúng ở 72 ảnh. Acceptance lần lượt chỉ 10% và 80%. Nếu từ chối toàn bộ một lớp, ghi rõ mẫu số 0, coverage lớp đó chưa xác định và sàn dương bị vi phạm. Trả mọi nhãn cho mọi ảnh lại cho coverage 100% nhưng không thu hẹp được lựa chọn. Hai trường hợp này giải thích vì sao cần cả sàn acceptance và giới hạn kích thước tập.

[B] [Conf-OT, P29](https://arxiv.org/pdf/2505.24693v1) báo cải thiện hiệu quả kích thước tập dự đoán **tới** khoảng 20% trong thiết lập dựa vào `exchangeability`, tức các mẫu có thể hoán đổi theo giả định của phương pháp. [P27, §3 và Bảng 3](https://arxiv.org/pdf/2608.19376v1#page=12) đánh giá lại trên ImageNet-Sketch với CLIP, APS và α = 0,10. Bài chia đôi 50.000 ảnh ImageNet-val để calibration và source-test. Đây chưa phải thí nghiệm với tối đa 5 nhãn calibration mỗi lớp của G6.

| Phương pháp ở P27 | Tập được chấm | Coverage | Worst-class coverage | Kích thước tập trung bình |
|---|---|---:|---:|---:|
| Split-CP | Mọi ảnh | 0,862 | 0,00 | 26,7 |
| Source-Mondrian | Mọi ảnh | 0,873 | 0,00 | 45,3 |
| Clustered CP | Mọi ảnh | 0,830 | 0,00 | 29,6 |
| Conf-OT | Mọi ảnh | 0,898 | 0,00 | 27,9 |
| Selective, k ≤ 5 | Giữ 47% ảnh | 0,880 | N/A | 2,3 |
| Target-Mondrian oracle | Mọi ảnh, có nhãn đích để calibration | 0,911 | 0,75 | 39,2 |

[C] Ở hàng selective, 47% là tỷ lệ giữ lại, 0,880 là xác suất thực nghiệm tập dự đoán chứa nhãn thật trong phần giữ lại. N/A không được thay bằng 0. Các số 0,00 ở bốn hàng đầu chỉ mức thấp nhất quan sát được trong giao thức này. Một bảo đảm `marginal coverage` không tự đảm bảo `conditional error` của dự đoán một nhãn hoặc coverage của mọi lớp dưới shift.

[B] [P28, Waterbirds](https://arxiv.org/pdf/2611.00026v1#page=7) giữ mức chấp nhận chung 80%. Chênh lệch tỷ lệ chấp nhận giữa các nhóm khi dùng softmax margin lớn gấp 2,5–5,5 lần chênh lệch khi dùng max logit. Đây là tỷ số của **hai khoảng cách**, không cho biết một nhóm bị từ chối gấp từng ấy lần nhóm kia.

[B] [SCRC, P44](https://arxiv.org/abs/2512.12844) đã chọn mẫu rồi kiểm soát risk trên phần được nhận. [Kandinsky, P45](https://arxiv.org/abs/2502.17264) xét conditional coverage trên các nhóm có thể chồng lặp. [CALCoDe, P30](https://arxiv.org/html/2607.28696v1#S4) đã phối hợp deferral và bảo vệ lớp thiếu coverage trên medical VLM. [PCC, P31](https://arxiv.org/pdf/2610.25349v1) là đối chứng cho lớp thiếu calibration. Riêng kết hợp các thành phần này chưa xác lập novelty.

[D] **Cách kiểm.** Trên bài toán nhiều lớp như CIFAR-100-C hoặc ImageNet-R, so với split-CP, Source-Mondrian, Conf-OT và phương pháp chọn lọc phù hợp. Báo tổng số nhãn target dùng cho chọn tham số, fit gate và calibration. Tách các tập theo yêu cầu của phương pháp, giữ test riêng. Nếu không đủ nhãn cho một baseline, ghi rõ phần thiếu. Đặt ngưỡng bằng dữ liệu phát triển, báo cả acceptance thực đạt trên test và mẫu số từng lớp. Waterbirds có thể dùng để kiểm chênh lệch abstention, còn tập gồm hai nhãn đã bao trùm toàn bộ bài toán nhị phân.

**Giới hạn.** Bảo đảm conformal phụ thuộc giả định như exchangeability giữa mẫu calibration và mẫu đánh giá trong nhóm liên quan. Khi giả định ấy chưa được xác lập sau shift, chỉ kết luận về coverage đo được. Nếu lợi ích biến mất khi giữ cùng ngân sách nhãn, sàn acceptance và kích thước tập, chưa có căn cứ đề xuất phương pháp mới. G6 thuộc T2.

### 4.3. G7 — Khi nào nên Adapt, Keep hoặc Reset?

**RQ7** — Trên stream ảnh không nhãn có thay đổi domain, corruption hoặc thành phần lớp, một gate dùng dữ liệu hiện tại và lịch sử có thể chọn giữa `Adapt`, `Keep Zero-Shot` và `Reset` để hạn chế tăng ECE và giảm `worst-class recall` so với các baseline, trong giới hạn giảm accuracy và chi phí cho phép không? Kết quả có lặp lại trên shift chưa dùng để phát triển gate không?

**RG7** — Đã có nghiên cứu về chọn hành động TTA từ dữ liệu không nhãn, bỏ qua adaptation trên từng ảnh và điều chỉnh cập nhật theo lớp. Phần cần kiểm là tín hiệu nào đủ cho quyết định cấp mô hình khi trạng thái tích lũy qua nhiều ảnh, khi nào các tình huống đòi hỏi hành động khác nhau lại cho tín hiệu giống nhau, và quyết định đó ảnh hưởng ra sao tới calibration và lớp yếu trên luồng mới.

**Bối cảnh.** Trong một luồng ảnh sạch, rồi mờ, rồi sạch trở lại, `test-time adaptation` (TTA) có thể điều chỉnh prompt, prototype hoặc thống kê mà không có nhãn thật. Cập nhật từ dự đoán sai có thể ảnh hưởng cả những ảnh sau. Giữ một bản zero-shot cố định và một nhánh TTA có trạng thái. Đề xuất dùng gate để chọn hành động ở mỗi lô như sau.

| Hành động | Dự đoán ở lô hiện tại | Trạng thái chuyển sang lô sau |
|---|---|---|
| Adapt | Dùng nhánh TTA theo quy ước cập nhật đã khóa | Giữ cập nhật vừa thực hiện |
| Keep Zero-Shot | Dùng mô hình gốc | Tạm dừng cập nhật, giữ trạng thái TTA cũ để dùng lại |
| Reset | Dùng mô hình gốc | Khôi phục nhánh TTA về ban đầu, xóa thống kê và cache đã tích lũy |

Keep và Reset có thể cho cùng dự đoán ngay lúc chọn. Phải chấm cả chuỗi sau quyết định để đo giá trị của việc xóa trạng thái. Ví dụ, một lô ảnh cùng loài có thể làm dự đoán tập trung vào một lớp dù mô hình vẫn hoạt động tốt. Chỉ dựa vào độ tập trung để phát hiện collapse có thể gây reset nhầm.

[B] Các kết quả bên dưới đo những đại lượng khác nhau. Không cộng trừ trực tiếp qua các hàng.

| Nguồn | Điều xác nhận được | Giới hạn của kết luận |
|---|---|---|
| [P46, CLIPTTA, Bảng 1–2](https://arxiv.org/pdf/2507.14312v2#page=7) | Accuracy trung bình trên ba bộ corruption tăng từ 40,3% lên 58,1%, tức +17,8 pp. | Là trung bình ba bộ trong giao thức này. |
| [P32, Bảng 7](https://arxiv.org/pdf/2506.24000v2#page=8) | Trên CLIP-ResNet50, ECE trung bình cột cuối của 12/12 phương pháp cao hơn mốc 6,07%. Dải 11,53–52,95% tương ứng +5,46 đến +46,88 pp. | Đây là trung bình nhóm ImageNet và các biến thể. Các phương pháp gồm cả episodic và online. Bảng chưa tách tác động của một cổng reset. |
| [P32, Bảng 18](https://arxiv.org/pdf/2506.24000v2#page=20) | Trên SigLIP ViT-B/16, 7/8 phương pháp có accuracy **trung bình trên 10 bộ fine-grained** thấp hơn 73,89%. TPT đạt 74,12%. | [Bảng 3](https://arxiv.org/pdf/2506.24000v2#page=5) chỉ hiển thị 7 phương pháp, 6 thấp hơn mốc. Bảng 18 có thêm TTL và ghi TPS 73,56% thay vì 73,68%. Muốn trích 7/8 phải dẫn Bảng 18. |
| [P47, Hình 4d và phần giải thích](https://arxiv.org/pdf/2606.14299v4#page=8) | Khi bỏ reset khỏi TPT, accuracy giảm dưới 10% trong bốn cửa sổ đầu, mỗi cửa sổ 500 mẫu, rồi về **khoảng 3%** cuối luồng. | Tác giả không khẳng định cận nghiêm ngặt dưới 3% cho mọi luồng. |
| [P54, tr. 3–4 và 7](https://arxiv.org/pdf/2612.32927v1#page=3) | Tác giả tự tạo Contrast mức 5, ký hiệu C100-C, và Gaussian mức 3, ký hiệu C100-G, từ CIFAR-100. Có điều chỉnh tốc độ cập nhật EMA theo lớp. | Tác giả nói rõ họ tự sinh nhiễu, không dùng tệp CIFAR-C phát hành sẵn. MRec là macro recall, MinR là trung bình trên 30% lớp hiếm nhất. |

[B] [P35](https://arxiv.org/abs/2609.11235) chỉ ra giới hạn của việc chọn hành động khi tín hiệu quan sát bỏ mất thứ tự luồng. [Selective Adaptation for Vision-Language Models](https://arxiv.org/html/2609.08367v1) đã dùng mức tương đồng dự đoán giữa các bản biến đổi ảnh để chọn adapt hay bỏ qua trong thiết lập episodic, xử lý từng ảnh độc lập. [L-TTA, P53](https://proceedings.iclr.cc/paper_files/paper/2026/file/4d4e0ab9d8ff180bf5b95c258842d16e-Paper-Conference.pdf) đã xét long-tail và SigLIP. G7 cần chứng minh giá trị của lịch sử và reset so với các cách đơn giản hơn.

[D] **Cách kiểm.** Gate có thể quan sát confidence, bất đồng giữa hai nhánh và lịch sử cập nhật. Nhãn thật, ECE và recall thực chỉ dùng sau luồng để chấm. Khóa thời điểm dự đoán so với cập nhật cho mọi phương pháp. So trên cùng thứ tự ảnh với zero-shot cố định, luôn adapt, reset định kỳ và TTA mạnh như CLIPTTA hoặc L-TTA. Thử bỏ tín hiệu lịch sử và bỏ riêng hành động reset để đo giá trị từng phần.

Giữ riêng họ corruption, domain và backbone dùng đánh giá. Thử cả ảnh sạch khó phân biệt và chuỗi có nhiều ảnh cùng lớp liên tiếp. Nếu dùng temperature scaling, fit bằng nhãn nguồn. Đo ECE với cùng cách chia bin, recall lớp thấp nhất và trung bình nhóm lớp thấp nhất, accuracy, số lần reset nhầm và chi phí chạy cả hai nhánh. Báo số ảnh từng lớp trong cửa sổ, tránh gán recall bằng 0 cho lớp vắng mặt. Nếu reset đơn giản đã đạt các giới hạn với chi phí thấp hơn, hạ ưu tiên gate phức tạp. G7 thuộc T2.

### 4.4. G9 — LipCache chứng nhận điều gì, tiết kiệm ở đâu?

**RQ9** — Khi giữ MainNet cố định, điều chỉnh điều kiện tái sử dụng semantic cache theo lớp có giúp giảm latency trên phần cứng đích trong khi giới hạn mức giảm recall của từng lớp so với all-MainNet dưới corruption shift không? Tại cùng giới hạn đó, hệ thống có nhanh hơn cache gốc, lọc nhất quán kết hợp siết ngưỡng toàn cục và cascade không dùng cache không?

**RG9** — Semantic caching, lọc nhất quán tại tâm cache, siết bán kính và small-model cascades đều đã có tiền lệ. Cần xác định lỗi do tái sử dụng tập trung ở lớp nào khi ảnh bị nhiễu, khi nào ngưỡng theo lớp còn cải thiện được quan hệ giữa latency và tổn thất recall, và khi nào chi phí tra cứu xóa hết lợi ích. Chỉ bổ sung một dataset hoặc báo thêm hit rate chưa trả lời được quyết định này.

**Luồng xử lý.** GuardNet là CNN nhỏ tạo vector đặc trưng. Cache lưu vector của ảnh tham chiếu, nhãn trả về và bán kính cho phép tái sử dụng. MainNet là classifier chính.

1. Khi xây cache, có thể chạy cả hai mạng trên ảnh tham chiếu và chỉ giữ các tâm có nhãn GuardNet trùng MainNet. [LipCache, Algorithm 1 và §VI-F](https://arxiv.org/html/2608.13144v1#S4.SS3) đã có tùy chọn kiểm nhất quán giữa nhãn GuardNet và nhãn lưu, cùng thí nghiệm siết bán kính. Để kiểm đồng thuận với MainNet phải dùng nhãn MainNet cho phép so này.
2. Khi nhận ảnh mới, chạy GuardNet và tra cache. Nếu feature nằm trong vùng cho phép thì dùng nhãn đã lưu (`hit`). Nếu trượt (`miss`) thì gọi MainNet. Khi siết ngưỡng theo lớp, sử dụng lớp của entry hoặc thông tin dự đoán sẵn có. Nhãn thật của ảnh mới chỉ dùng để chấm.
3. Khi đánh giá offline, chạy MainNet trên mọi ảnh để biết điều gì sẽ xảy ra nếu bỏ cache. Đo riêng đường chạy triển khai, nơi MainNet chỉ chạy khi cần. Cascade dùng mạng nhỏ để quyết định trả dự đoán hay chuyển tiếp và có thể bỏ hẳn bước tra cache.

[B] [LipCache, P55, Remark 5.2](https://arxiv.org/pdf/2608.13144v1#page=9) chứng nhận nhãn của `GuardNet` giữ nguyên trong một vùng của không gian đặc trưng. Chế độ chính lưu nhãn proxy của GuardNet. Khi trượt cache, hệ thống gọi `MainNet`. Tính nhất quán của GuardNet chưa bảo đảm trùng với MainNet hay với nhãn thật. Trọng số FP32 của GuardNet cơ sở có 0,282 triệu tham số, khoảng 1,08 MiB, chưa tính cache, activation và runtime.

| Thiết lập trong [Hình 3–4](https://arxiv.org/pdf/2608.13144v1#page=11) | Hit rate | Accuracy toàn hệ thống | Speedup báo cáo |
|---|---:|---:|---:|
| CIFAR-10 | 34,2% | 92,1% | 1,32× |
| Tiny-10 | 47,2% | 86,7% | 1,31× |
| SVHN | 50,2% | 96,0% | 1,65× |

[C] **9,65% là bất đồng trên cache hit.** [Hình 4](https://arxiv.org/pdf/2608.13144v1#page=12) cho agreement toàn hệ thống 0,967 và hit rate 0,342 trên CIFAR-10. Nếu mọi miss trả đúng đầu ra MainNet, mọi bất đồng đều nằm trong hit. Do đó tỷ lệ bất đồng trong hit xấp xỉ (1 − 0,967) / 0,342 = 9,65%. Đây là tỷ số từ các trung bình đã làm tròn. Để biết lỗi so với nhãn thật cần dự đoán và nhãn từng ảnh. MainNet cũng có thể sai.

**Ba giới hạn cần giữ khi trích số.**

1. [P55, Hình 10–11](https://arxiv.org/pdf/2608.13144v1#page=16) cho hit rate của Tiny-ImageNet dùng cross-entropy giảm từ 47,2% ở 10 lớp còn 0,04% ở 50 lớp. Bản huấn luyện tăng cường đạt 12,4% ở 50 lớp. CIFAR-100 được nhắc ở tr. 10 và 18 như hướng mở. Trên CIFAR-10, một phép thử riêng cho hit rate 34,3% khi sạch, 9,3% khi crop mạnh và 15,2% khi rescale mạnh. Đây là thay đổi hit rate.
2. [P55, §6.8, Hình 12–13](https://arxiv.org/pdf/2608.13144v1#page=15) báo GPU chạy MainNet từ 8,38 ms/ảnh ở batch 1 xuống 0,207 ms/ảnh ở batch 128. GuardNet trên NPU mất 0,81–1,34 ms/ảnh cho encoding. Ở batch 1 còn có 0,22 ms tra cứu. Phải tách thời gian bình quân theo batch khỏi latency từng yêu cầu. Speedup 1,22–1,42× của cấu hình edge–cloud kết hợp số đo phần cứng với RTT giả lập. Không gắn mặc định nhãn batch 1 cho cả ba số trong Hình 3.
3. [P56, Bảng 1 và §4.2](https://arxiv.org/pdf/2608.17711v2#page=6) đo **cascade** SmallCNN và ResNet-18. Trên CIFAR-100 sạch, CO₂ ước tính của mạng lớn và cascade ở α = 0,9 là 0,295 và 0,029 theo thang của bảng, tỷ số khoảng 10,17. Accuracy tương ứng 77,1% và 74,4%. Con số khoảng 19 pp trên CIFAR-10-C là phần accuracy có thể tận dụng từ mạng lớn nhưng bị mất do định tuyến kém theo phân tích của tác giả. Cả hai kết quả thuộc cascade này, không đo LipCache.

**Đo lỗi nào?** Trên các hit, báo riêng tỷ lệ nhãn cache khác MainNet và tỷ lệ nhãn cache sai so với nhãn thật. Để quy tổn thất theo lớp, đếm cả hai chiều trên cùng ảnh. Với lớp thật c, gọi L là số ảnh MainNet đúng nhưng cache sai, G là số ảnh MainNet sai nhưng cache đúng. Nếu miss luôn trả đầu ra MainNet, mức giảm recall lớp c là `100 × (L − G) / N_c` pp, trong đó `N_c` gồm **mọi ảnh thật thuộc c**, kể cả miss. Lấy mức giảm lớn nhất qua các lớp và báo thêm `worst-class recall`. Ví dụ recall từ [90%, 50%] xuống [70%, 50%] giữ nguyên min nhưng lớp đầu mất 20 pp.

[D] **Đo tốc độ.** Trong luồng tuần tự với chi phí MainNet gần như cố định, thời gian trung bình xấp xỉ `T_guard + T_lookup + (1 − h) × T_main` với h là tỷ lệ hit. Chỉ có lợi khi phần thời gian tiết kiệm do hit vượt chi phí GuardNet và lookup. Đo trực tiếp latency toàn luồng ở cùng thiết bị, tải, batch size và giới hạn bộ nhớ. Tách latency từng yêu cầu khỏi thời gian bình quân theo batch. Báo riêng chi phí xây cache, số lần gọi MainNet và bộ nhớ.

**Đối chứng và điểm dừng.** So all-MainNet, LipCache gốc, lọc đồng thuận kèm siết toàn cục, biến thể siết theo lớp và [Gatekeeper, P57](https://arxiv.org/abs/2502.19335). Chọn ngưỡng trên dữ liệu phát triển rồi đo trên ảnh sạch và các corruption giữ riêng. So latency ở cùng giới hạn tổn thất theo lớp. So thêm tại cùng tỷ lệ gọi MainNet để kiểm chất lượng định tuyến. Nếu cascade hoặc siết toàn cục đã đạt yêu cầu với latency bằng hoặc thấp hơn, chưa có lý do thêm độ phức tạp. G9 là hướng T2 sơ bộ, chưa có phép đo của nhóm trên phần cứng đích.

[B] [DeepCache](https://xumengwei.github.io/files/MobiCom18-DeepCache.pdf) tận dụng vùng lặp giữa khung video, [Semantic Memory](https://arxiv.org/pdf/2112.02644) dùng độ giống nhau tích lũy qua nhiều tầng và [RetrievalGuard](https://proceedings.mlr.press/v162/wu22o.html) chứng nhận độ bền của truy hồi 1-NN. Các cơ chế này đã được đối chiếu sơ bộ. Rà cứu đối chứng và kiểm độc lập G9 còn mở.

### 4.5. XG01 — Nén k-NN và kiểm tra lại bằng nhãn

**RQ-XG01** — Với cùng classifier k-NN gốc, trần dung lượng B byte, tối đa q nhãn để lựa chọn và ngưỡng giảm recall từng lớp τ, khi nào mở rộng tập ứng viên từ giảm chiều sang giảm chiều kết hợp prototype selection làm tăng xác suất chọn được cấu hình vừa dung lượng và đạt yêu cầu trên lô test độc lập? Quy trình tận dụng được bao nhiêu cơ hội tăng thêm trong q nhãn?

**RG-XG01** — Nén bằng projection và prototype, chọn cấu hình dưới nhiều ràng buộc và chủ động chọn ảnh để mở nhãn đều đã có tiền lệ. Phần cần xác minh là khi nào lợi ích từ các ứng viên bổ sung lớn hơn phần cơ hội bị bỏ lỡ trong cùng ngân sách. Cần đo riêng khả năng tồn tại cấu hình đạt, khả năng chọn trúng, mức bằng chứng có được khi dừng và khả năng lặp lại trên dữ liệu mới.

**Bối cảnh.** k-NN lưu một tập vector tham chiếu kèm nhãn. Với ảnh mới, classifier tìm k vector gần nhất để bỏ phiếu. Giảm chiều bằng PCA giúp mỗi vector ngắn hơn. Prototype selection trong thiết kế này giữ lại một phần mẫu thật làm đại diện. Cả hai thao tác đều có thể thay đổi các hàng xóm và kết quả bỏ phiếu.

| Giới hạn | Cách dùng trong thiết kế đề xuất |
|---|---|
| B byte | Chốt trước phạm vi tính dung lượng. Nếu chỉ tính index dùng chung encoder, nêu rõ phần loại ra. Nếu triển khai cả hệ thống, cộng encoder, PCA, vector, nhãn, index và metadata. Đo dung lượng lưu thực và báo peak RAM riêng. |
| q nhãn | Mở nhãn thật của tối đa q ảnh **khác nhau** trong tập lựa chọn. Một nhãn dùng chung cho mọi ứng viên. Tách nhãn train và nhãn test độc lập khỏi q. |
| τ pp | Với mỗi lớp, lấy recall của k-NN gốc trừ recall của cấu hình nén trên cùng ảnh. Cấu hình đạt nếu vừa B và mức giảm lớn nhất D ở §1.2 không vượt τ. |

**Mục tiêu.** Tìm một cấu hình đủ điều kiện triển khai khác với tìm cấu hình nhẹ nhất. Mục tiêu thứ hai còn đòi hỏi loại được mọi cấu hình nhẹ hơn nếu muốn xác nhận tối ưu trên tập cố định. RQ-XG01 xét mục tiêu thứ nhất.

[B] [ProtoNN, E02](https://proceedings.mlr.press/v70/gupta17a/gupta17a.pdf) đã học phép chiếu và prototype cho thiết bị ít tài nguyên. [Nhánh X1 × X2](tasks/task2612/review.md) đặt câu hỏi khác. X2 tạo lưới cấu hình, X1 chọn trong lưới khi chỉ được mở tối đa q nhãn. `dim` thay số chiều, `joint` thay cả số chiều và tập prototype.

[CODA](https://openaccess.thecvf.com/content/ICCV2025/papers/Kay_Consensus-Driven_Active_Model_Selection_ICCV_2025_paper.pdf) khai thác đồng thuận và bất đồng để chọn ảnh đáng mở nhãn. [Pareto Testing](https://arxiv.org/abs/2210.07913) nghiên cứu tối ưu dưới nhiều ràng buộc. [Xu và cộng sự](https://arxiv.org/abs/2406.10490) xét kiểm soát risk khi chủ động lấy nhãn và dừng ở nhiều thời điểm. Cần đối chiếu giả định của từng phương pháp trước khi áp dụng cho mức giảm recall ròng của từng lớp và trần cứng q.

[C] Với cùng lô đánh giá, trần B và ngưỡng τ, đặt A = 1 nếu lưới có ít nhất một cấu hình đạt, S = 1 nếu quy trình chọn được cấu hình đạt trong q nhãn. M = A − S là cơ hội bị bỏ lỡ. Lấy trung bình theo cặp, rồi lấy `joint` trừ `dim` cho **ΔS = ΔA − ΔM**. ΔA ≥ 0 được bảo đảm nếu lưới joint chứa toàn bộ dim và cùng điều kiện chấm. ΔM tăng là giả thuyết cần đo. Cần so cả hai lưới cùng số ứng viên để tách tác động của kích thước lưới.

[C] Ví dụ giả định sau minh họa 100 lần chọn ghép cặp. Người đánh giá dùng đủ nhãn test để tính A sau khi quy trình đã khóa lựa chọn. Quy trình chọn chỉ thấy tối đa q nhãn ở tập riêng.

| Lưới | Có cấu hình đạt trên lô mới | Chọn được cấu hình đạt | Bỏ lỡ |
|---|---:|---:|---:|
| dim | 60 | 50 | 10 |
| joint | 80 | 45 | 35 |

Lưới rộng thêm 20 cơ hội, bỏ lỡ thêm 25 và thành công ít hơn 5 lần. Có thể bỏ lỡ do chưa đủ bằng chứng, chọn nhầm hoặc cấu hình đạt trên tập chọn nhưng trượt lô mới. Báo riêng từng tình huống, tính cả lần không chọn được vào mẫu số.

**Vì sao ảnh hai model cùng dự đoán vẫn có thể đáng mở nhãn?** [Ví dụ tính tay](tasks/task2612/review.md) có 19 ảnh đã xác nhận thuộc lớp c, mất ròng một dự đoán đúng và còn một ảnh chưa biết nhãn mà hai model đồng ý. Nếu ảnh này thuộc c, mức giảm là 1/20 = 5 pp. Nếu thuộc lớp khác, mức giảm là 1/19 ≈ 5,26 pp. Tại τ = 5 pp, kết luận thay đổi chỉ vì mẫu số. Cần tách trường hợp biết và chưa biết tổng số ảnh thật từng lớp.

[D] **Đối chứng và điểm dừng.** So ba chiến lược cùng trần q tích lũy. Chiến lược thứ nhất chỉ dùng dim. Chiến lược thứ hai dùng joint ngay từ đầu. Chiến lược thứ ba chỉ mở rộng khi dim chưa tìm được cấu hình đủ điều kiện và vẫn còn ngân sách nhãn. So thêm cách mở nhãn ngẫu nhiên với cách ưu tiên ảnh bất đồng. Nếu lưới rộng không tạo thêm cơ hội trong điều kiện triển khai, hoặc chiến lược đơn giản đã đạt kết quả tương đương với chi phí thấp hơn, hạ ưu tiên tìm kiếm phức tạp. [XG02 và XG03](tasks/task2612_3/research-gap.md) lần lượt kiểm vai trò của chênh lệch phiếu bầu và tách thay đổi ID prototype khỏi thay đổi PCA basis.

[A] [Ghi chép mục X](tasks/task2612/thao-luan.md) nêu MNIST seed 4 có mức giảm recall lớn nhất 3,01 pp với dim và 12,05 pp với joint. Chưa có `runs.csv` hoặc `X1_X2.html` trong workspace để tái tính. Chưa thể gán mức giảm này cho PCA xóa một hướng phân biệt. [Kiểm tra số học](tasks/task2612/check.py) còn cho thấy ở ngưỡng 5 pp, nếu cùng đơn vị nhãn thì 15 × 58,6 − 900 = −21 nhãn cho hai cặp còn lại. Cần trace thứ tự query để giải thích dấu âm.

[D] Giữ XG01 ở trạng thái hoãn đến khi kiểm được [O2, Certified Stopping for Active Model Selection](https://openreview.net/forum?id=n7HVyAoPNh), khôi phục dữ liệu gốc hoặc xác định phạm vi làm lại, đưa các claim E/N đã xác minh vào sổ chính và khóa biên byte B. OpenReview còn yêu cầu xác minh trình duyệt. Chưa có căn cứ để gắn nhãn bài đã được ICLR 2027 chấp nhận.

## 5. Đủ 16 mã ứng viên và trạng thái từng hướng

[A] [Bảng tổng hợp gap](topics/03_model_selection_and_research_gaps/gap-synthesis.md), [bảng quyết định](D5_reason.md) và [năm thiết kế](topics/03_model_selection_and_research_gaps/research-pathways.md) dùng ba tầng. T1 thuộc phạm vi gốc. T2 cần quyết định mở rộng theo [PLAN §7](.tmb/PLAN.md). T3 là nhánh cục bộ cần thẩm định dữ liệu và phạm vi trước khi nhập vào nghiên cứu chính.

**16 mã gồm 9 G, 2 H và 5 XG.** Sáu hướng có RQ và RG chi tiết trong bản bàn giao gồm năm pathway A–E và G4 dự phòng. Ký hiệu A–E ở cột trạng thái bên dưới chỉ các pathway. Trong §3, Rule A–E là các quy tắc riêng của G1.

| Mã | Tầng | Trạng thái | Câu hỏi hoặc lý do giữ, thu hẹp, hoãn |
|---|---|---|---|
| G1 | T1 | A · Giữ ở D4 | Khi B loại hết nhóm dẫn đầu, hiệu quả trái chiều giữa hai pool ở m = 4 và 8. Cần kiểm khả năng dự báo trên pool mới và kết quả sau refit (§3.9). |
| G2 | T1 | Hoãn bản rộng | So k-NN và linear probe đã có P11 và P09. Cần khác biệt có ích về đích triển khai hoặc chi phí chọn. |
| G3 | T1 | Hoãn | Đổi benchmark sang LAION-C chưa xác định cơ chế mới cho ECE dưới shift. |
| G4 | T1 | Dự phòng hẹp | So pruning tự động và backbone selection ở cùng trần compute downstream. Đích là WGA. |
| G5 | T1 | Loại bản rộng | P25 và P26 đã khai thác hai cách ghép biểu diễn cho hai mục tiêu gần. |
| G6 | T2 | B · Mở có điều kiện | Đo worst-class accepted coverage cùng sàn acceptance, chênh lệch abstention và kích thước tập. |
| G7 | T2 | C · Thu hẹp | Kiểm giá trị của lịch sử và reset ở cấp mô hình với ECE, recall lớp yếu và chi phí trên luồng mới. |
| G8 | T2 | Hoãn | Thay đổi thứ hạng khi đổi quy ước nhãn đã có P36 và P37. |
| G9 | T2 | E · Sơ bộ | So lợi ích của cache với cascade ở cùng giới hạn suy giảm theo lớp và cùng phần cứng. |
| H1 | T1 | Hạt giống lịch sử | [P02](topics/01_image_processing_and_recognition/origins.md) gợi ý kiểm độ đa dạng người viết khi cố định số mẫu và dung lượng bảng. Thiếu rà cứu hiện đại riêng. |
| H2 | T1 | Hạt giống lịch sử | [P03](topics/01_image_processing_and_recognition/digits.md) gợi ý kiểm độ bền của ngưỡng rejection khi crop hay segmentation thay đổi. G6 kế thừa động cơ nhưng đổi bài toán. |
| XG01 | T3 | D · Hoãn | Phân biệt cơ hội có cấu hình đạt với khả năng chọn trúng trong B và q. Còn bốn điều kiện ở §4.5. |
| XG02 | T3 | Chẩn đoán | Với k-NN không trọng số, thay r hàng xóm có thể giảm cách biệt phiếu tối đa 2r. Margin ban đầu > 2r đủ giữ nhãn. Cùng overlap 2/3 vẫn có thể cho kết quả khác. |
| XG03 | T3 | Chẩn đoán | [Bốn nhánh](tasks/task2612/review.md) kết hợp chọn ID trước hoặc sau chiếu với dùng PCA toàn train hoặc refit trên subset. Tách thay đổi ID khỏi thay đổi basis. |
| XG04 | T3 | Hoãn | Ưu tiên quota cho lớp yếu cần kiểm độ ổn định giữa các lô và phân biệt với [NUCS](https://arxiv.org/pdf/2504.13234) và [REDUCR](https://papers.neurips.cc/paper_files/paper/2024/file/96ddbf813f042e8ff891b4d6f7149bb6-Paper-Conference.pdf). |
| XG05 | T3 | Tiêu chí chi phí | Nếu chi phí đầu kỳ tăng F và mỗi lượt tiết kiệm s, cả hai dương và cùng đơn vị, số lượt hòa vốn bằng F/s làm tròn lên. |

[C] Ví dụ kiểm XG05 từ [E23, Bảng 3](https://arxiv.org/pdf/2108.13465v2#page=6). Trên VGG16/CIFAR-100, APoZ tăng 15,68 Wh lúc đầu và tiết kiệm khoảng 3,32 × 10⁻⁷ Wh mỗi lượt. Hòa vốn GPU khoảng 47,23 triệu lượt, đồng thời accuracy giảm 2,78 pp. Không chuyển ngưỡng hòa vốn này sang k-NN.

## 6. Kiểm kê hồ sơ và các điểm cần sửa khi trích dẫn

### 6.1. Hiện trạng và lịch sử đối chiếu

[A] **Sau S30.** [Sổ chính](notes/evidence.csv) có 81 ID claim riêng, 10 cột, không có ô trống. [Nhật ký](logs/source-search-history.md) ghi bổ sung P59–P70. [ROADMAP](.tmb/ROADMAP.md) ghi nhận lượt đồng bộ S30 cho các đính chính ở §6.2, [BibTeX](latex/references.bib), [LAYOUT](.tmb/LAYOUT.md) và báo cáo LaTeX. [Gói L4](.tmb/DELEGATES.md#31-focused-l4-second-reader-package-for-g1-pre-d45-gate) còn chờ người đọc độc lập.

**Phạm vi bản cập nhật này.** Đối chiếu lại sáu RQ/RG, bổ sung đối chứng về coreset (§4.1), selective adaptation (§4.3) và active model selection (§4.5). Tải lại sáu tệp của hai pool CIFAR-10 theo commit ở §3.7. Ba tệp của 4070 trùng từng byte với bản đã dùng trước đó. Hai cách tính theo lớp khớp trên cả hai pool. P69-C1 mô tả kiểm tra toàn tập. Dùng §3.8 cho phép chia lại theo lớp và §3.9 cho phân tích quyết định, kiểm tra hai nửa cố định và đối chứng H. Các bổ sung này chỉ nằm trong bản bàn giao, chưa có rà cứu trích dẫn toàn diện mới hay xác nhận L4.

**Bảng dưới lưu mốc lịch sử trước S30.** Các số lượng tài liệu, lần chạy và bản PDF phản ánh lần kiểm ngày 28/12.

| Hạng mục | Kết quả kiểm ngày 28/12 |
|---|---|
| Tiến độ | [ROADMAP](.tmb/ROADMAP.md) và [README](README.md) xác nhận D1–D2 hoàn tất. Có đối chiếu D3.1–D3.4, trong đó D3.4 tách a/b, nhưng Phase D3 vẫn chờ duyệt đầy đủ. D4 đang sàng lọc. D4.5 chưa qua. Chưa thấy `proposal.md`. |
| Tài liệu nền | [D1.3](notes/review-protocol.md) ghi 9 văn bản gồm cả P04b và P04. Kiểm số trang các bản PDF cho 9 + 8 + 11 + 3 + 10 + 7 + 16 + 8 + 47 = 119. Việc đọc trọn trước đây do nhật ký ghi nhận. Hai bản Fukushima có ví dụ trùng. |
| Sổ chính | [evidence.csv](notes/evidence.csv) có 69 ID claim riêng, 10 cột, không có ô trống, 59 mã nguồn P kể cả P04b. Nhiều dòng có chung công trình. |
| Sổ cục bộ | [E01–E25](tasks/task2612/evidence.csv) có 25 dòng, 12 cột. [N01–N03](tasks/task2612_3/research-gap.md) là 3 mục riêng. Hai nhóm chưa được cộng vào 69 dòng. |
| Lịch sử | [Nhật ký](logs/source-search-history.md) có OR1–OR3, SD1–SD7, SC1–SC4, rồi S1–S29 và nhiều truy vấn con. S29 là mã đợt của chuỗi S. Không thể đếm tổng lịch sử là 29 truy vấn. |
| Kiểm số học | Chạy lại [check.py](tasks/task2612/check.py) thành công, gồm kiểm bảng VIBES, 243 trường hợp cực trị hữu hạn và các ví dụ XG. Việc tái tính 8 CSV từ GitHub ở §3.1 được làm riêng. Không chạy train hay inference. |
| Báo cáo | [Sổ Việt](latex/main_vi.pdf) và [sổ Anh](latex/main.pdf) mỗi bản 25 trang. [Báo cáo Việt](latex/research_gap_report_vi.pdf) và [báo cáo Anh](latex/research_gap_report_en.pdf) mỗi bản 13 trang, đều có G9. [BibTeX](latex/references.bib) có 61 khóa riêng, mỗi báo cáo gap có 61 mục tài liệu tham khảo. |
| Biên dịch | Build cả bốn bản trong thư mục tạm bằng latexmk và XeLaTeX. Cả bốn thành công, số trang và văn bản trích xuất khớp bản lưu. Không thấy `Overfull` hoặc `Missing character`. Có tổng cộng 22 cảnh báo `hyperref` về chuỗi PDF. Không có `lint_tex.py` trong workspace để chạy lại lint cũ. |
| Cẩm nang | [READING, phần B](READING.md) có 52 liên kết tới 52 tệp tồn tại. Danh mục này loại chính cẩm nang, hai tệp giấy phép và có trước FINAL.md. |
| Phản biện | [Research pathways, §6](topics/03_model_selection_and_research_gaps/research-pathways.md) ghi phản biện tự động cho G1, G6, G7, XG01. G9 còn sơ bộ. [DELEGATES](.tmb/DELEGATES.md) có 11/11 dòng C1–C5 và R1–R6 ở trạng thái Open. Chưa có xác nhận L4 trong hồ sơ. |

### 6.2. Những khác biệt giữa sổ, bản dán và nguồn gốc

Các lỗi trích dẫn dưới đây được ghi nhận khi kiểm bản ngày 28/12. Dùng phiên bản và vị trí đã đính chính khi trích dẫn.

- **P22-C1, dòng 33.** [Địa chỉ li25x](https://proceedings.mlr.press/v267/li25x.html) mở bài Flat-LoRA. LAION-C của **Fanfei Li** và cộng sự nằm tại [li25aw](https://proceedings.mlr.press/v267/li25aw.html). Khóa `li2025laionc` trong BibTeX cũ ghi sai chữ đầu tên tác giả đầu. Dùng [Bảng 10](https://arxiv.org/pdf/2506.16950#page=22) khi cần số liệu LAION-C.
- **P32-C1, dòng 43.** Dẫn Bảng 18 cho 7/8 trên SigLIP và Bảng 7 cho 12/12 trên CLIP-ResNet50. Hai mẫu số khác nhau.
- **P50-C1, dòng 62.** Sổ cũ ghi v1. [v1](https://arxiv.org/pdf/2610.06846v1) là *BiasFlow*, 19 trang. [V2](https://arxiv.org/pdf/2610.06846v2) ngày 09/12/2026 có 27 trang và đổi tên bài. Kết quả 85,7% xuống 45,5% WGA, 61,2% với BFR và quy tắc phá hòa trích ở §3.2 của bản tổng hợp này thuộc v2.
- **P54-C1 và P55-C1, dòng 66–67.** C100-C trong P54 là phép tạo Contrast của tác giả. P55 có hai lần nhắc CIFAR-100, chưa báo thí nghiệm trên đó. Các liên kết dòng 47 cho P40-C2 và 62 cho P55-C1 trong bản trao đổi đã lệch. Hiện chúng lần lượt nằm ở dòng 52 và 67.
- **Tệp báo cáo.** [daily.md](daily.md) còn ghi bản gap 12 trang, chưa có G9. [Audit cũ](notes/verification-audit.md) còn lưu nhắc nhở cập nhật P54/P55 trong hai sổ. Các PDF hiện có đã chứa G9 và ghi chú cập nhật. Ưu tiên nội dung kiểm được trên chính tệp.

### 6.3. Ranh giới của lần kiểm chứng

[A] [Audit ngày 27/12](notes/verification-audit.md) ghi 62 dòng qua 54 PDF, 3 dòng qua GitHub và 4 dòng thiếu PDF trực tiếp. Trong 353 chuỗi số được báo cáo, 277 khớp đúng trang, 59 khớp ở trang khác và 17 chưa khớp nguyên văn. Không thấy `run_full_audit.py` để tái lập đúng quy tắc tách token. Khớp chuỗi số chưa chứng minh đúng nguồn, đúng phiên bản hay đúng mẫu số.

Lượt kiểm ngày 28/12 đã thu thập PDF cho 58 mã P, tính cả P04b. P15 được kiểm riêng qua mã và dữ liệu. Đã kiểm các bảng, hình và đoạn liên quan đến bản trao đổi, gồm ảnh scan của P03, cùng mã và CSV ở §3. Bốn dòng từng thiếu PDF có bản đối chiếu công khai qua [P14](https://arxiv.org/pdf/2307.02732v1#page=7), [P17](https://arxiv.org/pdf/2410.02735v2#page=7), [P22](https://arxiv.org/pdf/2506.16950#page=22) và [P24](https://arxiv.org/pdf/2401.06209#page=7). Đây là kiểm tra theo claim của bản dán, chưa phải tái thẩm định từng ô của cả 69 dòng hoặc đọc độc lập toàn văn mọi bài.

[PLAN1](PLAN1.md) tách L1 tìm đúng cụm từ, L2 tìm từ đồng nghĩa và đọc ngữ cảnh, L3 tìm nguồn ngoài và truy vết trích dẫn, L4 có người thứ hai kiểm chéo. Các nhãn L1–L3 trong audit cũ phụ thuộc từng hướng và phạm vi tìm. Chưa có căn cứ gán các mức này đồng loạt cho mọi dòng hay kết luận tuyệt đối rằng chưa ai làm.

**Rà bổ sung cho G1 ngày 28/12.** [S27-14](logs/source-search-history.md) ghi hai truy vấn trả 0 kết quả. Khi tìm rộng hơn theo `worst-class accuracy`, `worst-class recall`, `tie-broken`, `tie-breaking`, `few-shot validation`, `backbone selection`, `checkpoint selection` và `selection regret`, đã xác định các tiền lệ từng phần ở §3.2–3.3. Hai bài của Liu và Nikolaou được bổ sung để đánh giá novelty trong bản này, ngoài 69 dòng đã kiểm kê.

[A/B] Đã rà danh mục tham khảo và bài trích dẫn qua OpenAlex cho các bản ghi liên quan đến [P50](https://openalex.org/W7220724148), [P13](https://openalex.org/W4321855250), P10, P14, P19, Liu, Nikolaou và bản ghi [VIBES năm 2024](https://openalex.org/W4403444354). Với P13, lượt tra bài trích dẫn có lọc tiêu đề theo chủ đề. Hai đầu mối được đối chiếu thêm là [AMSEL, tr. 1](https://www.blunk.sh/blunk2025amsel.pdf#page=1), chọn head trên feature extractor cố định theo tương quan ước lượng lúc test, và [ITM, tr. 17](https://papers.neurips.cc/paper_files/paper/2025/file/34678d08b36076de986df95c5bbba92f-Paper-Conference.pdf#page=17), dùng accuracy sau fine-tuning làm cơ sở xếp hạng. Chỉ mục có thể thiếu trích dẫn gần đây hoặc tách nhiều phiên bản. Đây là lượt rà có chọn lọc, chưa đạt điều kiện dừng D4.4 cho toàn bộ ứng viên và chưa có L4.

### 6.4. Phạm vi rà thêm cho phản biện G1

[A] Mốc rà 28/12/2026. Tìm trong tài liệu công khai, tìm full text arXiv và truy vết OpenAlex. Ba cụm truy vấn chính là `worst-class accuracy / worst-case recall / balanced accuracy + model selection`, `validation ties / tie rule / near ties + few-shot backbone selection / selection regret` và `worst-group accuracy + validation budget / selection bias / checkpoint selection`. Kiểm riêng ưu tiên min, xử lý hòa, lượng nhãn, đối tượng chọn và thước đo đầu ra. Tìm thêm dữ liệu dự đoán sẵn để kiểm điều kiện xảy ra đồng hạng.

| Lượt truy vết | Điểm xuất phát và cách đọc kết quả |
|---|---|
| 1 | Truy cả tài liệu tham khảo lẫn công trình trích dẫn của 13 bản ghi, gồm P10, P13, P14, P15, P19, P50, Liu, Nikolaou, Zhang, LaBonte, Narasimhan–Menon, Rangwani và Tsirigotis. Nhận 501 ID nguồn tham khảo và 237 ID trích dẫn, trùng 9 ID, còn 729 ID. |
| 2 | Đọc chéo từ [Marchenko–Somov](https://openalex.org/W7241982892), [ProME](https://openalex.org/W7203485836), [Robust Distillation](https://openalex.org/W4282963819), [Ghaznavi và cộng sự](https://openalex.org/W4403346150) và [Risk-Controlling Model Selection](https://openalex.org/W4389363970). Thêm 142 ID. |
| 3 | Truy tiếp [CCDB](https://openalex.org/W4416374911), [CAPRA](https://openalex.org/W7168124804) và [Fisher-Glass](https://openalex.org/W7225701287). Thêm 99 ID. Lượt lọc này chưa thấy đối chứng gần hơn làm thay đổi phán quyết. |

[A/C] Tổng cộng 970 ID khác nhau theo OpenAlex. Lọc tiêu đề không phân biệt hoa thường bằng biểu thức `select|validat|choice|few.shot|worst.class|worst.group|recall|confiden.*group|transferability|tie.break|group robust` cho 97 ID. Đây là số bản ghi sau truy vấn và lọc tiêu đề, chưa loại mọi phiên bản trùng công trình. Chỉ đọc sâu các đối chứng liên quan, gồm code SubpopBench và Boundary Mass. Không dùng số ID như số bài đã đọc toàn văn hoặc bằng chứng phủ định tuyệt đối.

**Giới hạn.** Chỉ mục có thể chậm với bài mới, nhất là [Zhang](https://openalex.org/W7225731298), P50 v2 và Marchenko–Somov. [Bài workshop của Bitterwolf và cộng sự](https://openreview.net/pdf?id=QxIXCVYJ2WP) chỉ đọc được các đoạn đã lập chỉ mục về đánh giá lớp yếu. Truy cập trực tiếp PDF bị chặn. Chưa dùng bài này để loại trừ tiền lệ. CoChat yêu cầu xác thực lại. Các bài và phép tính mới ở §3.6–3.7 được ghi trong bản bàn giao này, tách khỏi sổ S29. Lượt truy vết có giới hạn này bổ sung D4.4 cho G1. Vẫn cần người thứ hai kiểm nguồn sát nhất và các tài liệu còn thiếu trước khi đóng phần novelty.


## 7. Quyết định trước D5

### 7.1. Vì sao vẫn ưu tiên G1 sau P50 v2?

[D] **Xếp G1 đầu danh sách cần kiểm tiếp trong phạm vi hiện tại.** P50 làm giảm khả năng nhận novelty cho riêng quy tắc, đồng thời cung cấp một quy trình đã được dùng trong nghiên cứu để G1 kiểm tra. Một nhóm muốn áp dụng quy trình đó khi chỉ có vài nhãn mỗi lớp vẫn thiếu câu trả lời thực dụng. Họ cần biết có nên để một lớp với hai ảnh validation loại bỏ backbone dẫn đầu về trung bình hay không, và quyết định ấy đáng giá bao nhiêu pp trên ảnh mới.

1. **Đúng câu hỏi và đúng đơn vị.** G1 chuyển câu hỏi về lớp khó trong [TAO](latex/TAO.md) thành một lựa chọn cụ thể, một baseline khả thi và một lợi ích theo pp. Giới hạn giảm `mean recall` giúp người dùng cân nhắc cái giá của việc ưu tiên lớp thấp nhất. Nếu mục tiêu thật là một lớp đã chỉ định hoặc một nhóm con, phải đổi thước đo tương ứng.
2. **Có thể kiểm từng thành phần.** Trên cùng ảnh và cùng dự đoán, A, B, C chỉ thay cách chọn. Không cần train thêm ba bộ backbone để so chúng. Có thể bác bỏ sớm giả thuyết đổi quyết định nếu A và B luôn trùng. Chi phí tạo feature ban đầu, refit và LOO-CV vẫn cần dự toán riêng.
3. **Kết quả có thể đổi hành động theo cả hai chiều.** Khi lợi ích đủ lớn và không vi phạm giới hạn trung bình, người dùng có căn cứ đổi quy tắc. Khi cận trên vẫn thấp hơn mức tăng cần thiết, họ có căn cứ giữ baseline trong điều kiện đã kiểm. Nếu chỉ có B − C dương, khuyến nghị có thể chỉ là quy định rõ cách xử lý đồng hạng cho người đã dùng min.
4. **Ít điều kiện bổ sung so với các phương án còn mở.** Việc đánh giá dùng dữ liệu phân loại ảnh tĩnh thuộc T1. Với mục tiêu chi phí của TAO, phải cộng cả chi phí thử 8 backbone và so với một backbone định trước. Hiện chưa có số đo cho phép kết luận G1 giúp tiết kiệm chi phí.

| Hướng | Bằng chứng và quyết định có thể thay đổi | Vì sao xếp như vậy trong phạm vi hiện tại? |
|---|---|---|
| **G1** | P13/P50 có quy tắc gần. Trên CIFAR-10, hiệu quả của B so với A thay đổi theo pool. ImageNet-X cho thấy min có thể mất tác dụng. Người dùng cần biết điều kiện nào đổi kết luận. | Ưu tiên kiểm vì có phép so sánh trực tiếp và có thể phát hiện trường hợp hai cách chọn tương đương. Còn thiếu bằng chứng pool frozen backbone + linear probe, CIFAR-100 và head refit đúng thiết kế. |
| **G4** | Quyết định dùng ngân sách cho lọc dữ liệu hay chọn backbone. | Dự phòng T1. Cần phân biệt cơ chế lọc downstream với các tiền lệ ở §4.1 và đặt hai can thiệp lên cùng ngân sách. |
| **G6** | Có bằng chứng về vấn đề coverage và abstention dưới shift. Người dùng chọn lúc nào cần chuyển ca cho người xét duyệt. | Ưu tiên hơn nếu mục tiêu chính là chất lượng trên các ca được chấp nhận. Đòi hỏi phạm vi T2 và thiết kế calibration riêng. |
| **G7** | Có bằng chứng ECE xấu đi khi thích nghi. Quyết định cập nhật, giữ hay reset mô hình. | Cần luồng dữ liệu, trạng thái theo thời gian và phân biệt với gating của P54. Thuộc T2. |
| **G9** | Hệ thống cần chọn cache hay cascade để giảm latency. | Đáng ưu tiên nếu mục tiêu chính là độ trễ trên thiết bị xác định. Cần đo trên phần cứng đích và kiểm rủi ro theo lớp. Thuộc T2. |
| **XG01** | Chọn cấu hình k-NN thỏa giới hạn byte và ngân sách nhãn. | T3 còn thiếu hồ sơ chạy và đối chiếu độc lập ở §4.5. |

### 7.2. G1 còn thiếu gì để qua D4.5?

**Giữ G1 ở D4, chưa qua D4.5.** §3.9 xác định được quyết định làm đổi chiều kết quả ở hai pool và cho thấy dấu này lặp lại khi đổi nửa ảnh chấm ở m = 4 và 8. Hai lượt vẫn dựa trên cùng kho dự đoán. Còn thiếu bằng chứng độc lập trên frozen backbone, căn cứ thực tế cho mức lợi ích cần đạt, dự toán khả thi và rà soát L4.

#### Các phản biện có thể khiến bài bị từ chối

| Phản biện của reviewer | Điều cần sửa để trả lời được |
|---|---|
| **R3. Hiện tượng chính có thể chỉ là hệ quả của phép lấy min.** Một lớp trượt hết ảnh đủ khiến W bằng 0. Các backbone cũng có thể cùng đứng đầu cả min và mean. | Định trước dự báo về tỷ lệ A khác B theo m, số lớp và độ khó từng lớp. Tính cả số lần A = B, B = C, cả ba trùng và B khác cả hai. Nếu chỉ thấy các trường hợp tất yếu như m = 1, giá trị thực nghiệm còn thấp. |
| **R4. Đẳng thức ở §3.4 chưa nhận diện nguyên nhân.** C − A đổi cả tập được phép chọn lẫn cách chọn trong tập. Hơn C chưa đủ để đổi từ A. | Giữ B − A làm hiệu quả chính, B − C làm đối chứng trong S. Nếu muốn tách cả bước lọc, thêm U chọn đều trên toàn pool. Khi đó C − U đo tác động của lọc khi cùng chọn đều, B − A đo tác động của lọc khi cùng ưu tiên mean. Dùng cùng kết quả ứng viên và báo rõ chi phí nếu cần refit thêm cho U. |
| **R5. Lớp yếu trên test cũng được xác định từ số đo có nhiễu.** Tối đa hóa điểm trên validation rồi chọn báo cáo đẹp nhất giữa nhiều m, pool hoặc dataset có thể làm kết quả lạc quan. | Chốt trước một so sánh chính, giữ test riêng, báo mọi điều kiện đã đăng ký. Phân biệt min của các recall quan sát với min trong quần thể. Khi suy rộng, tính lại min trên từng mẫu ghép cặp và kiểm độ nhạy khi nhiều lớp sát đáy. Báo thêm recall trên đúng lớp yếu của baseline đã xác định từ dữ liệu phát triển. |
| **R6. Chênh lệch sau refit có thể khác trước refit.** Nâng m vừa làm điểm chọn chi tiết hơn, vừa tăng số nhãn cho head cuối. E còn phụ thuộc chất lượng xác suất. | So A và B tại cùng m trên cùng head trước và sau refit. Dùng cùng cách chuẩn hóa, solver và L2. Nếu E thắng, kiểm thêm biến thể chỉ dùng loss trong S trước khi quy kết cho việc giảm hòa. |
| **R7. Kết quả có thể do pool được chọn hoặc do lặp giả.** Một model trội cả hai metric sẽ làm mọi quy tắc gần nhau. 200 mẫu con dùng chung train chưa chứng minh tính tổng quát. | Ghim pool trước, báo tần suất từng backbone thắng, kiểm độ nhạy khi bỏ từng ứng viên theo kế hoạch cố định. Tính sai số theo đơn vị độc lập, giữ ghép cặp. Không chọn lại pool theo test. Nếu chỉ đủ một benchmark, giới hạn kết luận ở benchmark đó. |

[C] **R5 có thể lớn đến đâu?** Ví dụ giả định 100 lớp đều có recall thật 80%, mỗi lớp 100 ảnh test độc lập. Nếu X là số đúng trong một lớp, `X ~ Binomial(100, 0,8)`. Kỳ vọng số đúng của lớp thấp nhất là `Σ từ k = 1 đến 100 của P(X ≥ k)^100 ≈ 69,49`. Như vậy min đo được trung bình chỉ là 69,49% dù từng lớp có recall thật 80%. Đây là minh họa về phép lấy cực tiểu. Không cộng 10,51 pp vào kết quả thực hoặc giả định sai lệch tự triệt tiêu khi so hai backbone. [Cawley và Talbot](https://www.jmlr.org/papers/v11/cawley10a.html) giải thích thêm rủi ro tối ưu quá mức trên tiêu chí chọn có phương sai lớn.

#### Đối chiếu bốn điều kiện trong PLAN

| Điều kiện [PLAN §5](.tmb/PLAN.md) | Bằng chứng hiện có | Phần còn thiếu để chốt |
|---|---|---|
| **1. Hiện tượng có lặp lại?** | **Một phần.** A khác B trên cả hai pool DS3Lab nhưng mức lợi phụ thuộc pool. Hai pool dùng lại cùng ảnh. ImageNet-X cho thấy W có thể bằng 0 đồng loạt. | Tìm bằng chứng độc lập gần thiết lập frozen backbone và linear probe. Định trước cách kiểm cả trước và sau refit trong đề cương. |
| **2. Còn câu hỏi có hệ quả?** | **Đã thu hẹp.** §3.6 chỉ ra P13, P50, CCDB, Zhang và Marchenko đã giải quyết từng phần. | Người thứ hai kiểm độc lập các bảng, code và đối chứng gần nhất, tìm thêm cách gọi tương đương và ghi nhận phần làm thay đổi kết luận. Nếu công trình gần đã cho cùng khuyến nghị, giải thích vì sao cơ chế ở đây có thể đổi kết quả hoặc dừng. Xem phạm vi tra cứu §6.4. |
| **3. Ai sẽ quyết định khác đi?** | **Có người dùng và đơn vị.** Người chọn một backbone giữa A và B, lợi ích theo pp, giới hạn giảm mean recall và chi phí chọn. | Gắn với một tình huống thực sự ưu tiên lớp có recall thấp nhất. Ghi căn cứ để một mức tăng được coi là đáng đổi, mức giảm trung bình chấp nhận được và chi phí của lựa chọn sai. Nếu rủi ro nằm ở một lớp cố định, đổi câu hỏi trước khi đề xuất G1. |
| **4. Có kiểm được công bằng?** | **Có thiết kế, thiếu xác nhận.** [CIFAR-100](https://www.cs.toronto.edu/~kriz/cifar.html) đủ số ảnh theo mô tả. Có thể kiểm cách tính từ dữ liệu công khai ngoài benchmark chính. Số lần fit của LOO-CV phụ thuộc các mức nhãn sẽ chọn ở §3.5. | Ghi phiên bản và quyền sử dụng dữ liệu, checkpoint, phương án kiểm trùng, thiết bị, giới hạn tính toán và lưu trữ. Xác định so sánh tối thiểu nào khả thi. Nếu cần giảm LOO-CV, chốt điều kiện đánh giá chung trước và giới hạn kết luận ở phần đã so. |

**Thứ tự xử lý đề xuất [D].**

1. **Kiểm bằng chứng có thể loại G1.** Đối chiếu độc lập §3.6–3.9, nhất là việc ghép dự đoán với nhãn. Tìm bảng dự đoán theo ảnh gần pool mục tiêu để kiểm liệu A và B có khác nhau đủ thường xuyên. Nếu lợi ích tối đa khả dĩ nằm dưới δ và kết quả không làm thay đổi quyết định nào, hạ ưu tiên.
2. **Trước quyết định D4.5,** ghi lại bốn câu trả lời kèm nguồn, điều kiện còn bất định và xác nhận của người đọc thứ hai theo [PLAN1](PLAN1.md) và [DELEGATES](.tmb/DELEGATES.md). Chưa có xác nhận L4. Phản biện trong tài liệu này không thay thế người đọc độc lập.
3. **Nếu qua D4.5,** chuyển tối đa một hướng sang D5. Trong đề cương, khóa giá trị δ, ε, điều kiện chính, phương pháp ước lượng độ bất định, số lần lặp, giới hạn chi phí và quy tắc dừng. Chỉ chạy pilot sau khi đề cương được duyệt. Không yêu cầu chứng minh B thắng bằng test của dự án để được qua vòng sàng lọc.

### 7.3. Khi nào nên giữ, hạ ưu tiên hoặc dừng?

[D] Đây là quy tắc đọc kết quả dự kiến, chưa có dòng nào là kết quả thực nghiệm của G1.

| Bằng chứng có được | Quyết định phù hợp |
|---|---|
| Tìm thấy công trình đã đo cùng quyết định, cùng đối chứng, cùng hệ quả khi thiếu nhãn và rút được khuyến nghị tương đương. | Hạ ưu tiên G1 vì phần đóng góp dự kiến đã có tiền lệ trực tiếp. Chỉ giữ nghiên cứu lặp lại nếu có lý do cụ thể khiến kết luận có thể đổi. |
| B luôn bằng A hoặc cận ở §3.5 cho thấy không thể vượt δ trên tập lần chọn đang xét. | Dừng kỳ vọng B tạo lợi ích đủ lớn trên tập đó. Nếu B cũng luôn bằng C, nhánh phá hòa không còn khác biệt để đo ở điều kiện này. |
| Cận dưới khoảng 95% cho B − A vượt δ và cận dưới cho thay đổi `mean recall` đạt ít nhất −ε. | Có cơ sở đổi từ A sang B trong điều kiện đã chốt. Đọc thêm C − A và B − C để giải thích nguồn lợi ích. Cần so với D, E và LOO-CV trước khi gọi B là lựa chọn tốt nhất trong nhóm. |
| Cận trên cho B − A thấp hơn δ hoặc có bằng chứng mức giảm trung bình vượt ε. | Giữ A làm baseline theo mục tiêu đã đặt. Nếu E hoặc LOO-CV vượt B đủ mức đã chốt, đạt guardrail và trong ngân sách, bỏ tuyên bố B có ưu thế. |
| Khoảng còn chạm hoặc cắt ngưỡng lợi ích, hoặc chưa đủ chính xác để xác nhận guardrail. | Ghi nhận chưa phân định được. Chỉ xem xét tăng số lần lặp độc lập nếu chi phí và mức chính xác mục tiêu cho phép. |

### 7.4. Ký hiệu và quy tắc đọc kết quả G1

| Ký hiệu hoặc cụm | Nghĩa |
|---|---|
| m_val | Số ảnh có nhãn của mỗi lớp dành cho validation. RQ1 xét m_val > 1. Các mức cụ thể sẽ được xác định trong protocol thực nghiệm. m_val = 1 là kiểm tra riêng vì Rule A và B đồng nhất theo thiết kế. |
| Rule A | Chọn backbone có mean recall validation cao nhất. |
| Rule B | Chọn backbone có worst-class recall validation cao nhất, rồi dùng mean recall để phá hòa. |
| B − A | Khác biệt của cả quy tắc B so với baseline A, đo trên cùng ảnh. |
| B − C | Khác biệt của cách phá hòa bằng mean so với chọn đều trong cùng tập có min recall cao nhất. |
| H | Giữ những ứng viên đồng thời cao nhất theo M và W nếu có, nếu không thì dùng A. Chia đều xác suất khi hòa. |
| Rule E | Tính cross-entropy trung bình theo từng lớp và lấy giá trị lớn nhất cho mỗi ứng viên. Chọn ứng viên có giá trị này thấp nhất. Biến thể chỉ áp dụng trong S kiểm riêng khả năng phá hòa. |
| LOO-CV | Giữ lần lượt một ảnh trong tập nhãn dùng cho fit/chọn để validation chéo, fit lại head từng lần rồi tổng hợp dự đoán. |
| 5 splits × 200 resamples | Đề xuất 5 lần chia tập train và 200 tập con validation trên mỗi lần chia. Đây là thiết kế dự kiến, chưa chạy. Các tập con lồng nhau phụ thuộc nhau, không phải 1.000 phép lặp độc lập. |
| δ | Mức tăng tối thiểu test worst-class recall (pp) mà nhóm coi là đáng đổi quy tắc. Phải chọn trước khi mở test. |

Câu “khi m_val = 1, Rule B đồng nhất với Rule A” đúng trong thiết kế cân bằng lớp, cùng head, cùng cách phá hòa cuối cùng. Lý do là mỗi recall chỉ có 0 hoặc 1. Hoặc có lớp bị trượt, làm min của mọi mô hình bằng 0, hoặc có mô hình đúng tất cả lớp, làm min bằng 1. Trường hợp đầu, B dùng mean như A. Trường hợp sau, mọi mô hình min = 1 đều có mean = 1, nên A và B cùng giữ đúng nhóm đó.

Pilot-0 là thí nghiệm thăm dò dự kiến sau khi D5 được duyệt. §3.8 chỉ dùng dự đoán công khai của các classifier có sẵn. Quy tắc dừng ở §7.3 phân biệt bằng chứng không đạt mức lợi ích tối thiểu với trường hợp chưa đủ chính xác để kết luận.

**Kết luận bàn giao.** Ưu tiên kiểm G1 trong D4 vì hai pool cho kết quả khác nhau và có thể kiểm được lý do thay đổi quyết định. Giữ G4 làm dự phòng T1. G6, G7 và G9 cần được xem xét theo mục tiêu triển khai và phạm vi T2. XG01 còn thiếu dữ liệu gốc, biên dung lượng và đối chiếu O2. Chưa hướng nào đủ căn cứ qua D4.5. Chỉ chuyển tối đa một hướng sang D5 sau khi qua vòng này.
