<!-- trustmebro -->
# Từ ảnh số đến phân loại ảnh hiện đại — Kế hoạch tìm câu hỏi nghiên cứu

**Bản v3 · 24/12/2026 · Đã duyệt phạm vi D1 và D2.** Lịch theo mốc công việc. Chưa chọn đề tài, bộ dữ liệu hay mô hình.

**Mục tiêu** là giải thích vì sao cách máy tính phân loại ảnh thay đổi theo thời gian, rồi chọn một hạn chế có giá trị thực tế, có bằng chứng và có cách kiểm tra. Kết quả hợp lệ có thể là chưa đủ căn cứ chọn đề tài.

## Bắt đầu ở đâu?

Bắt đầu bằng câu hỏi “Máy tính nhận ra một chữ số bằng cách nào?”. Theo dõi ba giai đoạn trên những nguồn dữ liệu khác nhau. Hệ thống thứ nhất biến hình ảnh thành các số. Hệ thống thứ hai dùng mẫu từng thấy để chấm điểm các nhãn. Hệ thống thứ ba học cả bộ lọc ảnh lẫn cách quyết định nhãn từ ví dụ. Với từng hệ thống, hỏi **máy nhận gì, con người thiết kế gì, máy học gì, máy trả gì và làm sao biết nó sai**.

| Mốc duyệt | Câu hỏi bạn cần quyết định | Sản phẩm để kiểm khi thực hiện | Trạng thái |
|---|---|---|---|
| [D1](#2-d1--xác-định-đối-tượng-và-thử-quy-trình-đọc) | Phạm vi nào đủ để kể lịch sử và so phương pháp công bằng? | Quy tắc chọn bài và ba phiếu đọc thử | Đã duyệt |
| [D2](#3-d2--từ-số-hóa-ảnh-tới-phân-loại) | Đâu là bước chuyển từ xử lý pixel sang gán nhãn? | Lịch sử có dữ liệu, thuật toán và nguồn gốc từng mốc | Đã duyệt |
| [D3](#4-d3--vì-sao-dùng-cnn-và-điều-gì-thay-đổi-sau-đó) | Vì sao CNN hữu ích, các hướng sau CNN thay đổi điều gì? | Bảng đối chứng và phần giải thích cơ chế | Chờ duyệt |
| [D4](#5-d4--tìm-công-trình-có-thể-bác-bỏ-từng-khoảng-trống) | Hạn chế nào còn tồn tại sau khi tìm cả nghiên cứu phản bác? | Hồ sơ ứng viên, bảng tiền lệ và lý do giữ hoặc loại | Chờ duyệt |
| [D5](#6-d5--viết-đề-cương-trước-khi-làm-thí-nghiệm) | Có đáng đầu tư thí nghiệm không? | Đề cương kiểm chứng hoặc kết luận tạm dừng | Chờ duyệt |

**Cách duyệt.** Duyệt một mã là đồng ý với phạm vi và tiêu chí của mã đó. Mỗi mốc sau cần bằng chứng từ mốc trước. Khi bàn giao, chỉ rõ tài liệu, kết luận được phép dùng, điều còn thiếu và quyết định tiếp theo. Phê duyệt đề cương và cho chạy thí nghiệm là hai quyết định riêng.

## 1. Thứ tự làm và cách duyệt

**Việc đầu tiên là D1.1–D1.3.** Sau vòng thử, bạn nhận ba phiếu bài gốc, một ví dụ bị loại khỏi bảng so sánh và một đoạn giải thích bước chuyển sang học từ ảnh. Nếu đọc đoạn đó mà chưa chỉ ra được chỗ xuất hiện nhãn và thao tác nào được học, cần sửa cách đọc trước khi tăng số bài.

| Mã | Việc cần quyết định | Phương án đề xuất |
|---|---|---|
| D1.1 | Đơn vị dự đoán và độ rộng | Một ảnh tĩnh, một nhãn đích. Chữ số để giải thích cơ chế, ảnh tự nhiên để kiểm khả năng áp dụng rộng hơn |
| D1.2 | Vai trò của mỗi nguồn | Bài lịch sử giải thích cơ chế. Bài thực nghiệm phải có đối chứng để so số liệu. Survey và Medium dẫn tới nguồn gốc |
| D1.3 | Thử cách đọc | Đọc ba bài theo bảng ở mục 2, truy lại ít nhất một số và một hình. Ghi cả thông tin không tìm được |
| D2.1–D2.4 | Mở rộng lịch sử | Theo dõi ảnh đầu vào, cách tạo nhãn và thuật toán song song. Chốt một giới hạn cần giải thích ở D3 |
| D3.1–D3.4 | Kiểm cơ chế và kết quả | Đọc bốn phép so ở mục 4. Ghi riêng điều thay đổi, điều bị nhiễu và giới hạn kết luận |
| D4.1–D4.5 | Chọn vấn đề | So các ứng viên theo cùng tiêu chí. Cho phép loại hết |
| D5.1–D5.5 | Quyết định có thử nghiệm | Chỉ viết đề cương cho hướng qua D4. Nêu chi phí và tiêu chí dừng trước khi chạy |

**Quy tắc chuyển mốc.** Tách duyệt phạm vi khỏi kiểm kết quả. Ví dụ, “duyệt D1.1” chỉ chốt đơn vị dự đoán. Khi một mốc thiếu chứng cứ, mở lại đúng mã có vấn đề. Không đổi tiêu chí sau khi nhìn kết quả mà bỏ qua việc ghi lý do.

**Tài liệu đã có.** [Bản khảo sát trước](https://github.com/tducn110/nckh/blob/a81c73015fd75884f72b49f435fc22499dec99cf/research/image-classification-research-gap-scan.md) là danh sách đầu mối. Kiểm lại từng trích dẫn được dùng. Các ưu tiên trong bản cũ chưa phải quyết định của kế hoạch này. Các đường dẫn `research/` bên dưới là đầu ra dự kiến sau duyệt.

## 2. D1 — Xác định đối tượng và thử quy trình đọc

**D1.1 — Đề xuất phạm vi.** Phần lịch sử đi từ các thử nghiệm ảnh số sớm đến ngày tìm kiếm cuối cùng. Phần so sánh chính xét ảnh tĩnh với một nhãn đúng trong tập lớp đã xác định. Ví dụ một ảnh ký tự được gán nhãn “7”. Ảnh có hai loài chim mà đề bài yêu cầu liệt kê cả hai thuộc bài toán đa nhãn. Phát hiện vị trí, phân vùng, ghép ảnh và phân cụm chỉ dùng để giải thích bối cảnh khi liên quan trực tiếp.

Tách cách học trước của mô hình khỏi tác vụ đánh giá. Một mô hình học từ ảnh không nhãn hoặc từ cặp ảnh và văn bản vẫn có thể được đánh giá trên phân loại một nhãn. Ghi riêng trường hợp không dùng nhãn đích, huấn luyện bộ phân loại trên đặc trưng cố định và tinh chỉnh toàn mạng.

### D1.2 — Tìm và sàng lọc tài liệu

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

**Cách ghi để người khác kiểm được.** Trong nhật ký, mỗi lượt có mã S01, S02… Gắn mã công trình P01, P02… sau khi gộp phiên bản. Một bài từ hai truy vấn giữ cả hai mã S nhưng chỉ có một mã P. Mỗi so sánh có mã riêng như P04-C1. Khi viết báo cáo, dẫn mã so sánh kèm đường dẫn và vị trí gốc.

| Quyết định khi lọc | Ví dụ | Được dùng cho |
|---|---|---|
| Lịch sử | Máy quét hoặc đếm vùng chưa có nhãn lớp | Giải thích ảnh vào máy thế nào |
| So sánh | Cùng bài, cùng tập đánh giá, biết hai cấu hình và thước đo | Tính chênh lệch trong phạm vi phép so |
| Chỉ đối chiếu cơ chế | [SIFT của Lowe](https://www.cs.ubc.ca/~lowe/papers/ijcv04.pdf) mô tả và ghép các điểm đặc trưng | Giải thích đặc trưng thủ công. Loại khỏi bảng xếp hạng phân loại toàn ảnh |
| Chờ xác minh | Chỉ có abstract hoặc thiếu phụ lục quyết định kết luận | Tìm bản tác giả, bản hội nghị, tài liệu lưu trữ. Ghi giới hạn nếu vẫn thiếu |
| Loại | Không có quan hệ với câu hỏi đã đăng ký | Nhật ký và lý do loại |

**Mẫu phiếu.** Mỗi công trình có mã, tiêu đề, phiên bản, URL toàn văn, nơi xuất bản, mức đã đọc và lý do chọn. Mỗi phép so có một hàng riêng ghi mã bài, trang/bảng, dữ liệu và nhãn, cách chia, biến giữ nguyên, biến đổi, kết quả và đơn vị, độ bất định, giới hạn, câu được phép kết luận. Ô trống phải phân biệt “chưa kiểm”, “không báo cáo” và “không áp dụng”.

### D1.3 — Buổi đọc đầu tiên

**Đầu ra** gồm `research/protocol.md` ghi phạm vi và nhật ký tìm, `research/evidence.csv` lưu phiếu và quyết định chọn/loại. Dùng bảng dưới làm chỉ dẫn đọc thử. Các vị trí dẫn đến phần cần kiểm, chưa thay thế việc đọc toàn bài.

| Mã và nguồn | Mở đúng chỗ | Tự trả lời và ghi vào phiếu |
|---|---|---|
| P01 · [Kirsch và cộng sự, SEAC](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=821692#page=2) | Hình 1–3 và đoạn mô tả 176 × 176 | Vẽ đường đi từ ảnh giấy tới ma trận nhị phân. Tính 176 × 176 = 30.976 bit cho một ma trận một bit mỗi điểm, chưa tính lưu trữ phụ. Đầu ra ở bước này đã có tên lớp chưa? |
| P02 · [Bledsoe và Browning, 1959](https://haralick.org/ML/pattern_recognition_and_reading_by_machine.pdf#page=3) | Hình 1a–d, trang in 225–227, đoạn chấm điểm ở trang 227 | Theo một cặp tế bào quang điện. Khi dạy chữ I thì bộ nhớ thay đổi gì? Khi đọc ký tự mới, các cặp đóng góp vào điểm cho từng lớp thế nào? Nêu một trường hợp bộ nhớ bão hòa hoặc độ phân giải quá thấp |
| P03 · [LeCun và cộng sự, 1989](https://henriquetmaia.github.io/pdf/papers/lecun1989.pdf#page=2) | §2.1, §3.2 và phần kết quả | Kiểm 7.291 ảnh train + 2.007 ảnh test = 9.298 chữ số. Ai tách chữ số khỏi phong bì? Trọng số nào được học và chia sẻ? Ghi riêng lỗi phân lớp và tỷ lệ từ chối nếu có |

**Câu đầu ra mẫu.** “Ở P01, bước quét tạo giá trị điểm ảnh. P02 đã dùng mẫu có tên lớp để ghi bộ nhớ và chấm điểm ký tự mới. P03 học trọng số từ ảnh chữ số đã tách và chuẩn hóa. Vì thế kết quả ở P03 chưa đo được việc đọc trọn phong bì.” Khi viết bản chính cần gắn vị trí nguồn cho từng vế.

**Đủ để chuyển D2** khi ba phiếu phân biệt được xử lý ảnh, nhận dạng bằng mẫu và học có giám sát, có ví dụ ngoài phạm vi kèm lý do, và người khác mở đúng trang để kiểm từng nhận định. Nếu phiếu không mô tả được bài lịch sử thì sửa phiếu trước khi mở rộng.

Tham khảo [JBI Manual, chương về scoping reviews](https://jbi-global-wiki.refined.site/download/attachments/355599504/JBI%20Manual%20for%20Evidence%20Synthesis%202024.pdf#page=166) để lập phương pháp, [PRISMA-ScR](https://www.prisma-statement.org/scoping) và [PRISMA-S](https://doi.org/10.1186/s13643-020-01542-z) để ghi cách rà soát và truy vấn. Đây là tổng quan lập bản đồ phương pháp có chọn lọc. Chưa xác nhận đáp ứng toàn bộ checklist.

## 3. D2 — Từ số hóa ảnh tới phân loại

**Việc làm.** Viết phần đầu của `research/review.md`. Theo dõi hai dòng phát triển song song, một bên là dữ liệu và nhãn, một bên là thuật toán. Ghi ngày thử nghiệm, báo cáo và công bố riêng nếu khác nhau. Ví dụ [hồ sơ NIST](https://www.nist.gov/publications/experiments-processing-pictorial-information-digital-computer) ghi hội nghị năm 1957 và ngày xuất bản năm 1960. Không gộp cả hai thành năm phát minh.

| Câu hỏi | Nội dung cần lấy từ nguồn gốc | Kết quả cần nhìn thấy |
|---|---|---|
| D2.1 · Làm sao máy nhận được ảnh? | Thiết bị quét, lấy mẫu theo không gian, lượng tử hóa mức sáng, cách lưu và thao tác trên vùng ảnh | Một sơ đồ từ vật thể đến ma trận số, một phép xử lý và đầu ra của nó |
| D2.2 · Từ lúc nào có quyết định nhãn? | Với bài nhận dạng ký tự năm 1959, truy cách lấy mẫu, ghi nhớ, chấm điểm và xử lý ký tự mới | Một ví dụ đi từ ảnh tới nhãn, chỉ rõ nguồn nhãn và điều kiện gây nhầm |
| D2.3 · Người thiết kế chọn thông tin nào? | Tìm bài gốc về so khớp mẫu, láng giềng gần nhất, đặc trưng thủ công và bộ phân loại. Phân biệt mô tả điểm ảnh với quyết định cho toàn ảnh | Một quy trình cổ điển hoàn chỉnh và một phản ví dụ mất thông tin |
| D2.4 · Dữ liệu thay đổi phép so ra sao? | So cách thu ảnh, chọn lớp, gán nhãn, tách tập và đánh giá ở chữ số, MNIST và [ImageNet](https://vision.stanford.edu/documents/ImageNet_CVPR2009.pdf) | Bảng dữ liệu theo thời kỳ, chỉ ra trường hợp điểm số không so trực tiếp được |

**Ba điểm cần kiểm trước khi viết lịch sử.**

- Với từng tập ảnh, ghi nguồn thu, ai tạo nhãn, số lớp, số ảnh theo tập, đơn vị chia và thước đo. Nếu chia theo ảnh, kiểm xem người viết hoặc vật thể có lặp ở hai tập hay không. Không tự suy ra hai tập độc lập theo người.
- Đặt [bài Neocognitron năm 1980](https://www.cs.princeton.edu/courses/archive/spring08/cos598B/Readings/Fukushima1980.pdf#page=1) cạnh chú thích về hai báo cáo năm 1979. Ghi riêng tình trạng truy cập từng bản. Khi chưa đọc báo cáo sớm, chỉ dẫn lời hồi cứu của tác giả.
- Lấy hai ma trận 2 × 2, một có hàng trên sáng, một có cột trái sáng. Histogram của cả hai đều là hai điểm tối và hai điểm sáng. Nếu nhãn là hướng vạch, một luật chỉ nhìn histogram sẽ gán cùng nhãn cho hai ảnh. Đây là ví dụ tự dựng để giải thích mất thông tin vị trí, không phải kết quả thực nghiệm.

**Điều kiện qua D2.** Mỗi bước có nguồn và vị trí, đầu vào, đầu ra, cơ chế, khó khăn còn lại. Phân biệt ví dụ lịch sử sớm với tuyên bố “đầu tiên”. Nếu không thấy căn cứ về quan hệ kế thừa, chỉ mô tả thứ tự thời gian. Những phương pháp thủ công tiếp tục phát triển song song với CNN.

## 4. D3 — Vì sao dùng CNN và điều gì thay đổi sau đó?

**Cách giải thích.** Theo một nét viết dịch sang bên phải. So ba cách xử lý bằng mẫu ở vị trí cố định, bộ lọc dùng chung trên nhiều vị trí và biểu diễn học từ dữ liệu. Minh họa trên một kênh ảnh 5×5, bộ lọc 3×3, bước 1, không đệm và bỏ bias. Chín vị trí đầu ra cần 81 trọng số nếu mỗi vị trí có bộ lọc riêng, hoặc 9 nếu dùng chung. Đây là phép đếm tham số minh họa. Muốn kết luận về sai số hay tốc độ phải có phép đo riêng.

| Câu hỏi cần giải | Nhóm bài cần đối chiếu | Điểm dễ kết luận quá mức |
|---|---|---|
| Học bộ lọc bằng cách nào? | [Neocognitron](https://www.cs.princeton.edu/courses/archive/spring08/cos598B/Readings/Fukushima1980.pdf), LeCun 1989 và [LeNet-5](https://gwern.net/doc/ai/nn/cnn/1998-lecun.pdf) | Phân biệt tự tổ chức với lan truyền ngược, đáp ứng dịch theo ảnh với nhãn bất biến |
| Vì sao CNN trở nên cạnh tranh ở quy mô lớn? | [Bag of Keypoints](https://www.ece.uvic.ca/~aalbu/computer%20vision%202009/Csurka%202004%20bag%20of%20keypoints.pdf), ImageNet và [AlexNet](https://proceedings.neurips.cc/paper_files/paper/2012/file/c399862d3b9d6b76c8436e924a68c45b-Paper.pdf) | Tách dữ liệu, GPU, tăng cường ảnh, tối ưu và kiến trúc. Chỉ quy tác động riêng khi có thí nghiệm tách yếu tố |
| Làm sao tăng độ sâu hoặc giảm chi phí? | VGG, Inception, [ResNet](https://arxiv.org/pdf/1512.03385), DenseNet, MobileNet và EfficientNet | So cơ chế truyền tín hiệu, tham số, phép tính và độ trễ đúng đơn vị |
| Khi nào lựa chọn khác có lợi? | [ViT](https://arxiv.org/pdf/2010.11929), [ConvNeXt](https://arxiv.org/pdf/2201.03545), [CLIP](https://arxiv.org/pdf/2103.00020), [DINOv2](https://arxiv.org/pdf/2304.07193) và các nghiên cứu tiếp nối tới ngày chốt | Tách kiến trúc khỏi cách học trước, quy mô dữ liệu và cách dùng nhãn đích. Kiểm các bài 2025–2026 trong bản khảo sát và tìm cập nhật |

### Bốn phép so phải đọc được từ bảng gốc

Các số dưới đây là ví dụ tính từ bài đã công bố. Chúng giúp kiểm cách đọc trước khi tổng hợp thêm nguồn. Với tỷ lệ lỗi, số thấp hơn tốt hơn. Với độ chính xác, số cao hơn tốt hơn. Chênh lệch hai tỷ lệ phần trăm dùng **điểm phần trăm**.

| Mã | Nguồn và thao tác | Phép tính cần tái lập | Giới hạn |
|---|---|---|---|
| D3.1 · Đổi biểu diễn | [Bruna và Mallat, §4.2, Bảng 4](https://arxiv.org/pdf/1203.1513#page=13). Giữ 60.000 ảnh huấn luyện MNIST và họ SVM, so pixel với scattering bậc tối đa 2 (S2) | Lỗi giảm 1,40 − 0,43 = **0,97 điểm**. Kiểm ngoại lệ ở 300 ảnh, scattering bậc 1 lỗi 8,0% còn Fourier cửa sổ 7,4% | Không thể kết luận mọi phép biến đổi đều cải thiện mọi cỡ mẫu |
| D3.2 · Đổi luật phân lớp | Cùng [Bảng 4](https://arxiv.org/pdf/1203.1513#page=13) và [cách chuẩn hóa ở §4.2](https://arxiv.org/pdf/1203.1513#page=11), giữ S2. Lấy lỗi mô hình affine theo lớp trừ lỗi SVM | 300 ảnh cho 4,70 − 5,60 = **−0,90 điểm**. 60.000 ảnh cho 0,70 − 0,43 = **+0,27 điểm** | Thứ hạng đổi. Chuẩn hóa cũng khác. Đọc thêm dòng 10.000 và 20.000, không suy ra ngưỡng đảo chính xác |
| D3.3 · Đổi kiến trúc | [ResNet, Bảng 2 và Hình 4](https://arxiv.org/pdf/1512.03385#page=5). Dùng lỗi top-1 trên ImageNet validation, cùng cách đánh giá 10 vùng cắt | Ở 34 lớp, mạng thường 28,54% và mạng phần dư 25,03%, chênh **3,51 điểm**. Ở 18 lớp, chênh 27,94 − 27,88 = **0,06 điểm** | Đọc đường lỗi huấn luyện để bàn về tối ưu. Chênh lệch quan sát chưa cho biết độ ổn định qua nhiều lần chạy |
| D3.4 · Đổi cách huấn luyện và đánh giá | [ConvNeXt §2.1](https://arxiv.org/pdf/2201.03545#page=3) và [DINOv2 Bảng 1](https://arxiv.org/pdf/2304.07193#page=8). Tính riêng trong từng bài | ConvNeXt báo cáo ResNet-50 từ 76,1% lên 78,8% khi cập nhật cách huấn luyện. DINOv2 từ dòng tái lập sang dòng thêm LayerScale và Stochastic Depth, k-NN từ 74,5% lên 75,4%, tuyến tính từ 83,2% xuống 82,0% | Có nhiều thay đổi đồng thời. Không quy kết cho một thành phần hoặc so trực tiếp điểm hai bài |

**Cách kết thúc D3.** Đối chiếu [ViT §4.3, Hình 3–4](https://arxiv.org/pdf/2010.11929#page=7) để kiểm ảnh hưởng của quy mô học trước. Phân biệt tinh chỉnh với đánh giá tuyến tính ít mẫu. Với bài mới, kiểm loại công bố trước khi suy rộng. Ví dụ [SOVA tại ICML 2026](https://proceedings.mlr.press/v306/prisadnikov26a.html) là bài nêu quan điểm có minh họa thử nghiệm. Ghi điều cần kiểm thêm trước khi kết luận về lợi ích tính toán trên thiết bị thật.

**Đầu ra và điều kiện qua D3.** Bổ sung vào `research/review.md` bảng vấn đề, giải pháp, bằng chứng, chi phí, trường hợp thất bại. Từng phép đối chứng có dòng nguồn trong `research/evidence.csv` hoặc ghi rõ đã tìm đâu và vì sao thiếu. Mỗi hạn chế chuyển sang D4 phải chỉ ra được ai bị ảnh hưởng và đại lượng nào đang kém.

## 5. D4 — Tìm công trình có thể bác bỏ từng khoảng trống

**Bắt đầu từ một kết quả có thể kiểm tra.** Chọn một kết quả bất thường, một đánh đổi hoặc hai nghiên cứu bất đồng từ D3. Ghi lại dữ liệu, nhóm ảnh, điều kiện, phương pháp đối chứng và mức ảnh hưởng. Nếu chỉ là đề xuất “future work” của tác giả thì xếp vào danh sách cần xác minh.

1. **D4.1** Viết câu hỏi theo mẫu “Với nhóm ảnh nào, trong giới hạn nào, thay phương pháp A bằng B làm thay đổi chỉ số nào, so với mốc nào?”. Ghi trước bằng chứng nào sẽ khiến ta bỏ câu hỏi.
2. **D4.2** Tìm câu trả lời có sẵn bằng tên thuật toán, tên gọi khác, bộ dữ liệu, thước đo và vấn đề tương đương ở lĩnh vực lân cận. Đọc tài liệu được trích và bài trích dẫn lại. Tìm trong phương pháp, bảng, phụ lục và mã nguồn nếu có.
3. **D4.3** So từng bài gần nhất theo cùng các cột. Phân loại thành đã giải quyết, giải quyết một phần, kết quả trái chiều hoặc còn thiếu thông tin. Với kết quả trái chiều, kiểm khác biệt về tập chia, nhãn, huấn luyện và cách tính trước.
4. **D4.4** Cập nhật truy vấn tới ngày chốt. Với mỗi hướng, hoàn thành một vòng truy ngược và truy xuôi từ các bài gần nhất. Nếu xuất hiện đối chứng sát hơn, lặp từ bài đó. Dừng khi một vòng không thêm phương pháp hoặc kết quả làm đổi quyết định. Nếu phải dừng vì nguồn bị chặn hoặc giới hạn thời gian, ghi phạm vi còn thiếu.
5. **D4.5** Chỉ giữ hướng có bằng chứng độc lập củng cố vấn đề, phần chưa trả lời được xác định rõ, lợi ích đủ cụ thể để đo và dữ liệu khả dụng. Hai bản của cùng nghiên cứu chỉ tính một lần. Nếu chỉ thiếu bài trên đúng một bộ dữ liệu, cần giải thích vì sao đặc tính dữ liệu có thể làm đổi kết luận.

### Ví dụ xuyên suốt từ D3.4 tới D5

**Quan sát có thể truy lại.** Tại Bảng 1 của DINOv2, cùng một bước thay đổi làm k-NN tăng 0,9 điểm và đánh giá tuyến tính giảm 1,2 điểm. k-NN gán nhãn dựa trên các mẫu gần trong không gian đặc trưng. Đánh giá tuyến tính giữ nguyên bộ trích xuất và học một lớp phân loại. Bảng này đủ để nêu hiện tượng hai cách đánh giá bất đồng trong một phép so.

**Câu hỏi ứng viên.** Nếu nhóm nghiên cứu dùng k-NN để chọn một bộ trích xuất rồi huấn luyện bộ phân loại tuyến tính, quyết định đó mất bao nhiêu điểm chính xác so với chọn trực tiếp bằng bộ phân loại tuyến tính, ở cùng số nhãn? Việc đổi thứ hạng chỉ có giá trị thực tế khi ảnh hưởng lựa chọn cuối cùng.

| Truy vấn khởi đầu | Tín hiệu cần tìm trong bài | Quyết định |
|---|---|---|
| `"k-NN" "linear probing" ranking "self-supervised" vision` | Có so thứ hạng của cùng danh sách mô hình trên cùng dữ liệu không? | Nếu chỉ báo hai điểm trung bình, chưa trả lời chi phí chọn sai |
| `"transferability estimation" "model selection" regret image classification` | Có đo mức hụt trên test của mô hình được chọn so với đối chứng trực tiếp không? | Nếu đã đo cùng điều kiện và đủ nhãn tương ứng, loại tuyên bố mới |
| `"few-shot" "backbone selection" validation label budget` | Nhãn dùng để dò tham số, chọn mô hình và huấn luyện cuối có được tính nhất quán không? | Nếu thiếu thông tin thì kiểm phụ lục và mã. Không biến ô thiếu thành gap |

**Phản chứng cần chủ động tìm.** Hai cách có thể xếp khác các mô hình yếu nhưng vẫn chọn cùng mô hình tốt nhất. Cũng có thể mức hụt nhỏ hơn biến động do lấy mẫu. Khi đó cần hạ ưu tiên kể cả khi thứ hạng khác rõ. Các biến thể huấn luyện trong Bảng 1 chưa chắc có trọng số công khai. Nếu dùng mô hình công khai khác thì ghi rõ đó là phép kiểm khả năng khái quát.

### Hai hướng khác để tránh chọn theo ví dụ đầu tiên

**Đặc trưng khi ít nhãn.** Nếu D3 cho thấy hai cách dùng mạng học trước đổi thứ hạng khi giảm số ảnh có nhãn, tìm `"frozen features" "fine-tuning" "label budget"` và `"few-shot" "linear probe" domain shift`. Kiểm xem hai bên có cùng mạng ban đầu, cùng ảnh được gán nhãn và cùng ngân sách chọn cấu hình hay không. Nếu chênh lệch biến mất khi tính cả nhãn dùng chọn cấu hình, loại kết luận rằng bản thân cách học làm thay đổi thứ hạng.

**Độ tin cậy khi ảnh bị biến dạng.** [LAION-C](https://proceedings.mlr.press/v267/li25x.html) và [nghiên cứu về calibration khi dữ liệu thay đổi](https://arxiv.org/pdf/2507.07780) gợi ý kiểm tra độ tin cậy của xác suất dự đoán. Câu cần hỏi là khi dùng ảnh bị biến dạng, mô hình có còn đúng khoảng 80% trong nhóm dự đoán tự tin 80% hay không.

- Tìm `"LAION-C" calibration`, `"corruption" "confidence calibration" CLIP` và các phương pháp hiệu chỉnh chỉ dùng ảnh sạch. Kiểm cả bài đánh giá trên bộ khác nhưng đã trả lời cùng cơ chế.
- Đối chiếu cách gom lớp, xác suất sau gom, ảnh gốc và các phiên bản biến dạng. Nếu một ảnh gốc xuất hiện ở cả tập hiệu chỉnh và tập kiểm tra, đánh dấu nguy cơ rò rỉ.
- Loại tuyên bố mới nếu đã có đối chứng tương đương. Nếu chỉ khác tên bộ đo, cân nhắc mục tiêu tái lập. Nếu không lấy được xác suất thì chưa kiểm được câu hỏi này.

### Bảng quyết định cho mỗi ứng viên

| Cần trả lời | Đủ căn cứ | Nếu thiếu |
|---|---|---|
| Vấn đề có lặp lại? | Có nguồn độc lập thứ hai hoặc phép tái kiểm độc lập cho cùng hiện tượng | Giữ ở mức quan sát đơn lẻ |
| Phần nào chưa được trả lời? | Chỉ ra công trình gần nhất, trang hoặc bảng, điều họ đã làm và khác biệt tác động tới kết luận | Nếu đã giải quyết thì loại tính mới. Nếu chưa đọc được thì hoãn |
| Ai sẽ thay đổi quyết định? | Nêu đối tượng, hành động và chi phí chọn sai hoặc lợi ích có đơn vị | Nếu chỉ có thêm một con số, hạ ưu tiên |
| Có kiểm được không? | Có dữ liệu, quyền dùng, đầu ra mô hình, đối chứng công bằng và tài nguyên phù hợp | Thu hẹp điều kiện hoặc dừng |

Đề xuất chỉ chuyển hướng đạt cả bốn điều kiện. Nếu nhiều hướng đạt, ưu tiên hướng có hậu quả thực tế đo được rõ hơn, rồi đến chi phí thực hiện thấp hơn. Khi chưa so được lợi ích, trình các lựa chọn để duyệt.

**Đầu ra** là `research/gaps.md`. Mỗi ứng viên có bằng chứng thuận và nghịch, bài gần nhất, khác biệt có ý nghĩa, đối tượng hưởng lợi, dữ liệu, chi phí và quyết định. So mọi ứng viên theo cùng tiêu chí. Chuyển tối đa một hướng sang D5, kèm lý do các hướng còn lại bị loại hoặc tạm hoãn. Nếu không có hướng đạt, quay lại đúng câu hỏi thiếu bằng chứng ở D2 hoặc D3.

## 6. D5 — Viết đề cương trước khi làm thí nghiệm

Hoàn thành `research/proposal.md` cho hướng được chọn. Nếu chưa có ứng viên đạt, ghi quyết định dừng và nguồn cần bổ sung ngay trong `research/gaps.md`.

| Nội dung phải chốt trước khi chạy | Điều kiện để duyệt |
|---|---|
| D5.1 · Câu hỏi và giá trị | Có giả thuyết có thể sai, người hưởng lợi, mức cải thiện tối thiểu có ý nghĩa và lý do chọn mức đó |
| D5.2 · Dữ liệu và tài nguyên | Kiểm được quyền truy cập, nhãn, chi phí, phần cứng và đơn vị độc lập. Tách tập theo nguồn trước các phép biến đổi có học. Giữ test ngoài quá trình chọn cấu hình |
| D5.3 · Đối chứng | Có phương pháp đơn giản, phương pháp gần nhất và phép bỏ từng thành phần. Ghi rõ phần cố định, ngân sách và phần thay đổi |
| D5.4 · Phân tích | Chốt một chỉ số chính, chiều tốt hơn, chỉ số bảo vệ, cách ước lượng độ bất định và xử lý lần chạy thất bại. Phân biệt không đủ bằng chứng với kết quả bác bỏ |
| D5.5 · Tái lập | Ghi phiên bản dữ liệu, tập chia, mô hình, cấu hình, seed, thiết bị và cách lưu kết quả. Chọn số lần lặp theo biến thiên và ngân sách |

### Ví dụ thiết kế nếu câu hỏi chọn bộ trích xuất qua D4

1. **Đề xuất thử nhỏ.** Dùng CIFAR-10 và CIFAR-100 làm hai bài toán riêng, 5 và 20 nhãn mỗi lớp. Tính số nhãn theo lớp nhân số lớp, gồm cả nhãn chọn cấu hình. Các mức này chỉ để ước lượng khối lượng. Chốt lại sau khi kiểm quyền truy cập, trùng dữ liệu học trước và năng lực máy.
2. **Cố định đầu vào.** Chọn trước ba bộ trích xuất có trọng số công khai. Khóa phiên bản, lớp lấy vector và tiền xử lý của từng bộ. Mỗi cách chọn dùng cùng vector, ảnh, nhãn và cách chia. Với 5 nhãn mỗi lớp, đề xuất 4 để học và 1 để chọn. Với 20 nhãn thì 16 và 4. Ghi rõ độ nhiễu của tập chọn nhỏ.
3. **Chọn rồi đánh giá.** A chọn bộ trích xuất theo k-NN trên tập chọn. B chọn theo phân loại tuyến tính trên cùng tập. C dùng một bộ ấn định trước làm mốc. Khóa quy tắc xử lý hòa, k, khoảng cách, chuẩn hóa và cách huấn luyện tuyến tính trước khi mở test. Học lại cùng loại bộ phân loại tuyến tính trên toàn bộ nhãn được cấp cho từng lựa chọn cuối. Không dùng test để chọn mô hình tốt nhất.
4. **Đo kết quả.** Với mỗi lần chia, tính độ chính xác test của B trừ A theo điểm phần trăm. Giá trị dương nghĩa là A kém hơn. Báo thêm tỷ lệ chọn khác nhau, thời gian chọn, chi phí trích xuất riêng và kết quả C. Hai bộ dữ liệu × hai mức nhãn × R lần chia tạo 4R cặp so sánh A/B, mỗi cặp dùng cùng lần chia. Đây chưa phải số lượt huấn luyện. Chọn R sau ước lượng chi phí và độ biến thiên trên dữ liệu phát triển.
5. **Quy tắc kết luận.** Chốt trước một điều kiện chính và mức hụt có ý nghĩa δ với người sử dụng. Ước lượng khoảng tin cậy 95% cho chênh lệch ghép cặp qua các lần lấy mẫu nhãn độc lập, có điều kiện trên tập test cố định. Nếu cận dưới vượt δ, có bằng chứng về mức hụt đáng kể trong điều kiện đó. Nếu cận trên dưới δ, chưa có lý do đổi cách chọn chỉ vì mức hụt. Nếu khoảng chứa δ, kết quả chưa phân định. Muốn suy rộng sang tập ảnh mới phải tính thêm bất định do lấy mẫu ảnh.

**Phiếu duyệt tối thiểu trước khi chạy.** Ghi rõ mã ứng viên, nguồn trọng số, điều kiện chính, ngưỡng ý nghĩa thực tế, số lần lặp, chi phí tối đa và tiêu chí bỏ cuộc. Nếu còn thiếu một trong các giá trị quyết định kết luận, ghi “chưa chốt” cùng căn cứ cần bổ sung. Không điền số giả định như thể đã được xác nhận.

**Quyết định cuối** là duyệt đề cương, yêu cầu bổ sung hoặc dừng. Chưa có kết quả thực nghiệm ở giai đoạn lập kế hoạch.

## 7. Ghép báo cáo và quản lý thay đổi

- D1 tạo phần phạm vi, phương pháp tìm kiếm và danh mục nguồn. Đối chiếu số bản ghi tìm thấy, trùng, loại, chưa lấy được toàn văn và giữ lại.
- D2–D3 tạo phần lịch sử, so sánh và giới hạn. Mỗi số liệu trong báo cáo phải lần lại được tới một hàng bằng chứng và bảng gốc.
- D4 tạo phần nghiên cứu liên quan, phản chứng và lý do chọn câu hỏi. D5 tạo phần phương pháp đề xuất nếu đủ căn cứ.
- Khi thay đổi phạm vi sau duyệt, ghi ngày, lý do, phần bị ảnh hưởng và truy vấn phải chạy lại. Ngày 24/12/2026 đã duyệt D1 và D2. Có yêu cầu truy cứu gap sơ bộ. Theo dõi kết quả ở [ROADMAP.md](ROADMAP.md).
