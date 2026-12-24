<!-- trustmebro -->
# Từ ảnh số đến phân loại ảnh hiện đại — Kế hoạch tìm câu hỏi nghiên cứu

**Bản nháp v2 · 24/12/2026 · Chờ duyệt từng phần.** Lịch theo mốc công việc. Chưa chọn đề tài, bộ dữ liệu hay mô hình thắng cuộc.

**Mục tiêu** là giải thích vì sao cách máy tính phân loại ảnh thay đổi theo thời gian, rồi chọn một hạn chế có giá trị thực tế, có bằng chứng và có cách kiểm tra. Kết quả hợp lệ có thể là chưa đủ căn cứ chọn đề tài.

## Bắt đầu ở đâu?

Hãy theo một ký tự viết tay qua ba hệ thống. Hệ thống thứ nhất biến hình ảnh thành các số. Hệ thống thứ hai dùng mẫu từng thấy để chấm điểm các nhãn. Hệ thống thứ ba học cả bộ lọc ảnh lẫn cách quyết định nhãn từ ví dụ. Với từng hệ thống, hỏi **máy nhận gì, con người thiết kế gì, máy học gì, máy trả gì và làm sao biết nó sai**.

| Mốc duyệt | Câu hỏi bạn cần quyết định | Sản phẩm để kiểm khi thực hiện | Trạng thái |
|---|---|---|---|
| D1 | Phạm vi nào đủ để kể lịch sử và so phương pháp công bằng? | Quy tắc chọn bài và ba phiếu đọc thử | Chờ duyệt |
| D2 | Đâu là bước chuyển từ xử lý pixel sang gán nhãn? | Lịch sử có dữ liệu, thuật toán và nguồn gốc từng mốc | Chờ duyệt |
| D3 | Vì sao CNN hữu ích, các hướng sau CNN thay đổi điều gì? | Bảng đối chứng và phần giải thích cơ chế | Chờ duyệt |
| D4 | Hạn chế nào còn tồn tại sau khi tìm cả nghiên cứu phản bác? | Hồ sơ ứng viên, bảng tiền lệ và lý do giữ hoặc loại | Chờ duyệt |
| D5 | Có đáng đầu tư thí nghiệm không? | Đề cương kiểm chứng hoặc kết luận tạm dừng | Chờ duyệt |

**Cách duyệt.** Duyệt một mã là đồng ý với phạm vi và tiêu chí của mã đó. Mỗi mốc sau cần bằng chứng từ mốc trước. Khi bàn giao, chỉ rõ tài liệu, kết luận được phép dùng, điều còn thiếu và quyết định tiếp theo. Phê duyệt đề cương và cho chạy thí nghiệm là hai quyết định riêng.

## 1. Những điểm đã sửa sau khi rà soát

| Vấn đề của [bản cũ](https://github.com/tducn110/nckh/blob/05f1a02b1799fb5653ed172cfbdfd1a9aeec8ec2/PLAN.md) | Ảnh hưởng | Quyết định trong bản nháp |
|---|---|---|
| Mục 0 và 5 dùng lịch, mã nguồn và vai trò từ bản phân công đã cũ | Không thể thực hiện độc lập khi thiếu tài liệu ngoài | Dùng câu hỏi, nguồn trực tiếp, đầu ra và điều kiện hoàn thành theo mốc |
| Mục 0 đẩy lịch sử xuống phụ lục, ví dụ mở đầu đã giả định có ảnh gắn nhãn | Bỏ qua việc hình thành dữ liệu và bài toán | Dành D2 cho nguồn gốc ảnh số, mẫu và nhãn. D3 giải thích thay đổi về phương pháp |
| Mục 3 chọn sẵn giảm mẫu và chiều, trong khi [bản khảo sát ban đầu](https://github.com/tducn110/nckh/blob/a81c73015fd75884f72b49f435fc22499dec99cf/research/image-classification-research-gap-scan.md) §4 ưu tiên hiệu chỉnh xác suất | Dễ chỉ tìm bài ủng hộ một kết luận có trước | Dùng cả hai làm từ khóa gợi ý. Chỉ xếp ưu tiên sau khi tìm tiền lệ và phản chứng ở D4 |
| Mục 2 có phiếu đọc nhưng thiếu nhật ký loại bài, kiểm phiên bản và quy tắc dừng | Khó kiểm tra vì sao một khoảng trống được giữ | Quy định quy trình chọn nguồn ở D1 và cách tìm lại ở D4 |

## 2. D1 — Xác định đối tượng và thử quy trình đọc

**Đề xuất phạm vi.** Phần lịch sử đi từ các thử nghiệm ảnh số sớm đến ngày tìm kiếm cuối cùng. Phần so sánh chính xét ảnh tĩnh với một nhãn đúng trong tập lớp đã xác định. Ví dụ một ảnh ký tự được gán nhãn “7”. Ảnh có hai loài chim mà đề bài yêu cầu liệt kê cả hai thuộc bài toán đa nhãn. Phát hiện vị trí, phân vùng, ghép ảnh và phân cụm chỉ dùng để giải thích bối cảnh khi liên quan trực tiếp.

Tách cách học trước của mô hình khỏi tác vụ đánh giá. Một mô hình học từ ảnh không nhãn hoặc từ cặp ảnh và văn bản vẫn có thể được đánh giá trên phân loại một nhãn. Ghi riêng trường hợp không dùng nhãn đích, huấn luyện bộ phân loại trên đặc trưng cố định và tinh chỉnh toàn mạng.

### Tìm và sàng lọc tài liệu

1. **Tìm rộng theo cơ chế.** Truy gốc lịch sử cả trước 1979. Với mỗi nhánh, rà 1979 đến ngày chạy truy vấn và kiểm riêng hai năm gần nhất để tìm cập nhật. Ưu tiên toàn văn arXiv. Đối chiếu bài xuất bản qua DOI, hội nghị, tạp chí hoặc kho tác giả. Nguồn lịch sử cần tra cả thư viện và kho cơ quan. Dùng Medium và survey để tìm thuật ngữ, sau đó truy bài gốc.
2. **Ghi lại từng lượt tìm.** Lưu ngày, nền tảng, câu truy vấn đúng như đã chạy, bộ lọc, cách sắp xếp, số kết quả thực sự xem, giới hạn truy cập và mã bài. Ghi cả lượt không có kết quả. Tách bài tìm bằng từ khóa với bài lần theo trích dẫn.
3. **Gộp phiên bản.** Đối chiếu DOI, arXiv ID, tác giả và tiêu đề. Gắn một mã cho một công trình, giữ ngày bản đầu và ngày xuất bản riêng. Khi số liệu đổi, dẫn đúng bản và bảng đã đọc. Xác nhận tình trạng phản biện từ nơi công bố.
4. **Lọc hai lượt.** Đọc tiêu đề và tóm tắt để chia nhóm. Sau đó đọc toàn văn bài giữ lại, kể cả phụ lục liên quan. Giữ nguồn lịch sử nếu mô tả được cơ chế hoặc dữ liệu. Giữ bài so sánh nếu truy được tác vụ, dữ liệu, đối chứng và thước đo. Ghi lý do loại từng bài sau vòng toàn văn. Bài chưa lấy được để riêng, không suy ra bài đó thiếu kết quả.
5. **Kiểm chất lượng.** Tách điều tác giả báo cáo, suy luận của người đọc và đề xuất mới. Đánh dấu thiếu tập kiểm tra độc lập, trùng nguồn ảnh, lựa chọn cấu hình trên test, khác ngân sách hoặc thiếu độ bất định. Tự kiểm lại các hàng quyết định kết luận bằng bảng gốc. Ghi rõ nếu chỉ có một người rà soát.

| Nhánh | Cụm từ khởi đầu để điều chỉnh theo từng kho |
|---|---|
| Ảnh số và nhận dạng sớm | `"pictorial information" "digital computer"`, `"pattern recognition" "reading by machine"`, `"character recognition" template matching` |
| Học biểu diễn | `"visual categorization" "bags of keypoints"`, `"handwritten" "weight sharing"`, `"image classification" "learned features" ablation` |
| Mô hình hiện đại | `"image classification" CNN transformer "training recipe"`, `"frozen features" "linear probe" vision`, `"zero-shot" classification evaluation protocol` |
| Tìm điểm yếu | Kết hợp tên phương pháp, tên dữ liệu, tên phép đo với `failure`, `limitations`, `replication`, `revisiting`, `negative results` rồi tìm lại bằng từ đồng nghĩa |

**Mẫu phiếu.** Mỗi công trình có mã, tiêu đề, phiên bản, URL toàn văn, nơi xuất bản, mức đã đọc và lý do chọn. Mỗi phép so có một hàng riêng ghi mã bài, trang/bảng, dữ liệu và nhãn, cách chia, biến giữ nguyên, biến đổi, kết quả và đơn vị, độ bất định, giới hạn, câu được phép kết luận. Ô trống phải phân biệt “chưa kiểm”, “không báo cáo” và “không áp dụng”.

**Đầu ra** gồm `research/protocol.md` ghi phạm vi và nhật ký tìm, `research/evidence.csv` lưu phiếu và quyết định chọn/loại. Thử trước với [Kirsch và cộng sự](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=821692), [Bledsoe và Browning](https://haralick.org/ML/pattern_recognition_and_reading_by_machine.pdf) và [LeCun và cộng sự 1989](https://henriquetmaia.github.io/pdf/papers/lecun1989.pdf).

**Đủ để chuyển D2** khi ba phiếu phân biệt được xử lý ảnh, nhận dạng bằng mẫu và học có giám sát, có ví dụ ngoài phạm vi kèm lý do, và người khác mở đúng trang để kiểm từng nhận định. Nếu phiếu không mô tả được bài lịch sử thì sửa phiếu trước khi mở rộng.

Tham khảo [JBI Manual, chương về scoping reviews](https://jbi-global-wiki.refined.site/download/attachments/355599504/JBI%20Manual%20for%20Evidence%20Synthesis%202024.pdf#page=166) để lập phương pháp, [PRISMA-ScR](https://www.prisma-statement.org/scoping) và [PRISMA-S](https://doi.org/10.1186/s13643-020-01542-z) để ghi cách rà soát và truy vấn. Đây là tổng quan lập bản đồ phương pháp có chọn lọc. Chưa xác nhận đáp ứng toàn bộ checklist.

## 3. D2 — Từ số hóa ảnh tới phân loại

**Việc làm.** Viết phần đầu của `research/review.md`. Theo dõi hai dòng phát triển song song, một bên là dữ liệu và nhãn, một bên là thuật toán. Ghi ngày thử nghiệm, báo cáo và công bố riêng nếu khác nhau. Ví dụ [hồ sơ NIST](https://www.nist.gov/publications/experiments-processing-pictorial-information-digital-computer) ghi hội nghị năm 1957 và ngày xuất bản năm 1960. Không gộp cả hai thành năm phát minh.

| Câu hỏi | Nội dung cần lấy từ nguồn gốc | Kết quả cần nhìn thấy |
|---|---|---|
| Làm sao máy nhận được ảnh? | Thiết bị quét, lấy mẫu theo không gian, lượng tử hóa mức sáng, cách lưu và thao tác trên vùng ảnh | Một sơ đồ từ vật thể đến ma trận số, một phép xử lý và đầu ra của nó |
| Từ lúc nào có quyết định nhãn? | Với bài nhận dạng ký tự năm 1959, truy cách lấy mẫu, ghi nhớ, chấm điểm và xử lý ký tự mới | Một ví dụ đi từ ảnh tới nhãn, chỉ rõ nguồn nhãn và điều kiện gây nhầm |
| Người thiết kế chọn thông tin nào? | Tìm bài gốc về so khớp mẫu, láng giềng gần nhất, đặc trưng thủ công và bộ phân loại. Phân biệt mô tả điểm ảnh với quyết định cho toàn ảnh | Một quy trình cổ điển hoàn chỉnh và một phản ví dụ mất thông tin |
| Dữ liệu thay đổi phép so ra sao? | So cách thu ảnh, chọn lớp, gán nhãn, tách tập và đánh giá ở chữ số, MNIST và [ImageNet](https://vision.stanford.edu/documents/ImageNet_CVPR2009.pdf) | Bảng dữ liệu theo thời kỳ, chỉ ra trường hợp điểm số không so trực tiếp được |

**Điều kiện qua D2.** Mỗi bước có nguồn và vị trí, đầu vào, đầu ra, cơ chế, khó khăn còn lại. Phân biệt ví dụ lịch sử sớm với tuyên bố “đầu tiên”. Nếu không thấy căn cứ về quan hệ kế thừa, chỉ mô tả thứ tự thời gian. Những phương pháp thủ công tiếp tục phát triển song song với CNN.

## 4. D3 — Vì sao dùng CNN và điều gì thay đổi sau đó?

**Cách giải thích.** Theo một nét viết dịch sang bên phải. So ba cách xử lý bằng mẫu ở vị trí cố định, bộ lọc dùng chung trên nhiều vị trí và biểu diễn học từ dữ liệu. Minh họa trên một kênh ảnh 5×5, bộ lọc 3×3, bước 1, không đệm và bỏ bias. Chín vị trí đầu ra cần 81 trọng số nếu mỗi vị trí có bộ lọc riêng, hoặc 9 nếu dùng chung. Đây là phép đếm tham số minh họa. Muốn kết luận về sai số hay tốc độ phải có phép đo riêng.

| Câu hỏi cần giải | Nhóm bài cần đối chiếu | Điểm dễ kết luận quá mức |
|---|---|---|
| Học bộ lọc bằng cách nào? | [Neocognitron](https://www.cs.princeton.edu/courses/archive/spring08/cos598B/Readings/Fukushima1980.pdf), LeCun 1989 và [LeNet-5](https://gwern.net/doc/ai/nn/cnn/1998-lecun.pdf) | Phân biệt tự tổ chức với lan truyền ngược, đáp ứng dịch theo ảnh với nhãn bất biến |
| Vì sao CNN trở nên cạnh tranh ở quy mô lớn? | [Bag of Keypoints](https://www.ece.uvic.ca/~aalbu/computer%20vision%202009/Csurka%202004%20bag%20of%20keypoints.pdf), ImageNet và [AlexNet](https://proceedings.neurips.cc/paper_files/paper/2012/file/c399862d3b9d6b76c8436e924a68c45b-Paper.pdf) | Tách dữ liệu, GPU, tăng cường ảnh, tối ưu và kiến trúc. Chỉ quy tác động riêng khi có thí nghiệm tách yếu tố |
| Làm sao tăng độ sâu hoặc giảm chi phí? | VGG, Inception, [ResNet](https://arxiv.org/pdf/1512.03385), DenseNet, MobileNet và EfficientNet | So cơ chế truyền tín hiệu, tham số, phép tính và độ trễ đúng đơn vị |
| Khi nào lựa chọn khác có lợi? | [ViT](https://arxiv.org/pdf/2010.11929), [ConvNeXt](https://arxiv.org/pdf/2201.03545), [CLIP](https://arxiv.org/pdf/2103.00020), [DINOv2](https://arxiv.org/pdf/2304.07193) và các nghiên cứu tiếp nối tới ngày chốt | Tách kiến trúc khỏi cách học trước, quy mô dữ liệu và cách dùng nhãn đích. Kiểm các bài 2025–2026 trong bản khảo sát và tìm cập nhật |

**Hai phép đối chứng phải tìm.** Một phép giữ bộ phân loại và thay biểu diễn. Một phép giữ biểu diễn và thay luật phân lớp. Với mỗi phép, kiểm dữ liệu, cách chia, chuẩn hóa, tăng cường, cách chọn siêu tham số và thước đo. Nếu chỉ có so sánh giữa hai quy trình khác nhiều yếu tố, ghi đúng giới hạn đó. Không trừ hai con số khác tập kiểm tra để xếp hạng.

**Đầu ra và điều kiện qua D3.** Bổ sung vào `research/review.md` bảng vấn đề, giải pháp, bằng chứng, chi phí, trường hợp thất bại. Từng phép đối chứng có dòng nguồn trong `research/evidence.csv` hoặc ghi rõ đã tìm đâu và vì sao thiếu. Mỗi hạn chế chuyển sang D4 phải chỉ ra được ai bị ảnh hưởng và đại lượng nào đang kém.

## 5. D4 — Tìm công trình có thể bác bỏ từng khoảng trống

**Bắt đầu từ một kết quả có thể kiểm tra.** Chọn một kết quả bất thường, một đánh đổi hoặc hai nghiên cứu bất đồng từ D3. Ghi lại dữ liệu, nhóm ảnh, điều kiện, phương pháp đối chứng và mức ảnh hưởng. Nếu chỉ là đề xuất “future work” của tác giả thì xếp vào danh sách cần xác minh.

1. Viết câu hỏi theo mẫu “Với nhóm ảnh nào, trong giới hạn nào, thay phương pháp A bằng B làm thay đổi chỉ số nào, so với mốc nào?”. Ghi trước bằng chứng nào sẽ khiến ta bỏ câu hỏi.
2. Tìm câu trả lời có sẵn bằng tên thuật toán, tên gọi khác, bộ dữ liệu, thước đo và vấn đề tương đương ở lĩnh vực lân cận. Đọc tài liệu được trích và bài trích dẫn lại. Tìm trong phương pháp, bảng, phụ lục và mã nguồn nếu có.
3. So từng bài gần nhất theo cùng các cột. Phân loại thành đã giải quyết, giải quyết một phần, kết quả trái chiều hoặc còn thiếu thông tin. Với kết quả trái chiều, kiểm khác biệt về tập chia, nhãn, huấn luyện và cách tính trước.
4. Cập nhật truy vấn tới ngày chốt. Với mỗi hướng, hoàn thành một vòng truy ngược và truy xuôi từ các bài gần nhất. Nếu xuất hiện đối chứng sát hơn, lặp từ bài đó. Dừng khi một vòng không thêm phương pháp hoặc kết quả làm đổi quyết định. Nếu phải dừng vì nguồn bị chặn hoặc giới hạn thời gian, ghi phạm vi còn thiếu.
5. Chỉ giữ hướng có bằng chứng độc lập củng cố vấn đề, phần chưa trả lời được xác định rõ, lợi ích đủ cụ thể để đo và dữ liệu khả dụng. Hai bản của cùng nghiên cứu chỉ tính một lần. Nếu chỉ thiếu bài trên đúng một bộ dữ liệu, cần giải thích vì sao đặc tính dữ liệu có thể làm đổi kết luận.

### Hai ví dụ áp dụng cùng tiêu chí, chưa chọn làm đề tài

**Đặc trưng khi ít nhãn.** Nếu D3 cho thấy hai cách dùng mạng học trước đổi thứ hạng khi giảm số ảnh có nhãn, tìm `"frozen features" "fine-tuning" "label budget"` và `"few-shot" "linear probe" domain shift`. Kiểm xem hai bên có cùng mạng ban đầu, cùng ảnh được gán nhãn và cùng ngân sách chọn cấu hình hay không. Nếu chênh lệch biến mất khi tính cả nhãn dùng chọn cấu hình, loại kết luận rằng bản thân cách học làm thay đổi thứ hạng.

**Độ tin cậy khi ảnh bị biến dạng.** [LAION-C](https://proceedings.mlr.press/v267/li25x.html) và [nghiên cứu về calibration khi dữ liệu thay đổi](https://arxiv.org/pdf/2507.07780) gợi ý kiểm tra độ tin cậy của xác suất dự đoán. Câu cần hỏi là khi dùng ảnh bị biến dạng, mô hình có còn đúng khoảng 80% trong nhóm dự đoán tự tin 80% hay không.

- Tìm `"LAION-C" calibration`, `"corruption" "confidence calibration" CLIP` và các phương pháp hiệu chỉnh chỉ dùng ảnh sạch. Kiểm cả bài đánh giá trên bộ khác nhưng đã trả lời cùng cơ chế.
- Đối chiếu cách gom lớp, xác suất sau gom, ảnh gốc và các phiên bản biến dạng. Nếu một ảnh gốc xuất hiện ở cả tập hiệu chỉnh và tập kiểm tra, đánh dấu nguy cơ rò rỉ.
- Loại tuyên bố mới nếu đã có đối chứng tương đương. Nếu chỉ khác tên bộ đo, cân nhắc mục tiêu tái lập. Nếu không lấy được xác suất thì chưa kiểm được câu hỏi này.

**Đầu ra** là `research/gaps.md`. Mỗi ứng viên có bằng chứng thuận và nghịch, bài gần nhất, khác biệt có ý nghĩa, đối tượng hưởng lợi, dữ liệu, chi phí và quyết định. So mọi ứng viên theo cùng tiêu chí. Chuyển tối đa một hướng sang D5, kèm lý do các hướng còn lại bị loại hoặc tạm hoãn. Nếu không có hướng đạt, quay lại đúng câu hỏi thiếu bằng chứng ở D2 hoặc D3.

## 6. D5 — Viết đề cương trước khi làm thí nghiệm

Hoàn thành `research/proposal.md` cho hướng được chọn. Nếu chưa có ứng viên đạt, ghi quyết định dừng và nguồn cần bổ sung ngay trong `research/gaps.md`.

| Nội dung phải chốt trước khi chạy | Điều kiện để duyệt |
|---|---|
| Câu hỏi và giá trị | Có giả thuyết có thể sai, người hưởng lợi, mức cải thiện tối thiểu có ý nghĩa và lý do chọn mức đó |
| Dữ liệu và tài nguyên | Kiểm được quyền truy cập, nhãn, chi phí, phần cứng và đơn vị độc lập. Tách tập theo nguồn trước các phép biến đổi có học. Giữ test ngoài quá trình chọn cấu hình |
| Đối chứng | Có phương pháp đơn giản, phương pháp gần nhất và phép bỏ từng thành phần. Ghi rõ phần cố định, ngân sách và phần thay đổi |
| Phân tích | Chốt một chỉ số chính, chiều tốt hơn, chỉ số bảo vệ, cách ước lượng độ bất định và xử lý lần chạy thất bại. Phân biệt không đủ bằng chứng với kết quả bác bỏ |
| Tái lập | Ghi phiên bản dữ liệu, tập chia, mô hình, cấu hình, seed, thiết bị và cách lưu kết quả. Chọn số lần lặp theo biến thiên và ngân sách |

**Quyết định cuối** là duyệt đề cương, yêu cầu bổ sung hoặc dừng. Chưa có kết quả thực nghiệm ở giai đoạn lập kế hoạch.

## 7. Ghép báo cáo và quản lý thay đổi

- D1 tạo phần phạm vi, phương pháp tìm kiếm và danh mục nguồn. Đối chiếu số bản ghi tìm thấy, trùng, loại, chưa lấy được toàn văn và giữ lại.
- D2–D3 tạo phần lịch sử, so sánh và giới hạn. Mỗi số liệu trong báo cáo phải lần lại được tới một hàng bằng chứng và bảng gốc.
- D4 tạo phần nghiên cứu liên quan, phản chứng và lý do chọn câu hỏi. D5 tạo phần phương pháp đề xuất nếu đủ căn cứ.
- Khi thay đổi phạm vi sau duyệt, ghi ngày, lý do, phần bị ảnh hưởng và truy vấn phải chạy lại. Quyết định đã duyệt hiện chưa có.
