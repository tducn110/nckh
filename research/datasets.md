# D2.3–D2.4 · Máy so cái gì và ta đo cái gì?

Một ảnh chữ số bị viết nghiêng có thể xa mẫu cùng lớp nếu so từng pixel. Một ảnh điện thoại có thể gần ảnh mặt người nếu máy dựa vào những chi tiết thường cùng xuất hiện. Muốn giải thích một lỗi, cần truy cả **thông tin giữ lại trong biểu diễn**, **luật quyết định** và **quy ước nhãn**.

Đã đọc toàn văn P05–P08, gồm các phụ lục trong bản dẫn dưới đây, và đối chiếu trực quan các bảng, hình dùng để rút số. Các phép tính lại dùng số đã công bố. Chưa chạy lại thí nghiệm hay kiểm từng tệp ảnh. Năm bên dưới là năm công bố, chưa xác định riêng ngày chạy thí nghiệm.

## D2.4 · Một dòng dữ liệu cho mỗi phép đánh giá

| Nguồn | Ảnh và nhãn | Tập học, tập kiểm tra và nguy cơ trùng | Đại lượng có thể diễn giải |
|---|---|---|---|
| [P03 · LeCun và cộng sự, 1989, §2.1](https://henriquetmaia.github.io/pdf/papers/lecun1989.pdf#page=2) | Chữ số mã bưu chính trên phong bì USPS, 10 lớp. Nhà thầu tách ký tự. Cần phân biệt người tách ảnh với người xác nhận nhãn | 7.291 / 2.007 ký tự. Chưa xác nhận tách người viết hay phong bì | Lỗi trên chữ số đã tách. Nếu cho phép từ chối, phải báo cả tỷ lệ từ chối |
| [P08 · MNIST, 1998, §III.A](https://princetonuniversity.github.io/NEU-PSY-502/_static/pdf/Class%204/LeCunn1998.pdf#page=10) | NIST SD-3, nhân viên Census Bureau, và SD-1, học sinh trung học. Kế thừa nhãn 0–9, bài không mô tả kiểm nhãn từng ảnh | Học 60.000, đánh giá 10.000, mỗi nguồn góp 5.000 ảnh test. SD-1 chia theo người, SD-3 theo khối dữ liệu | Phần trăm ảnh chữ số sai trên test. Có phép đo từ chối riêng tại Hình 10 |
| [P06 · Csurka và cộng sự, 2004, §3.1](https://www.cse.psu.edu/~rtc12/CSE586/papers/bowCsurka-eccv-04.pdf#page=8) | XRCE và ĐH Graz thu ảnh, riêng mặt người lấy trên Web. Bảy lớp, một nhãn đích dù ảnh có thể chứa nhiều vật. Chưa rõ ai phân xử nhãn nhập nhằng | 1.776 ảnh, kiểm định chéo 10 phần. Không thấy số ảnh từng phần hoặc bảo đảm tách riêng danh tính, vật thể, cảnh | Một nhãn có điểm cao nhất. Lỗi chung theo ảnh, tỷ lệ nhận đúng theo lớp và hạng trung bình của nhãn đúng |
| [P07 · ImageNet, 2009, §§1–3](https://vision.stanford.edu/documents/ImageNet_CVPR2009.pdf) | Tìm ảnh trên Web theo nghĩa từ WordNet. Người trên Amazon Mechanical Turk xác nhận sự hiện diện đối tượng. 3,2 triệu ảnh trong 5.247 nhóm nghĩa thuộc 12 nhánh | Đây là quy mô kho được báo cáo năm 2009. Mỗi thí nghiệm chọn tập con và phép chia riêng | Độ đúng của nhãn trong kho khác với năng lực dự đoán của mô hình |
| [P07-C1 · §4.1, Hình 8](https://vision.stanford.edu/documents/ImageNet_CVPR2009.pdf#page=5) | Tra ảnh nhánh thú, kiểm tra bằng ảnh Caltech256 thuộc 16 lớp chung, với 15 lớp còn lại làm âm cho mỗi lớp | Bỏ khoảng 20 ảnh trùng mỗi lớp khỏi test theo chú thích 7. Chưa có tổng test sau lọc tại đây | Đường ROC đo tỷ lệ phát hiện đúng và báo động giả khi đổi ngưỡng, lấy trung bình trên 16 lớp |
| [P07-C2 · §4.2, Hình 9](https://vision.stanford.edu/documents/ImageNet_CVPR2009.pdf#page=6) | Nhánh thú, đánh giá có hay không từng khái niệm | Chia ngẫu nhiên ảnh dương 90% học, 10% kiểm tra mỗi nhóm nghĩa. Lấy 10 ảnh mỗi nhóm để tạo kho mẫu âm. Chưa kiểm độc lập theo vật thể | AUC, tức diện tích dưới ROC, trung bình theo độ cao của nút trong cây |

**Giới hạn so sánh.** Không thể lấy phần trăm sai trên chữ số trừ AUC trên ảnh thú. Ngay cả hai con số cùng đơn vị phần trăm lỗi ở P03 và P08 cũng chịu thay đổi đồng thời về người viết, quy trình tách chữ, kích thước ảnh và cỡ tập học. Muốn kiểm một cơ chế, nên bắt đầu từ hai hàng trong cùng thí nghiệm.

## P05 · Khi nào gần trong không gian số có ích cho nhãn?

Cover và Hart, [*Nearest Neighbor Pattern Classification*](https://isl.stanford.edu/people/cover/papers/transIT/0021cove.pdf), *IEEE Transactions on Information Theory*, 1967, tr. 21–27, 7 trang. Giữ làm cơ sở toán học. Chính §I dẫn các công trình sớm hơn của Fix và Hodges.

**Luật.** [§II, (1)](https://isl.stanford.edu/people/cover/papers/transIT/0021cove.pdf#page=2) cho mỗi mẫu một điểm và một nhãn. Với mẫu mới, tìm điểm trong kho ở khoảng cách nhỏ nhất rồi lấy nhãn của nó. Người thiết kế chọn cách biểu diễn và đo khoảng cách. Việc thêm mẫu thay đổi vùng quyết định, dù ta chưa học trọng số nào. Ở §III, hai lớp đồng xác suất nằm trong hai đĩa cách xa nhau. 1-NN chỉ sai khi toàn bộ n mẫu đều thuộc lớp kia, xác suất bằng 2 mũ −n. Tăng số phiếu có thể buộc máy phải lấy thêm hàng xóm ở sai đĩa.

**Kết quả và điều kiện.** [§§IV–VI, (13), (29)](https://isl.stanford.edu/people/cover/papers/transIT/0021cove.pdf#page=5) gọi R* là xác suất sai nhỏ nhất nếu biết phân bố thật trên *chính biểu diễn đang dùng*. Khi mẫu độc lập cùng phân bố và thỏa các điều kiện liên tục hoặc có khối xác suất tại điểm đang xét, lỗi giới hạn R của 1-NN với M lớp thỏa

> R* ≤ R ≤ R* × (2 − M × R* / (M − 1)).

**P05-C1.** [§VII, Hình 2, (41)–(44)](https://isl.stanford.edu/people/cover/papers/transIT/0021cove.pdf#page=6) dùng hai mật độ 2(1−x) và 2x trên [0,1], đồng xác suất. Bayes đổi nhãn tại 1/2, lỗi 1/4. Với n mẫu, lỗi 1-NN là 1/3 + 1/[(n+1)(n+2)]. Thay n = 1 được 1/2, lớn hơn cận **tiệm cận** 3/8. Khi n tăng vô hạn, lỗi về 1/3. §VIII xét tiếp k lẻ cố định ở hai lớp. Đây là ví dụ giải tích, không có tập ảnh hay khoảng tin cậy thực nghiệm.

**Suy luận cho ảnh.** Nếu hai hướng nét có cùng biểu diễn thì ngay cả luật Bayes cũng không phục hồi được hướng đã mất. Ví dụ tự dựng, hai ảnh dưới có cùng histogram gồm hai điểm sáng và hai điểm tối. Nếu mỗi ảnh xuất hiện một nửa số lần và hai nhãn là ngang và dọc, mọi quy tắc chỉ dùng histogram ấy đều sai trung bình 50%.

```text
Ngang    Dọc
1 1      1 0
0 0      1 0
```

## P08 · Trước khi so mô hình, kiểm cách tạo MNIST

LeCun, Bottou, Bengio và Haffner, [*Gradient-Based Learning Applied to Document Recognition*](https://princetonuniversity.github.io/NEU-PSY-502/_static/pdf/Class%204/LeCunn1998.pdf), bài mời trên *Proceedings of the IEEE*, 1998, tr. 2278–2324, 47 trang, [DOI](https://doi.org/10.1109/5.726791).

**Vì sao trộn nguồn?** [§III.A, tr. 2287](https://princetonuniversity.github.io/NEU-PSY-502/_static/pdf/Class%204/LeCunn1998.pdf#page=10) giải thích SD-3 ban đầu dành để học, chữ sạch hơn SD-1 dành để kiểm tra. Nếu giữ nguyên, sai số còn phản ánh mức khó khi đổi quần thể người viết. Nhóm tác giả xếp lại SD-1 theo mã người viết và chia 250 người mỗi bên. Với SD-3, chữ của cùng một người nằm liền nhau, hai phần lấy từ vị trí 0 và 35.000. Bài mô tả tạo 60.000 mẫu kiểm tra rồi dùng 10.000 mẫu. Chưa kiểm được mã người viết SD-3 độc lập. Thiết kế trộn nguồn phù hợp để so mô hình trong cùng hỗn hợp, còn câu hỏi chuyển từ người lớn sang học sinh cần một phép đánh giá khác.

**Cái gì được học?** [§II, Hình 2 và Bảng 1](https://princetonuniversity.github.io/NEU-PSY-502/_static/pdf/Class%204/LeCunn1998.pdf#page=6) và §III.A cho phép lần theo ảnh. Giữ tỷ lệ khi thu chữ vào khung 20 × 20, làm mượt biên khi đổi kích thước, căn trọng tâm trong ảnh 28 × 28 rồi đệm tới 32 × 32 cho LeNet-5. Lớp C1 học sáu bộ lọc 5 × 5. Mỗi bộ và độ lệch được dùng lại tại 28 × 28 vị trí, nên có 6 × 26 = 156 tham số cho 122.304 kết nối kể cả độ lệch. Dịch nét có thể làm dịch nơi bộ lọc phản hồi. Các lớp lấy mẫu xuống 2 × 2 giảm độ nhạy vị trí. Vẫn cần đo xem nhãn có giữ nguyên hay không. Đầu ra so vector 84 chiều với các mẫu mã hóa cố định bằng hàm cơ sở xuyên tâm. Phụ lục A–C nêu cách khởi tạo, cập nhật ngẫu nhiên và xấp xỉ độ cong để điều chỉnh bước học.

| Mã | Đối chứng trên cùng bộ chữ số | Kết quả và diễn giải |
|---|---|---|
| [P08-C1 · §III, tr. 2288–2290, Hình 9](https://princetonuniversity.github.io/NEU-PSY-502/_static/pdf/Class%204/LeCunn1998.pdf#page=13) | k-NN dùng khoảng cách Euclid trên pixel, dữ liệu thường so với chữ chỉnh nghiêng, cắt khung 20 × 20 | Lỗi 5,0% xuống 2,4%, giảm 2,6 điểm. Phép so thay cả tiền xử lý và vùng ảnh. Riêng phần pixel 60.000 mẫu 20 × 20 ở một byte mỗi pixel tốn 24 triệu byte, chưa gồm nhãn và chỉ mục |
| [P08-C2 · §III, Hình 5–8](https://princetonuniversity.github.io/NEU-PSY-502/_static/pdf/Class%204/LeCunn1998.pdf#page=12) | LeNet-5 giữ tham số huấn luyện và số lượt trình mẫu, thêm 540.000 biến dạng affine vào 60.000 ảnh gốc để lấy mẫu học. Ảnh kiểm tra giữ nguyên | Lỗi 0,95% xuống khoảng 0,8%. Hình 8 cho 82 lỗi, tức 0,82% trên 10.000 ảnh. Nếu tính theo số đếm, giảm 13 lỗi hay 0,13 điểm. Tránh gán độ chính xác dư cho số làm tròn |

Hình 9 ghi độ bất định khoảng 0,1% cho các tỷ lệ lỗi, chưa cho khoảng tin cậy ghép cặp của hai chênh lệch. Thiếu danh sách mẫu sai chung để kiểm định từ riêng các tỷ lệ. Hình còn có tổ hợp LeNet-4 đạt 0,7%, nên cần ghi chính xác tên cấu hình khi trích số.

**Từ ký tự sang tài liệu.** §§IV–VIII biểu diễn các cách tách và nhận dạng bằng đường đi trên đồ thị. Viterbi chọn đường có chi phí thấp nhất, còn phép tính tổng hợp trên các đường giữ thông tin về nhiều phương án. [§IX, Hình 32](https://princetonuniversity.github.io/NEU-PSY-502/_static/pdf/Class%204/LeCunn1998.pdf#page=37) báo lỗi từ giảm từ 4,6% xuống 3,2% sau huấn luyện cấp từ trong cấu hình HOS với từ điển 25.461 từ. [§X.D](https://princetonuniversity.github.io/NEU-PSY-502/_static/pdf/Class%204/LeCunn1998.pdf#page=40) báo trên 646 séc doanh nghiệp in máy có 82% đúng, 1% sai và 17% bị từ chối. Cả hai được giữ làm bối cảnh vì đơn vị chấm đã đổi.

## P06 · Từ điểm đặc trưng tới một nhãn cho cả ảnh

Csurka, Dance, Fan, Willamowski và Bray, [*Visual Categorization with Bags of Keypoints*](https://www.cse.psu.edu/~rtc12/CSE586/papers/bowCsurka-eccv-04.pdf), workshop tại ECCV 2004, bản PDF 16 trang. Đây là một hướng phát triển song song với CNN, xuất hiện sau hai bài LeCun đã xét.

1. [§2, Hình 1](https://www.cse.psu.edu/~rtc12/CSE586/papers/bowCsurka-eccv-04.pdf#page=4) tìm vùng nổi bật bằng Harris affine, chuẩn hóa vùng elip và mô tả hướng biến thiên độ sáng bằng SIFT. Mỗi vùng có 4 × 4 ô, mỗi ô 8 hướng, thành 128 số. Ảnh màu chỉ dùng độ sáng.
2. Học từ điển bằng k-means, tức gom các vector gần nhau và lấy tâm cụm làm “từ thị giác”. [§3.2](https://www.cse.psu.edu/~rtc12/CSE586/papers/bowCsurka-eccv-04.pdf#page=10) lấy 5.000 điểm mỗi lớp, tổng 35.000 trong khoảng 640.000 điểm. Nhãn tham gia cân bằng mẫu trước khi phân cụm.
3. Với ảnh mới, gán từng vector vào tâm gần nhất rồi đếm số lần gặp từng từ. Một từ ở đây mang mã cụm. Quyết định lớp cho cả ảnh còn cần bước tiếp theo. Histogram bỏ vị trí tương đối giữa các vùng, dù SIFT vẫn giữ bố cục bên trong từng vùng.
4. [§2, (1)–(5)](https://www.cse.psu.edu/~rtc12/CSE586/papers/bowCsurka-eccv-04.pdf#page=7) dùng nhãn ảnh để ước lượng xác suất từ theo lớp có làm trơn trong Naïve Bayes, hoặc học một siêu phẳng SVM cho mỗi lớp đối đầu các lớp còn lại. Lấy lớp có điểm cao nhất.

**P06-C1.** [Phương trình (6)–(7)](https://www.cse.psu.edu/~rtc12/CSE586/papers/bowCsurka-eccv-04.pdf#page=9) đặt nhãn thật ở **cột**, nhãn dự đoán ở hàng. Đường chéo là recall, tỷ lệ nhận đúng trong từng lớp thật. Hai bảng dùng chung bộ từ điển 1.000 từ. Đọc trực tiếp các cột được kết quả sau.

| Lớp thật | Số ảnh | [Naïve Bayes, Bảng 1](https://www.cse.psu.edu/~rtc12/CSE586/papers/bowCsurka-eccv-04.pdf#page=10) | [SVM tuyến tính, Bảng 2](https://www.cse.psu.edu/~rtc12/CSE586/papers/bowCsurka-eccv-04.pdf#page=13) | Chênh lệch điểm phần trăm |
|---|---:|---:|---:|---:|
| Mặt người | 792 | 76% | 98% | +22 |
| Tòa nhà | 150 | 44% | 63% | +19 |
| Cây | 150 | 80% | 81% | +1 |
| Ô tô | 201 | 75% | 85% | +10 |
| Điện thoại | 216 | 70% | 55% | −15 |
| Xe đạp | 125 | 73% | 91% | +18 |
| Sách | 142 | 69% | 73% | +4 |

**Điểm cần điều tra.** Tác giả báo lỗi chung từ 28% xuống 15%. Mặt người chiếm 792/1.776 ≈ 44,6% nên riêng tăng 22 điểm ở lớp này đã đóng góp khoảng 9,8 điểm vào độ chính xác chung. Tự lấy trung bình bảy tỷ lệ đã làm tròn, mỗi lớp một phiếu, được 69,6% và 78,0%. Trong cột điện thoại, tỷ lệ bị đoán là mặt người tăng từ 4% lên 34%. Chưa thể quy nguyên nhân cho mất bố cục hay mất cân bằng lớp khi chưa tách hai yếu tố.

**Kiểm chéo.** Thay đường chéo đã làm tròn và số ảnh từng lớp vào (7), lấy 100 trừ trung bình recall có trọng số theo số ảnh, được lỗi 27,98% và 15,58%. Chưa thể khôi phục chính xác 15% do thiếu số đếm thô từng lần chia. Đoạn dưới Bảng 2 nêu ngoại lệ về hạng trung bình là ô tô. Hai bảng lại cho ô tô 1,33 xuống 1,30, điện thoại 1,63 lên 1,83. Hạng thấp tốt hơn. Ưu tiên số trong bảng và giữ dấu hỏi về lời bình.

**Độ bất định.** Hình 3 chọn kết quả tốt nhất trong mười lần phân cụm. Chú thích 2 bàn về biến thiên khi thử lại phân cụm. Không thấy khoảng tin cậy ghép cặp cho chênh lệch giữa hai bộ phân loại, hoặc xác nhận việc chọn từ điển và kernel nằm trọn trong từng phần huấn luyện. Bảng 3 dùng dữ liệu khác và tách góc nhìn xe thành lớp riêng. Không gộp với hai bảng trên.

## P07 · Khi nhãn là một nhánh trong cây khái niệm

Deng và cộng sự, [*ImageNet: A Large-Scale Hierarchical Image Database*](https://vision.stanford.edu/documents/ImageNet_CVPR2009.pdf), CVPR 2009, 8 trang. Cần phân biệt kho này với một cuộc thi có bộ lớp và tập chia cố định.

**Cách tạo nhãn.** [§§3.1–3.2, Hình 7](https://vision.stanford.edu/documents/ImageNet_CVPR2009.pdf#page=4) dùng mỗi nhóm từ đồng nghĩa cùng biểu thị một khái niệm làm một nút. Tìm bằng nhiều cách diễn đạt và ngôn ngữ, loại ảnh trùng trong nhóm, rồi yêu cầu người xem xác nhận khái niệm có xuất hiện. Tối thiểu mười người bỏ phiếu trên mỗi ảnh của tập con hiệu chuẩn. Số phiếu cần cho các ảnh tiếp theo tùy độ khó của nhóm. Cùng hai phiếu thuận và không phiếu chống, bảng ví dụ cho độ tin cậy 0,97 với mèo và 0,83 với mèo Miến Điện.

[Hình 4](https://vision.stanford.edu/documents/ImageNet_CVPR2009.pdf#page=3) cho biết một nhóm độc lập kiểm tra 80 nhóm nghĩa thuộc hai nhánh thú và phương tiện. Trung bình 99,7% là độ chính xác của nhãn được kiểm trong mẫu này. Phép kiểm ấy chưa đo độ bao phủ mọi ảnh phù hợp hay tỷ lệ phân loại đúng của mô hình.

**P07-C1.** [§4.1, Hình 8](https://vision.stanford.edu/documents/ImageNet_CVPR2009.pdf#page=6) giữ cách bỏ phiếu của 100 láng giềng theo tổng bình phương sai khác pixel ở 32 × 32. Đường ROC trung bình tốt hơn khi tra kho đã lọc. Lọc làm đổi cả tập ảnh có sẵn. Với NBNN, mỗi điểm SIFT trong ảnh truy vấn tìm mô tả gần nhất riêng trong từng lớp, rồi cộng bình phương khoảng cách theo lớp. Tác giả báo dùng toàn kho tốt hơn giới hạn 100 ảnh mỗi lớp, và bản giới hạn vẫn vượt bỏ phiếu trên pixel của toàn kho. Phép so sau đổi cả độ phân giải, đặc trưng và cách cộng bằng chứng. Không đọc thành mức tăng riêng do SIFT.

**P07-C2.** [§4.2, Hình 9](https://vision.stanford.edu/documents/ImageNet_CVPR2009.pdf#page=6) giữ các bộ phân loại AdaBoost. Với mỗi nút, thay điểm riêng bằng điểm cao nhất trong cả cây con gồm chính nó. Ví dụ, bằng chứng mạnh cho một giống chó được dùng để nhận ra chó. AUC trung bình tăng ở gần mọi độ cao của cây. Hình không cho khoảng tin cậy cho từng chênh lệch. [§4.3 và Hình 10–12](https://vision.stanford.edu/documents/ImageNet_CVPR2009.pdf#page=7) nghiên cứu vị trí đối tượng và phân cụm, nằm ngoài so sánh phân loại một nhãn.

## Câu hỏi chuyển tiếp

Khi giữ nguyên ảnh và từ điển như P06, chọn mô hình theo lỗi chung có thể khiến người cần nhận ra điện thoại chọn sai. **Mức giảm recall của một lớp có lặp lại khi đổi cách biểu diễn, kiểm soát số ảnh mỗi lớp và tách vật thể giữa các tập hay không?** Muốn đánh giá cần hai bộ phân loại trên cùng đặc trưng, rồi cùng một bộ phân loại trên hai loại đặc trưng. Theo dõi cả lỗi chung, recall từng lớp và cặp lớp nhầm nhiều nhất. P06 chỉ cung cấp một quan sát. Chưa đủ bằng chứng về tính mới hoặc khả năng khái quát sang mô hình hiện đại.

## Nhật ký tìm bản đọc ngày 24/12/2026

Tìm đích danh trên web, thứ tự mặc định, bộ lọc nằm trong chuỗi truy vấn. Mỗi hàng ghi một bản toàn văn đã mở và đọc, các liên kết khác cùng công trình không tính là bài độc lập. Không dùng danh sách này để ước lượng số công trình trong cả lĩnh vực.

| Lượt và bài | Truy vấn | Bản đọc |
|---|---|---|
| SC1 · P05 | `Cover Hart 1967 nearest neighbor pattern classification pdf Stanford` | Stanford, 7 trang |
| SC2 · P06 | `"visual categorization" "bags of keypoints" Csurka PDF` | Penn State, 16 trang |
| SC3 · P07 | `site:vision.stanford.edu ImageNet 2009 pdf` | Stanford, 8 trang |
| SC4 · P08 | `LeCun 1998 gradient based learning applied to document recognition filetype:pdf` | Princeton, 47 trang |
