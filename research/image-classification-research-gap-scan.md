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

### G1 — Calibration/uncertainty khi classification gặp distribution shift

- **Đã biết:** calibration dưới shift được khảo sát trên nhiều tác vụ/domain; có đánh đổi giữa calibration IID và shifted; foundation-model fine-tuning cũng đã được xét trong paper 2025.
- **Vì sao còn đáng đào:** cần tách loại shift (corruption, natural/context, domain), backbone (CNN, ViT, VLM) và ngân sách dữ liệu hiệu chỉnh. Kết quả gộp có thể che việc phương pháp nào còn thất bại trong điều kiện nào.
- **Câu hỏi hẹp cần kiểm chứng:** *Với một nhóm shift xác định và cùng ngân sách calibration, phương pháp calibration nào giữ được reliability trên shifted data mà giảm ít nhất calibration trên in-distribution data, khi so CNN pretrained và ViT/foundation backbone?*
- **Rủi ro novelty:** arXiv:2507.07780 đã nghiên cứu nhiều phần của câu hỏi. Cần đọc full paper, bảng/appendix/dataset, rồi kiểm tra papers citing/cited-by mới chọn phần chưa bao phủ. Đừng dùng “thêm backbone khác” làm novelty nếu thiếu lý do khoa học.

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

### Ưu tiên sơ bộ

**Đào G1 trước, dùng G2 làm bối cảnh và G3/G4 làm hướng đối chiếu.** G1 có câu hỏi đo được và nguồn 2025 gần đây, nhưng bài TMLR đã bao phủ rộng; do đó phải đọc paper đầy đủ trước khi nói có gap. Chưa đủ cơ sở để chọn một gap cuối cùng.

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

