# Rà soát tiến trình Image Classification và research gaps

**Ngày rà soát:** 24/12/2026  
**Phạm vi:** Từ xử lý ảnh số ban đầu đến supervised image classification, CNN, Vision Transformers và vision foundation models; sau đó xác định gap ứng viên.  
**Trạng thái:** Bản rà soát sơ bộ dựa trên nguồn gốc/trang paper và toàn văn truy cập được. Chưa phải systematic review, chưa kết luận novelty.

## 1. Câu hỏi trung tâm

Máy tính ban đầu xử lý ảnh số để làm gì? Khi nào bài toán chuyển từ cải thiện/đo ảnh sang nhận dạng và phân loại? Những thuật toán nào dùng ảnh và nhãn để gán lớp? Vì sao CNN cải thiện pipeline đặc trưng thủ công? Các model và cách huấn luyện sau CNN đang giải quyết hạn chế nào, và hạn chế nào vẫn còn trong điều kiện triển khai thực tế?

Không nên gọi mọi kỹ thuật xử lý ảnh là image classification. Cần phân biệt:

- **Image processing:** biến đổi, khử nhiễu, tăng cường, khôi phục hoặc nén ảnh.
- **Image analysis / recognition:** trích xuất thông tin, phát hiện cấu trúc/đối tượng hoặc nhận dạng.
- **Image classification:** gán một hay nhiều nhãn lớp cho ảnh, thường bằng cách học từ các ảnh đã gán nhãn.
- **Object recognition/detection:** nhận dạng đối tượng cụ thể; detection còn xác định vị trí. Đây là các bài toán liên quan nhưng không đồng nhất với classification.

## 2. Bản đồ phát triển cần viết trong literature review

| Giai đoạn | Bài toán và dữ liệu | Họ phương pháp | Câu hỏi cần trả lời |
|---|---|---|---|
| Ảnh số và xử lý ảnh ban đầu (1950s–1970s) | Ảnh được số hóa thành điểm ảnh; cải thiện chất lượng, hiệu chỉnh, xử lý ảnh vệ tinh/y tế/chữ | Sampling, quantization, lọc, enhancement, restoration, segmentation | Máy tính nhận đầu vào ảnh ra sao? Mục tiêu lúc đó là cải thiện ảnh hay hiểu nội dung? |
| Phân tích ảnh và pattern recognition | Chuyển từ pixel sang cấu trúc/đặc trưng để nhận dạng | Ngưỡng, cạnh, vùng, hình dạng, texture, histogram, template matching | Đặc trưng nào được thiết kế thủ công và bất biến với biến đổi nào? |
| Phân loại cổ điển có giám sát | Ảnh hoặc descriptor + nhãn lớp; cần tập train/test | k-NN, Bayes, logistic/regression, SVM; thường kết hợp HOG/SIFT/color/texture và đôi khi bag-of-visual-words | Descriptor được tạo thế nào; classifier học ranh giới lớp ra sao; lỗi đến từ feature hay classifier? |
| CNN ban đầu và LeNet (1980s–1990s) | Nhận dạng ký tự/chữ số với dữ liệu có nhãn | Convolution, weight sharing, subsampling/pooling, backpropagation | CNN học feature trực tiếp thế nào; inductive bias về không gian ảnh giảm số tham số và phụ thuộc vào feature thủ công ra sao? |
| Dữ liệu lớn + GPU + AlexNet (2012) | Phân loại tập ảnh lớn, nhiều lớp | CNN sâu, ReLU, dropout, augmentation, GPU training | Bước ngoặt đến từ kiến trúc đơn lẻ hay sự kết hợp dữ liệu, tính toán, huấn luyện và benchmark? |
| CNN sâu và hiệu quả hơn (2014–2020s) | Tăng độ sâu, chất lượng và khả năng chạy trên thiết bị | VGG, Inception, ResNet, DenseNet, MobileNet/EfficientNet | Skip connection, multi-scale và depthwise convolution xử lý nút thắt gì? Trade-off chính xác–chi phí thế nào? |
| Transformers và foundation models (2020s–hiện tại) | Pretrain quy mô lớn, chuyển giao và zero/few-shot | ViT, CLIP, DINOv2 và các vision-language / self-supervised backbones | Cần bao nhiêu data/compute; khi nào vượt CNN; biểu diễn có chuyển giao tốt qua domain/tác vụ không? |
| Đánh giá triển khai hiện tại | Ảnh ngoài phân phối, ít nhãn, điều kiện ảnh thay đổi, phần cứng giới hạn | OOD evaluation, calibration, adaptation, PEFT/compression, data-centric methods | Accuracy trên test IID có đủ không; model có biết lúc dự đoán không đáng tin; benchmark có còn là OOD với web-scale pretraining? |

**Lưu ý lịch sử:** Không nên kể như thể classification chỉ xuất hiện sau khi có CNN. Nhận dạng mẫu/đối tượng và phân loại cổ điển đã có trước deep CNN; CNN là một thay đổi lớn về cách biểu diễn và học feature, còn ImageNet/AlexNet đánh dấu một bước ngoặt về quy mô và hiệu quả thực nghiệm.

## 3. Nguồn nền đã truy cập

### Lịch sử xử lý ảnh và feature thủ công

1. **NIST: “Experiments with Processing Pictorial Information with a Digital Computer” (1960).** NIST mô tả đây là công trình khởi đầu lĩnh vực digital image processing. Dùng làm mốc nguồn gốc, rồi đọc bản PDF và kiểm tra nội dung/citation gốc trước khi trích dẫn trong báo cáo.  
   [NIST record](https://www.nist.gov/publications/experiments-processing-pictorial-information-digital-computer)

2. **From Image Analysis to Computer Vision: An Annotated Bibliography, 1955–1979.** Tổng quan chuyên ngành cho thấy các ứng dụng ban đầu gồm text, photomicrographs, nuclear tracks và aerial photographs; đến thập niên 1960 mới hình thành các thuật toán/paradigm tổng quát hơn.  
   [ScienceDirect record](https://www.sciencedirect.com/science/article/abs/pii/S1077314201909531)

3. **David Lowe, “Distinctive Image Features from Scale-Invariant Keypoints” (IJCV, 2004).** Paper gốc về SIFT: trích keypoint/descriptor bất biến một phần với scale, rotation, illumination và viewpoint; recognition pipeline dùng nearest-neighbor matching, Hough transform và kiểm chứng hình học. Đây là ví dụ tốt về feature thủ công + matching, nhưng là object recognition/matching chứ không nên gắn nhãn tất cả là classification.  
   [PDF toàn văn](https://www-inst.eecs.berkeley.edu/~ee225b/sp14/readings/sift-lowe.pdf) · [DOI](https://doi.org/10.1023/B:VISI.0000029664.99615.94)

4. **Morra & Lamberti, “Benchmarking unsupervised near-duplicate image detection” (arXiv:1907.02821).** Paper so sánh descriptor cho near-duplicate detection, mô tả feature thủ công và CNN descriptors, đồng thời nhấn mạnh benchmark cần specificity rất cao và negative examples đủ lớn. Đây là matching/near-duplicate detection, không phải survey image retrieval hay multi-class classification.  
   [arXiv full text](https://arxiv.org/html/1907.02821) · [Journal DOI](https://doi.org/10.1016/j.eswa.2019.05.002)

### CNN và các mốc mô hình

5. **LeCun et al., “Gradient-Based Learning Applied to Document Recognition” (Proceedings of the IEEE, 1998).** Nguồn gốc dễ truy cập để đọc LeNet-5, convolution/subsampling, backpropagation, nhận dạng ký tự và so sánh với hệ thống dựa nhiều vào heuristics/segmentation.  
   [PDF](https://gwern.net/doc/ai/nn/cnn/1998-lecun.pdf) · [DOI](https://doi.org/10.1109/5.726791)

6. **Krizhevsky, Sutskever & Hinton, “ImageNet Classification with Deep Convolutional Neural Networks” (NeurIPS 2012).** Paper gốc mô tả CNN sâu trên ImageNet quy mô lớn; bản paper nêu vai trò dữ liệu được gán nhãn nhiều và GPU để huấn luyện mạng đủ lớn.  
   [NeurIPS paper page](https://papers.nips.cc/paper/2012/hash/c399862d3b9d6b76c8436e924a68c45b-Abstract.html) · [PDF](https://www.cs.cmu.edu/~jeanoh/16-785/papers/krizhevsky-nips2012-alexnet.pdf)

7. **“An Image Is Worth 16x16 Words: Transformers for Image Recognition at Scale” (ICLR 2021).** Paper gốc cho thấy Transformer xử lý ảnh như chuỗi patch có thể cạnh tranh với CNN khi pretrained trên lượng dữ liệu lớn; đây là điều kiện quan trọng, không nên tóm thành “ViT luôn tốt hơn CNN”.  
   [arXiv](https://arxiv.org/abs/2010.11929) · [OpenReview/PDF](https://openreview.net/pdf/a4aa24aed16fcb6f23d1067f1a5ecf47d7115f63.pdf)

8. **DINOv2 (2023).** Nguồn primary về self-supervised vision features quy mô lớn, có thể tái dùng trên nhiều tác vụ/domain. Dùng để đại diện cho hướng foundation representation, không phải bằng chứng rằng mọi classification task đã được giải.  
   [arXiv:2304.07193](https://arxiv.org/abs/2304.07193)

### Bằng chứng về giới hạn và hướng hiện nay

9. **A Survey on Evaluation of Out-of-Distribution Generalization (arXiv:2403.01874, 2024).** Survey phân loại OOD evaluation thành performance testing, performance prediction và intrinsic property characterization; nhấn mạnh ngoài việc biết model tốt/kém còn cần biết model hoạt động tốt/kém ở loại shift hoặc vùng input nào.  
   [arXiv page và PDF/HTML](https://arxiv.org/abs/2403.01874)  
   **Trạng thái:** arXiv preprint theo trang arXiv; chưa xác nhận venue peer-reviewed trong lượt rà này.

10. **Where are we with calibration under dataset shift in image classification? (TMLR, 2025; arXiv:2507.07780).** Đánh giá 8 tác vụ classification qua nhiều domain; báo cáo calibration khi shift có trade-off với calibration IID, và một số phương pháp mới không cải thiện rõ so với hậu xử lý đơn giản. Bài có journal reference TMLR trên arXiv.  
   [arXiv:2507.07780](https://arxiv.org/abs/2507.07780) · [TMLR record](https://openreview.net/forum?id=KXlDoJb6ms)  
   **Trạng thái:** peer-reviewed, TMLR 10/2025 theo trang arXiv.

11. **LAION-C: An Out-of-Distribution Benchmark for Web-Scale Vision Models (ICML 2025 camera-ready; arXiv:2506.16950).** Paper lập luận ImageNet-C có thể không còn OOD với model train trên web-scale data do các corruption quen thuộc đã có trong pretraining; đề xuất sáu distortion mới. Điều này cho thấy “benchmark OOD cũ” là vấn đề được nghiên cứu trực tiếp, không thể dùng nó như gap chưa ai chạm tới.  
   [arXiv:2506.16950](https://arxiv.org/abs/2506.16950) · [ICML 2025 proceedings](https://proceedings.mlr.press/v267/li25x.html)  
   **Trạng thái:** ICML 2025 camera-ready theo arXiv record.

12. **Vision Transformers on the Edge: A Comprehensive Survey (accepted in Neurocomputing; arXiv:2503.02891).** Tổng hợp compression, acceleration, accuracy/efficiency/hardware trade-offs; chính survey nói còn thiếu review hệ thống tại thời điểm viết. Vì survey đã xuất bản, không thể lấy câu “thiếu một comprehensive review” làm gap mới hiện tại. Có thể truy các trade-off cụ thể mà survey để mở.  
   [arXiv:2503.02891](https://arxiv.org/abs/2503.02891) · [DOI](https://doi.org/10.1016/j.neucom.2025.130417)  
   **Trạng thái:** accepted in Neurocomputing theo arXiv.

13. **Medium, “The History of Convolutional Neural Networks for Image Classification (1989–Today)” (2024).** Bài có timeline dễ đọc từ LeNet, AlexNet, ResNet đến ViT/ConvNeXt; dùng để định hướng thuật ngữ và lần theo bibliography. Không dùng Medium làm nguồn xác nhận lịch sử, số liệu, hoặc novelty nếu chưa truy đến paper gốc.  
   [Medium article](https://medium.com/data-science/the-history-of-convolutional-neural-networks-for-image-classification-1989-today-5ea8a5c5fe20)

## 4. Gap ứng viên rút ra từ lượt rà đầu

Các mục dưới đây là **hypotheses to investigate**, không phải kết luận “chưa ai làm”.

### G1 — Calibration trên benchmark OOD mới của web-scale models (ứng viên sau khi đọc sâu)

- **Đã biết:** TMLR 2025 làm nghiên cứu rộng về calibration dưới real-world shifts, với tám classification tasks, nhiều domain, sáu kiến trúc từ ResNet/MobileNet đến ViT/ConvNeXt và model fine-tuned từ foundation models. Họ đánh giá ECE/Brier, post-hoc calibration, training losses và ensembles. Vì vậy câu hỏi chung “CNN hay ViT được calibration tốt hơn khi shift?” đã quá rộng và phần lớn đã được khảo sát.
- **Phần chưa thấy hai paper này ghép lại:** LAION-C (ICML 2025) đánh giá 58 model dưới sáu distortion mới, nhưng trọng tâm là accuracy/robustness và human comparison; paper calibration không đánh giá LAION-C. Đây là khe giao giữa hai protocol, chưa chứng minh chưa có paper khác.
- **Câu hỏi hẹp:** *Khi calibrator chỉ fit trên ID validation data, calibration error và selective prediction/abstention của CNN, ViT và web-pretrained vision models thay đổi thế nào qua các mức severity của LAION-C? Việc thêm một lượng nhỏ semantic-OOD calibration data có còn cải thiện reliability, và trade-off với ID calibration ra sao?*
- **Thiết kế tối thiểu cần kiểm tra:** cùng model/checkpoints và ngân sách ID samples; tách ID ECE/Brier, shifted ECE/Brier và accuracy theo distortion/severity; so temperature scaling với baseline shift-aware; paired bootstrap/seed controls; không tune trên LAION-C test.
- **Rủi ro novelty:** trước khi giữ câu hỏi này phải truy citation 2025–2026 về calibration trên ImageNet-C/LAION-C/OOD synthetic shifts. Nếu đã có benchmark calibration trên LAION-C, chuyển sang failure localization, calibration sample budget hoặc model-family interactions.

### G2 — Benchmark OOD cho model vision web-scale và vấn đề contamination/exposure

- **Đã biết:** LAION-C (ICML 2025) chỉ rõ benchmark ImageNet-era có thể trở nên kém OOD với web-scale pretraining, và đề xuất corruption mới.
- **Câu hỏi có thể còn mở:** cách phân biệt robustness/generalization thật với exposure/contamination khi pretraining data không minh bạch hoặc không thể kiểm tra trùng lặp.
- **Hướng test:** so sánh model có provenance/pretraining-data minh bạch với web-scale model trên benchmark mới và cũ; kiểm tra overlap/exposure nếu dataset license và metadata cho phép.
- **Rủi ro:** rất khó chứng minh dữ liệu huấn luyện của proprietary foundation model; tránh kết luận contamination nếu không có access vào training data.

### G3 — Tối ưu ViT/CNN dưới giới hạn triển khai có đo trực tiếp

- **Đã biết:** survey 2025 đã tổng hợp compression/acceleration cho ViT; vì vậy “nén ViT để chạy edge” nói chung đã là hướng nghiên cứu.
- **Gap hẹp tiềm năng:** trade-off thực đo trên một thiết bị/budget cụ thể giữa accuracy, calibration/robustness khi shift, latency, peak memory và energy — đặc biệt khi compression tác động khác nhau lên reliability.
- **Câu hỏi hẹp:** *Ở một hardware target và workload cố định, kỹ thuật compression/PEFT nào duy trì tốt nhất đồng thời accuracy và calibration dưới một shift xác định trên cùng budget inference?*
- **Rủi ro:** dễ biến thành benchmark engineering thay vì contribution nghiên cứu. Phải có cơ chế/giả thuyết vì sao compression đổi reliability, không chỉ chạy nhiều model.

### G4 — Foundation features cho ít dữ liệu/shift theo domain

- **Đã biết:** DINOv2/foundation representations và few-shot classification là các mảng lớn. “Phân loại ảnh ít dữ liệu” chung chung không phải gap.
- **Câu hỏi hẹp có thể điều tra:** trong một domain được chốt, khi ít nhãn và domain shift cùng xảy ra, frozen features + linear head có giữ calibration/robustness tốt hơn fine-tuning/PEFT không, dưới cùng ngân sách annotation và compute?
- **Rủi ro:** novelty phụ thuộc mạnh vào domain/dataset và cách định nghĩa shift; cần survey/papers gốc cụ thể trước khi chốt.

### Ưu tiên sau khi đọc toàn văn

**Ưu tiên kiểm tra khe giao giữa calibration và LAION-C trước**, vì hai bài đo hai mặt khác nhau: một bài nghiên cứu confidence reliability dưới nhiều domain shift; một bài kiểm tra accuracy/robustness của web-scale models trên distortion mới. Chưa gọi đây là novelty cho tới khi citation chasing xác nhận. G2/G3/G4 vẫn là nhánh phụ; G2 về benchmark contamination khó kiểm chứng nếu thiếu provenance dữ liệu huấn luyện.

## 5. Điều đã xác nhận và điều chưa xác nhận

- **[A — Đã đọc trang paper/source]:** metadata, abstract, full-text links và một số nội dung của các nguồn ở mục 3.
- **[B — Venue trên record]:** TMLR 2025, ICML 2025 và accepted Neurocomputing được ghi trực tiếp trên arXiv record/proceedings.
- **[C — Suy luận]:** G1–G4 là gap ứng viên được suy ra từ giới hạn/đánh đổi mà các paper mô tả. Chưa xác minh novelty qua systematic citation chasing.
- **Chưa làm:** đọc toàn văn tất cả paper/appendix; truy references và cited-by đầy đủ; xác minh các preprint chưa peer-review; tìm paper công bố sau các nguồn trên đến hết 24/12/2026; chạy lại thí nghiệm.
- **Connector hạn chế:** CoChat scholarly search hiện trả UNAUTHORIZED và yêu cầu reauthentication. Vì vậy, lượt này dựa vào arXiv, trang conference/journal và nguồn paper truy cập công khai, không khẳng định đã đối chiếu đầy đủ Google Scholar/CoChat.
- **Medium:** đã mở bài lịch sử bạn từng gửi; chỉ xếp vào tài liệu định hướng, không tính là paper peer-reviewed.

## 6. Truy cứu tiếp theo — thứ tự đề xuất

1. Đọc full text + appendix của arXiv:2507.07780; trích bảng benchmark, shift types, model families, calibration metrics, limitations và code/data.
2. Đọc full text của arXiv:2506.16950; xác định chính xác benchmark cũ/new, distortion taxonomy, model list, evaluation protocol và threat-to-validity.
3. Lập citation trail từ hai paper trên: paper họ cite để định nghĩa calibration/OOD, papers 2025–2026 tiếp nối/challenge kết quả, và bài cùng dataset nhưng khác setting.
4. Tạo literature matrix gồm: **paper/venue/year | question | image data + label budget | shift type | model | method | metric | result | stated limitation | independent evidence | gap implication**.
5. Chỉ giữ một gap nếu có: (a) ít nhất hai nguồn độc lập cùng chỉ ra giới hạn; (b) công trình gần nhất chưa giải quyết trong cùng setting; (c) dataset/code/compute đủ để kiểm tra; (d) metric đo đúng claim.
6. Sau khi chọn gap mới thiết kế thí nghiệm. Giữ dataset split độc lập, không tune trên test shift, và báo cáo cả accuracy, calibration, uncertainty/coverage cùng chi phí nếu đó là claim nghiên cứu.

## 7. Truy vấn tìm kiếm đã dùng / cần tiếp tục

- “image classification” hand-crafted features SIFT HOG SVM survey
- “image classification” CNN AlexNet ResNet Vision Transformer survey
- “image classification” distribution shift robustness calibration evaluation
- “image classification foundation model” OOD robustness benchmark 2025
- “calibration under dataset shift” image classification
- “LAION-C” web-scale vision models OOD
- site:arxiv.org image classification few-shot domain shift foundation models
- Citation chasing: arXiv:2507.07780, arXiv:2506.16950, arXiv:2403.01874, arXiv:2503.02891



## 8. Ghi chú sau khi đọc toàn văn các nguồn đã liệt kê

### NIST 1960 — paper toàn văn, 9 trang
Đọc bản PDF tải từ NIST. SEAC đọc ảnh bằng scanner và trong trường hợp mô tả nhị phân hóa ảnh thành 176×176 điểm ảnh (30.976 bits); bài có routine hiển thị halftone, thao tác ảnh và đếm blob, đồng thời nêu ứng dụng pattern recognition. Tác giả thảo luận các bài toán còn mở về scanner, lưu trữ và biểu diễn ý nghĩa. Mô tả đây là công trình xử lý ảnh số/pattern recognition ban đầu, không gọi là hệ thống supervised image classification hiện đại. [NIST record/PDF](https://www.nist.gov/publications/experiments-processing-pictorial-information-digital-computer)

### Annotated bibliography 1955–1979 — chỉ record/abstract đọc được
Publisher page không mở được toàn văn. Abstract hỗ trợ mốc rằng ứng dụng ban đầu gồm text, photomicrographs, nuclear particle tracks và aerial photos; không đủ để trích chi tiết thuật toán từng bài. Cần lấy bản thư viện/author copy nếu cần viết sâu. [Publisher record](https://www.sciencedirect.com/science/article/abs/pii/S1077314201909531)

### SIFT — paper toàn văn, 28 trang
Đọc PDF Lowe 2004. SIFT là descriptor/matching pipeline cho object/scene recognition: Difference-of-Gaussian scale-space extrema, localization, orientation assignment, gradient descriptor; nearest-neighbor matching, sau đó Hough transform và geometric verification. Paper dùng 32 ảnh đa dạng với biến đổi tổng hợp để đo repeatability. Đây không phải bộ phân loại ảnh nhiều lớp. Tác giả nêu trade-off giữa sampling efficiency/completeness và hướng kết hợp nhiều feature types. [Author PDF](https://www.cs.ubc.ca/~lowe/papers/ijcv04.pdf)

### arXiv:1907.02821 — toàn văn đọc; nguồn đã gắn sai nhãn ở bản trước
Đây là “Benchmarking unsupervised near-duplicate image detection”, không phải survey image retrieval. Paper so sánh descriptors cho near-duplicate detection và biến bài toán thành binary classification duplicate/non-duplicate. Specificity cần cực cao và benchmark cần đủ negative examples; setting này khác multi-class image classification. Mục nguồn đã được sửa. [arXiv full text](https://arxiv.org/html/1907.02821)

### LeCun et al. 1998 — paper toàn văn, 47 trang
Paper đặt CNN trong bối cảnh pattern recognition và OCR/document recognition, so sánh nhiều phương pháp trên handwritten digit task. Lập luận chính: feature extractor thủ công là nút thắt vì độ chính xác phụ thuộc người thiết kế và phải làm lại theo bài toán; CNN có prior cho biến thiên hình dạng 2D và học feature từ pixel, giảm preprocessing thủ công. Tuy vậy, hệ thống đọc tài liệu thực tế vẫn gồm field extraction, segmentation, recognition và language model; Graph Transformer Networks cho phép tối ưu các module chung. CNN không xóa toàn pipeline và không bắt đầu bài toán classification. [Full PDF](https://gwern.net/doc/ai/nn/cnn/1998-lecun.pdf) · [DOI](https://doi.org/10.1109/5.726791)

### AlexNet — paper toàn văn, NeurIPS 2012
Paper dùng 1,2 triệu ảnh, 1.000 lớp trong ILSVRC-2010; mạng có 5 convolution + 3 fully connected layers, khoảng 60M parameters. CNN dùng locality và stationarity của thống kê ảnh, giảm kết nối/tham số so với fully connected networks. Kết quả 2012 đến từ dữ liệu nhãn lớn, GPU/convolution optimization, ReLU, dropout và augmentation; top-5 error 15,3% so với 26,2% của vị trí thứ hai. Paper ghi train khoảng 5–6 ngày trên hai GTX 580. Bước ngoặt là scale/performance, không phải CNN mới được phát minh năm 2012. [NeurIPS full PDF](https://proceedings.neurips.cc/paper_files/paper/2012/file/c399862d3b9d6b76c8436e924a68c45b-Paper.pdf)

### Vision Transformer — paper và appendices đọc toàn văn
ViT chia ảnh thành patches rồi xử lý chuỗi embedding bằng Transformer. Trên dataset vừa như ImageNet, nếu thiếu regularization/dữ liệu lớn thì ViT kém ResNet cùng cỡ; paper giải thích CNN có locality và translation equivariance còn ViT ít inductive bias ảnh hơn. Kết quả mạnh xuất hiện sau pretraining trên 14M–300M ảnh rồi fine-tune. Không viết “ViT luôn hơn CNN” hay “ViT không cần data lớn”. [arXiv full paper](https://arxiv.org/html/2010.11929)

### DINOv2 — paper và appendices đọc toàn văn
DINOv2 học representation tự giám sát từ dữ liệu lớn đã curate; nhóm huấn luyện ViT 1B parameter rồi distill ra model nhỏ hơn. Paper có pipeline curation/dedup, engineering huấn luyện, classification, instance recognition, dense tasks, fairness/bias và environmental impact. “Không supervision” nghĩa pretraining không dùng nhãn downstream; nó vẫn cần data lớn, curation và compute. [arXiv full paper](https://arxiv.org/html/2304.07193)

### OOD evaluation survey — full HTML đọc
Survey rộng về OOD evaluation, không riêng image classification. Phân loại performance testing, performance prediction và intrinsic property characterization (robustness, stability, invariance, flatness); có bàn pretrained models. Future directions gồm đánh giá “where” model hoạt động thay vì chỉ “whether”, đánh giá training data, và tách cải thiện OOD thật với cải thiện ID chung. Vì survey đã nêu nhiều gap tổng quát, đề tài phải thu hẹp domain/shift/model/decision metric. [arXiv full paper](https://arxiv.org/html/2403.01874)

### Calibration under dataset shift — full HTML và appendix đọc
Paper dùng 8 tasks/datasets: Living17, Entity30, CameLyon, CXR, RETINA, EMBED, iCam, DomainNet; gồm population/geographic, scanner, prevalence, staining và modality shifts. So sánh ResNet18/50, EfficientNet, MobileNet, ViT-Base, ConvNeXt-tiny và model fine-tuned từ foundation models; metrics gồm ECE và Brier score. Kết quả gồm: entropy regularization + label smoothing cho raw calibration tốt; semantic-OOD exposure giúp shifted calibration ở calibrator đơn; trong ensembles exposure có thể làm calibration kém đi; calibration trước ensemble giúp shifted calibration nhưng có thể giảm ID calibration; foundation fine-tuning nhìn chung tốt hơn. Paper là benchmark study/guideline, không phải một universal algorithm. Vì nó đã bao phủ rộng, câu hỏi chung về calibration under shift không còn gap đủ hẹp. [arXiv full paper/appendix](https://arxiv.org/html/2507.07780) · [TMLR record](https://openreview.net/forum?id=KXlDoJb6ms)

### LAION-C — methods, results và datasheet đọc toàn văn
Paper lấy 4.368 ảnh từ ImageNet validation, gom thành 16 superclasses; 6 synthetic distortions × 5 severities tạo 131.040 ảnh. Đánh giá 58 vision models và một phần MLLMs; nghiên cứu psychophysics có 11.400 trials. LAION-C hướng đến corruption mới vì blur/noise thông thường có thể đã xuất hiện trong web-scale pretraining. Hạn chế do datasheet nêu: subset ImageNet validation, coarse superclasses để phù hợp human evaluation, không đại diện toàn ImageNet fine-grained classes. Bài đo classification accuracy và human-model error consistency, không phải calibration. Synthetic corruption không đại diện đầy đủ real-world natural shift. [arXiv full paper](https://arxiv.org/html/2506.16950) · [ICML 2025 proceedings](https://proceedings.mlr.press/v267/li25x.html)

### ViT on the Edge survey — full HTML đọc
Survey phân loại pruning, knowledge distillation, quantization, software tools, latency/power/energy/resource metrics và hardware acceleration. Future directions gồm SW-HW co-design, NAS cho compression, sparsity/mixed precision accelerators, automated edge-aware compression, benchmark, real-world case studies, model-to-edge integration và robustness across modalities. Do đó “nén ViT để chạy edge” nói chung không đủ mới. Trade-off cụ thể cần đối chiếu paper sau survey và đo trên hardware thật nếu claim liên quan runtime/energy. [arXiv full paper](https://arxiv.org/html/2503.02891) · [Neurocomputing DOI](https://doi.org/10.1016/j.neucom.2025.130417)

### Medium 2024 — toàn trang đọc, nguồn phụ
Bài Medium là visual tour CNN architecture, hữu ích cho timeline và lần theo reference. Câu mở đầu cho rằng trước CNN, chuẩn là flatten pixel qua feed-forward network đơn giản hóa lịch sử vì feature engineering + classifiers cổ điển cũng là một nhánh quan trọng. Mốc 1989 nên mô tả là một CNN sớm của LeCun; LeNet-5/document recognition được trình bày rộng trong paper 1998. Medium không làm evidence cho lịch sử hoặc novelty nếu chưa truy paper gốc. [Medium article](https://medium.com/data-science/the-history-of-convolutional-neural-networks-for-image-classification-1989-today-5ea8a5c5fe20)

## 9. Trạng thái sau khi đọc toàn bộ nguồn đã liệt kê

- **Đã đọc toàn văn:** NIST 1960; Lowe SIFT 2004; LeCun 1998; AlexNet 2012; ViT 2021; DINOv2; OOD evaluation survey; calibration under shift + appendix; LAION-C + datasheet; ViT-edge survey; arXiv:1907.02821; Medium article.
- **Chỉ record/abstract:** annotated bibliography 1955–1979 từ ScienceDirect; không rút kết luận thuật toán chi tiết từ nguồn này.
- **Correction:** arXiv:1907.02821 đã bị ghi nhầm là survey image retrieval trong bản đầu; đã sửa thành paper near-duplicate detection.
- **Gap status:** calibration dưới shift nói chung đã được TMLR 2025 khảo sát sâu. Khe calibration trên LAION-C mới là hypothesis sau khi so hai protocol, cần citation chase 2025–2026 trước khi giữ.
- **Chưa xong:** systematic citation chasing đến 24/12/2026; xác minh venue cho mọi preprint; lấy full text bibliography 1955–1979; kiểm tra code/data và tái lập. CoChat scholarly connector cần reauthentication nên chưa dùng được.


## 10. Timeline đọc paper toàn văn, chọn lọc 1979–2026

Đây là **reading set đại diện**, không phải danh mục mọi paper trong giai đoạn. Mốc năm là năm công bố paper/phiên bản nghiên cứu được trích, không phải năm phát minh duy nhất. Với nguồn arXiv, link cho phép đọc paper nhưng **không tự động cấp quyền tái phân phối**; kiểm tra tab “license”/copyright của từng bản trước khi sao chép. Các bản PDF trên site tác giả hoặc mirror là bản truy cập để nghiên cứu, không mặc định là public domain.

| Năm | Nguồn / paper | Vì sao nằm trong tuyến đọc | Toàn văn / venue |
|---|---|---|---|
| 1979–1980 | Fukushima, *Neocognitron: A self-organizing neural network model for a mechanism of pattern recognition unaffected by shift in position* | Tác giả ghi preliminary reports năm 1979; paper journal đầy đủ năm 1980. Mạng phân cấp tự tổ chức, học không giám sát, nhận dạng hình dạng tương đối bất biến theo vị trí. Đây là tiền thân quan trọng về receptive fields/hierarchy, nhưng không phải supervised CNN hiện đại. | [PDF](https://www.cs.princeton.edu/courses/archive/spring08/cos598B/Readings/Fukushima1980.pdf) · [DOI](https://doi.org/10.1007/BF00344251) · *Biological Cybernetics* (1980). PDF có dòng © Springer-Verlag 1980. |
| 1982 | Fukushima & Miyake, *Neocognitron: A new algorithm for pattern recognition tolerant of deformations and shifts in position* | Mô tả thuật toán Neocognitron và cơ chế chịu dịch chuyển/biến dạng; nối mô hình 1980 với các thử nghiệm nhận dạng. | [Author-hosted PDF](https://www.cs.cmu.edu/~bhiksha/courses/deeplearning/Fall.2016/pdfs/Fukushima_Miyake.pdf) · [journal page](https://www.sciencedirect.com/science/article/pii/0031320382900243) |
| 1988 | Fukushima, *Neocognitron: A Hierarchical Neural Network Capable of Visual Pattern Recognition* | Mở rộng chi tiết hệ phân cấp và trình diễn nhận dạng chữ số; nên đọc để hiểu feature-like responses được xây theo tầng trước khi backprop CNN thành công hơn. | [Full-text copy](https://vision.stanford.edu/teaching/cs131_fall1415/lectures/Fukushima1988.pdf) · *Neural Networks* (1988) |
| 1989 | LeCun et al., *Backpropagation Applied to Handwritten Zip Code Recognition* | Một mốc sớm của CNN được huấn luyện từ ảnh chữ số để phân lớp; học cả phép biến đổi từ pixel ảnh chuẩn hóa đến kết quả cuối, thay vì chỉ nhận vector feature thủ công. Không nên gộp paper này với LeNet-5 1998. | [Full PDF](https://henriquetmaia.github.io/pdf/papers/lecun1989.pdf) · *Neural Computation* 1(4), 541–551 |
| 1998 | LeCun et al., *Gradient-Based Learning Applied to Document Recognition* | Hệ thống LeNet-5, convolution/subsampling và gradient learning trong OCR; giải thích cả vai trò CNN lẫn các khâu ngoài classifier trong pipeline đọc tài liệu. | [Full PDF](https://gwern.net/doc/ai/nn/cnn/1998-lecun.pdf) · [DOI](https://doi.org/10.1109/5.726791) |
| 2003 | Fergus, Perona & Zisserman, *Object Class Recognition by Unsupervised Scale-Invariant Learning* | Nhánh trước CNN thống trị: mô hình generative các parts/constellation, scale-space và Bayesian/EM recognition cho lớp đối tượng trong ảnh lộn xộn. | [Full PDF](https://www.robots.ox.ac.uk/~vgg/publications/2003/Fergus03/fergus03.pdf) · *CVPR 2003* |
| 2004 | Csurka et al., *Visual Categorization with Bags of Keypoints* | Một pipeline classification cổ điển cụ thể: local descriptors → visual vocabulary quantization → bag-of-visual-words → Naïve Bayes/SVM. Hữu ích để đối chiếu feature engineering với CNN học biểu diễn. | [Full PDF](https://www.ece.uvic.ca/~aalbu/computer%20vision%202009/Csurka%202004%20bag%20of%20keypoints.pdf) |
| 2004 | Lowe, *Distinctive Image Features from Scale-Invariant Keypoints* | SIFT mô tả feature/matching mạnh nhưng mục tiêu chính là matching/nhận dạng đối tượng, không phải multi-class classifier. | [Author PDF](https://www.cs.ubc.ca/~lowe/papers/ijcv04.pdf) · [DOI](https://doi.org/10.1023/B:VISI.0000029664.99615.94) |
| 2005 | Dalal & Triggs, *Histograms of Oriented Gradients for Human Detection* | HOG + linear SVM là ví dụ feature thủ công được benchmark mạnh trong human detection; ghi rõ detection để không nhầm sang classification tổng quát. | [Full PDF](https://sites.cc.gatech.edu/computing/classes/AY2016/cs4476_fall/proj5/papers/dalal_triggs_cvpr_2005.pdf) · *CVPR 2005* |
| 2009 | Deng et al., *ImageNet: A Large-Scale Hierarchical Image Database* | Dataset/ontology/benchmark mở rộng quy mô học có giám sát; cần đọc cùng model papers để thấy kết quả không chỉ do kiến trúc. | [Full PDF](https://vision.stanford.edu/documents/ImageNet_CVPR2009.pdf) · *CVPR 2009* |
| 2012 | Krizhevsky, Sutskever & Hinton, *ImageNet Classification with Deep Convolutional Neural Networks* | AlexNet kết hợp dữ liệu lớn, GPU, ReLU, dropout và augmentation; đánh dấu thắng lợi thực nghiệm quy mô lớn của CNN. | [NeurIPS full PDF](https://proceedings.neurips.cc/paper_files/paper/2012/file/c399862d3b9d6b76c8436e924a68c45b-Paper.pdf) |
| 2014 | Simonyan & Zisserman, *Very Deep Convolutional Networks for Large-Scale Image Recognition* | VGG khảo sát chiều sâu với kernel 3×3 và representation transfer; bản arXiv có full PDF/HTML. | [arXiv:1409.1556](https://arxiv.org/abs/1409.1556) · ICLR 2015 |
| 2014 | Szegedy et al., *Going Deeper with Convolutions* | Inception/GoogLeNet xử lý chiều rộng, multi-scale và ngân sách tính toán; đại diện hướng kiến trúc khác với chỉ tăng độ sâu. | [arXiv:1409.4842](https://arxiv.org/abs/1409.4842) · CVPR 2015 |
| 2015 | He et al., *Deep Residual Learning for Image Recognition* | Residual/skip connections giúp tối ưu mạng sâu; ResNet thắng ILSVRC 2015. | [arXiv:1512.03385](https://arxiv.org/abs/1512.03385) · CVPR 2016 |
| 2016 | Huang et al., *Densely Connected Convolutional Networks* | DenseNet nối feature giữa các tầng để khuyến khích reuse và truyền gradient; đối chiếu với residual connection. | [arXiv:1608.06993](https://arxiv.org/abs/1608.06993) · CVPR 2017 |
| 2017 | Howard et al., *MobileNets: Efficient Convolutional Neural Networks for Mobile Vision Applications* | Depthwise separable convolution và width/resolution multipliers biến efficiency thành mục tiêu thiết kế rõ ràng. | [arXiv:1704.04861](https://arxiv.org/abs/1704.04861) · CVPR 2017 |
| 2019 | Tan & Le, *EfficientNet: Rethinking Model Scaling for Convolutional Neural Networks* | Compound scaling cân bằng depth, width, resolution; mô hình hóa trade-off thay vì tăng riêng một chiều. | [arXiv:1905.11946](https://arxiv.org/abs/1905.11946) · ICML 2019 |
| 2020/2021 | Dosovitskiy et al., *An Image Is Worth 16x16 Words: Transformers for Image Recognition at Scale* | ViT xem ảnh là patch sequence; kết quả phụ thuộc pretraining data quy mô lớn, làm thay đổi cách so sánh inductive bias CNN/Transformer. | [arXiv:2010.11929](https://arxiv.org/abs/2010.11929) · ICLR 2021 |
| 2021 | Radford et al., *Learning Transferable Visual Models From Natural Language Supervision* | CLIP dùng cặp image-text quy mô lớn và contrastive learning để hỗ trợ zero-shot transfer; mở rộng classification từ fixed labels sang text prompts. | [arXiv:2103.00020](https://arxiv.org/abs/2103.00020) |
| 2022 | Liu et al., *A ConvNet for the 2020s* | ConvNeXt hiện đại hóa ResNet và cho thấy ConvNet vẫn cạnh tranh với Transformer; tránh câu chuyện tuyến tính “Transformer thay thế CNN”. | [arXiv:2201.03545](https://arxiv.org/abs/2201.03545) · CVPR 2022 |
| 2023 | Oquab et al., *DINOv2: Learning Robust Visual Features without Supervision* | Self-supervised ViT features, data curation và distillation ở quy mô lớn; đại diện hướng foundation representations. | [arXiv:2304.07193](https://arxiv.org/abs/2304.07193) |
| 2025 | Li et al., *LAION-C: An Out-of-Distribution Benchmark for Web-Scale Vision Models* | Benchmark corruption mới cho web-scale models, đặt câu hỏi benchmark cũ có còn OOD hay không; useful để hình thành câu hỏi reliability/robustness cụ thể. | [arXiv:2506.16950](https://arxiv.org/abs/2506.16950) · ICML 2025 |
| 2025 | *Where are we with calibration under dataset shift in image classification?* | Tổng hợp/thực nghiệm rộng calibration qua dataset shifts; khiến gap calibration chung chung không còn đủ mới. | [arXiv:2507.07780](https://arxiv.org/abs/2507.07780) · TMLR 2025 |

### Thứ tự đọc giúp dựng lập luận
1. **Mục tiêu máy tính với ảnh trước classification hiện đại:** NIST 1960 + annotated bibliography 1955–1979 (hiện chỉ đọc được abstract; cần thư viện để lấy toàn văn).
2. **Recognition trước CNN supervised:** Fukushima 1980 → 1982 → 1988.
3. **CNN học trực tiếp từ ảnh:** LeCun et al. 1989 → LeNet-5 1998.
4. **Hand-crafted feature + classifier:** Fergus 2003 → BoVW 2004; đọc SIFT/HOG để phân biệt recognition/detection với classification.
5. **Dữ liệu/benchmark và deep CNN:** ImageNet 2009 → AlexNet 2012 → VGG/Inception → ResNet/DenseNet → MobileNet/EfficientNet.
6. **Representation học quy mô lớn:** ViT → CLIP → ConvNeXt đối chứng → DINOv2.
7. **Đánh giá model hiện tại và tìm gap:** OOD survey + calibration under shift + LAION-C; sau đó citation chase 2025–2026.

**Khoảng trống timeline:** nguồn đọc được hiện chưa xác lập một paper đại diện có toàn văn cho từng năm 1979–2026. Đây là tuyến mốc chọn lọc theo thay đổi phương pháp và benchmark, không nên trình bày như lịch sử đầy đủ từng năm.

## 11. Toàn văn miễn phí và bản quyền là hai thuộc tính khác nhau

- **Open/readable full text:** có thể mở PDF/HTML hợp pháp tại nơi lưu trữ. Điều này không đồng nghĩa được upload bản PDF sang repo, phân phối lại, hoặc coi là public domain.
- **Open access:** mô tả quyền truy cập; giấy phép cụ thể (ví dụ CC BY) quyết định quyền reuse. Kiểm tra license trên trang paper/publisher, không suy từ chữ “arXiv”.
- **Author/institutional copy:** thuận tiện để đọc nhưng quyền phân phối lại phụ thuộc license/thoả thuận xuất bản.
- **Public domain / hết thời hạn bảo hộ:** phải xác định theo luật áp dụng, loại tác phẩm, tác giả/cơ quan, năm xuất bản, ngày mất và các điều kiện liên quan. Chỉ biết “paper năm 1979” không đủ để kết luận hết bản quyền.
- **Việt Nam:** Luật Sở hữu trí tuệ quy định thời hạn khác nhau theo loại tác phẩm; với tác phẩm có đồng tác giả, một số quyền tài sản kéo dài đến 50 năm sau khi đồng tác giả cuối cùng qua đời. Không dùng một phép tính năm xuất bản đơn giản để tự kết luận tác phẩm khoa học 1979 đã public domain. Tra luật hiện hành và metadata quyền của đúng bản trước khi phân phối.
- **Cách đưa vào repo an toàn cho tài liệu nghiên cứu này:** lưu citation, DOI/arXiv/venue link và ghi chú do nhóm tự viết; chỉ đính kèm full PDF khi license cho phép. Hiện tài liệu này liên kết tới nơi chứa paper, không mirror file paper.



### Bổ sung mốc 2026 (đã tìm đến ngày 24/12/2026; cần xác minh venue từng preprint)

| Năm | Paper | Tác dụng trong timeline | Toàn văn / trạng thái |
|---|---|---|---|
| 2026 | Prisadnikov et al., *Position: Vision Encoders should be Image Size Agnostic and Task Driven* (SOVA) | ICML 2026 proof-of-concept về sequential observation/visual attention: compute phụ thuộc tác vụ, không tăng tuyến tính theo kích thước ảnh. Đại diện xu hướng active vision/adaptive compute, không chỉ scaling backbone. | [PMLR 306 paper](https://proceedings.mlr.press/v306/prisadnikov26a.html) · peer-reviewed ICML 2026 |
| 2026 | *Margin and Consistency Supervision for Calibrated and Robust Vision Models* (MaCS) | arXiv preprint đề xuất regularization đồng thời margin và local consistency, báo cáo calibration/robustness trên benchmark ảnh; cho thấy hướng calibration + robustness vẫn đang được phát triển bằng phương pháp huấn luyện. Không xem kết quả preprint là kết luận độc lập đã xác nhận. | [arXiv:2603.05812](https://arxiv.org/abs/2603.05812) · arXiv preprint; venue chưa xác minh |
| 2026 | *MVC-Bench: Benchmarking Calibration of Medical Vision-Language Models* | Benchmark calibration cho medical image classification/VLM, bao gồm modality/backbone/domain shifts, prompt/seed stability và hơn 1.638 thí nghiệm. Đây là bằng chứng mới rằng calibration benchmark dưới shift đã được mở rộng ít nhất sang setting y tế/VLM; vì vậy gap phải chỉ rõ benchmark/model/population khác. | [arXiv:2608.27004](https://arxiv.org/abs/2608.27004) · arXiv preprint; venue chưa xác minh |
| 2026 | Berreby et al., *CanViT: Toward Active-Vision Foundation Models* | Mở hướng active-vision foundation models; preprint báo cáo ImageNet-1k top-1 và segmentation với số glimpse/FLOPs hạn chế. Gắn với câu hỏi adaptive compute và representation, không chỉ classification accuracy tĩnh. | [arXiv:2603.22570](https://arxiv.org/abs/2603.22570) · arXiv preprint; venue/phiên bản cuối cần xác minh trên arXiv |

**Cập nhật ảnh hưởng lên gap:** Chưa tìm thấy trong lượt search này bằng chứng trực tiếp rằng MVC-Bench đã đánh giá LAION-C. Tuy nhiên, MVC-Bench làm giảm độ mới của câu hỏi rộng “calibration trên benchmark OOD cho vision models”. Giữ G1 chỉ như giả thuyết hẹp **web-scale/general vision models × LAION-C × ID-only vs shift-aware calibration**, và citation-chase arXiv/CVPR/ICML/NeurIPS/ECCV 2026 trước khi chốt. Cũng cần kiểm tra MaCS và các paper calibration 2026 xem đã có test LAION-C hay chưa.
