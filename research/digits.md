# Từ một nét bút đến một nhãn chữ số

Đã đọc đủ 24 trang của ba bản toàn văn P04b, P04 và P03, kể cả hình, chú thích và tài liệu tham khảo. Số trang bên dưới là số in trên bài. Ngày rà soát 24/12/2026.

**Câu hỏi chung.** Một nét xiên có thể xuất hiện ở nhiều vị trí. Nếu buộc nó ở một điểm cố định, chỉ cần dịch chữ là máy có thể bỏ sót. Nếu xóa hết thông tin vị trí, máy lại khó phân biệt cấu trúc các chữ. Hai công trình của Fukushima và bài của LeCun cùng đặt bộ dò ở nhiều vị trí. Khác biệt quan trọng nằm ở cách dạy bộ dò và cách kiểm tra xem câu trả lời cuối có đúng hay không.

## P04b · Fukushima, IJCAI 1979, trang 291–293

[Hồ sơ hội nghị](https://ijcai.org/proceedings/1979/66) · [Toàn văn chính thức](https://ijcai.org/proceedings/1979/0066.pdf). *Self-Organization of a Neural Network which Gives Position-Invariant Response*.

- Trang 291 đặt vấn đề cùng một hình nhưng ở hai vị trí có thể gây hai đáp ứng khác nhau ở Cognitron. Tác giả đã dùng tên Neocognitron và mô tả cặp tầng S, C tại đây.
- Trang 292, §2–3 mô tả một nhóm tế bào cùng dò một đặc trưng ở các vị trí khác nhau. Khi có một tế bào đại diện, thay đổi học được áp dụng cho cả nhóm. Vì vậy tín hiệu thu được ở một vị trí có thể thay đổi cách mạng xử lý cùng nét ở vị trí khác.
- [Trang 293, §4 và Hình 1](https://ijcai.org/proceedings/1979/0066.pdf#page=3) trình bày năm hình cơ sở 0–4, lặp lại ở vị trí ngẫu nhiên và một số biến thể được nhận đúng. Hình cho thấy mạng có thể giữ đáp ứng qua những biến thể được chọn. Không có mẫu số cho toàn bộ ca thử, nên đếm số ô đúng trong hình rồi báo accuracy sẽ tạo ra một phép đo mà tác giả chưa thực hiện.

**Cách dẫn mốc 1979.** Có thể dẫn trực tiếp bài hội nghị ba trang. [Trang 193 và 201 của P04](https://www.cs.princeton.edu/courses/archive/spring08/cos598B/Readings/Fukushima1980.pdf#page=9) còn nêu báo cáo tiếng Nhật P04a, mã MBE 78-109. Mới kiểm được trích dẫn tới báo cáo đó. [Bài tạp chí tiếng Nhật tháng 10/1979](https://search.ieice.org/bin/summary.php?id=j62-a_10_658) có [hồ sơ thư viện riêng](https://ndlsearch.ndl.go.jp/en/books/R000000004-I2066671), toàn văn yêu cầu đăng nhập. Không dùng hồ sơ tạp chí để thay thế báo cáo kỹ thuật. Cũng không đồng nhất ngày nhận bản thảo 28/10/1979 của P04 với ngày công bố.

## P04 · Fukushima, Biological Cybernetics 36, 1980, trang 193–202

[DOI](https://doi.org/10.1007/BF00344251) · [Toàn văn tại Princeton](https://www.cs.princeton.edu/courses/archive/spring08/cos598B/Readings/Fukushima1980.pdf). *Neocognitron*.

### Theo dõi chữ A đi qua mạng

1. **Phát hiện.** Hình 2–3 trang 195 cho thấy mỗi tế bào S chỉ nhìn một vùng. Một nhóm S dùng cùng cấu hình liên kết để phát hiện, chẳng hạn, đỉnh nhọn của chữ A. Dịch chữ có thể chuyển đáp ứng sang tế bào kế bên. Cần phân biệt việc đáp ứng di chuyển theo nét với việc kết quả cuối giữ nguyên.
2. **Gộp vị trí.** Trang 196, phương trình 4–6 cho thấy C kết hợp các tín hiệu S lân cận qua trọng số cố định, ức chế và hàm bão hòa. C có thể vẫn đáp ứng khi tế bào S mạnh nhất thay đổi. Gọi C là phép lấy giá trị lớn nhất thuần túy sẽ bỏ mất cơ chế này.
3. **Học.** Trang 197–198, phương trình 7–8 và Hình 4 mô tả cạnh tranh để chọn tối đa một đại diện mỗi mặt phẳng S, rồi tăng cường liên kết của cả mặt phẳng theo đại diện. Mạng không nhận tên chữ làm mục tiêu. Tham số điều chỉnh độ chọn lọc ở trang 196 đặt ra đánh đổi giữa phân biệt hai hình gần giống nhau và chịu được nét bị méo.
4. **Ghép cấu trúc.** [Hình 5, trang 198–199](https://www.cs.princeton.edu/courses/archive/spring08/cos598B/Readings/Fukushima1980.pdf#page=6) minh họa cách kết hợp nhiều nét theo quan hệ không gian. Đây là minh họa cơ chế. Mô phỏng ở Hình 6–7 dùng chữ số.

### Bằng chứng và giới hạn

[§5, trang 199–201](https://www.cs.princeton.edu/courses/archive/spring08/cos598B/Readings/Fukushima1980.pdf#page=7) mô tả đầu vào 16 × 16, ba cặp S/C và 24 tế bào C cuối. Năm hình cơ sở được trình bày 20 lần mỗi hình, tức **100 lượt trình bày**, với dịch vị trí. Số lượt này không cho biết số người viết, số mẫu độc lập hay số ảnh kiểm tra. Hình 6 lặp lại các ví dụ ở Hình 1 của P04b và bổ sung đáp ứng cuối. Hình 7 theo dấu chữ số 4 qua từng tầng. Hai bài cùng nhóm nghiên cứu này không tạo thành hai lần kiểm chứng độc lập.

Trang 201 còn báo cáo thử X, Y, T, Z và một thử nghiệm với mười chữ số. Ở trường hợp mười chữ số, kết quả nhạy với cấu hình và cách trình bày. Tác giả nêu giả thuyết tăng số mặt phẳng sẽ giúp nhưng chưa chạy được do giới hạn bộ nhớ. Vì thế không được diễn giải việc tăng số mặt phẳng như một cải tiến đã đo. Để dùng mạng cho phân loại có nhãn, còn phải xác định tế bào nào tương ứng nhãn nào bằng dữ liệu riêng rồi đo trên ảnh chưa dùng để xác lập ánh xạ.

## P03 · LeCun và cộng sự, Neural Computation 1(4), 1989, trang 541–551

[DOI](https://doi.org/10.1162/neco.1989.1.4.541) · [Bản scan toàn văn](https://henriquetmaia.github.io/pdf/papers/lecun1989.pdf). *Backpropagation Applied to Handwritten Zip Code Recognition*.

### Đơn vị dự đoán

[§2–3.1 và Hình 1, trang 542–543](https://henriquetmaia.github.io/pdf/papers/lecun1989.pdf#page=2) cho thấy mã bưu chính trên thư qua Buffalo, New York được nhà thầu bưu điện định vị và tách thành chữ số trước. Sau khi bỏ dấu thừa, mỗi ảnh được co theo tỷ lệ vào khung 16 × 16, chuẩn hóa mức xám về [−1, 1]. Mỗi đầu ra trong mười đầu ra tương ứng một lớp.

**Kiểm số mẫu.** 7.291 ảnh huấn luyện + 2.007 ảnh kiểm tra = 9.298 chữ số. Tác giả cảnh báo cả hai tập có mẫu mơ hồ hoặc có thể sai nhãn. Bài không nêu đủ thông tin để xác nhận người viết ở hai tập hoàn toàn tách biệt hay quy trình kiểm nhãn từng ảnh. Đây là dữ liệu chữ số bưu chính của P03, không được gán cho MNIST.

### Máy học gì, người thiết kế quyết định gì?

[§3.2–4, trang 544–547](https://henriquetmaia.github.io/pdf/papers/lecun1989.pdf#page=4). Người thiết kế chọn các vùng nhìn cục bộ, bước dịch hai điểm ảnh, cách nối các tầng và giới hạn các vị trí trong cùng bản đồ phải dùng chung bộ lọc. Mạng học hệ số bằng lan truyền ngược dựa trên sai số bình phương, cập nhật theo từng mẫu với xấp xỉ đường chéo của Hessian. Nếu cùng một hệ số xuất hiện ở nhiều vị trí, các vị trí đó cùng đóng góp vào tín hiệu điều chỉnh nó.

| Tầng | Kiểm số kết nối, tính cả bias | Số tham số tự do |
|---|---:|---:|
| H1, 12 bản đồ 8 × 8 | 768 × (25 + 1) = 19.968 | 12 × 25 + 768 = 1.068 |
| H2, 12 bản đồ 4 × 4 | 192 × (8 × 25 + 1) = 38.592 | 12 × 200 + 192 = 2.592 |
| H3, 30 nút | 30 × (192 + 1) = 5.790 | 5.790 |
| Đầu ra, 10 nút | 10 × (30 + 1) = 310 | 310 |
| Tổng tự tính | 64.660 | 9.760 |

Đây là cách kiểm lại số ở trang 546. Bias của từng vị trí ở H1, H2 được tính riêng. Nếu tưởng mỗi bộ lọc chỉ có một bias thì kết quả sai. So với việc để từng kết nối trong chính sơ đồ này có tham số riêng, số tham số độc lập thấp hơn 84,91%. Tỷ lệ ấy không phải mức giảm thời gian chạy. Bài cũng không nêu cách chọn chính xác tám bản đồ H1 cho từng bản đồ H2, một giới hạn nếu muốn tái lập nguyên trạng.

**Lưu ý hình in.** Ở bản scan được dẫn, [trang 545](https://henriquetmaia.github.io/pdf/papers/lecun1989.pdf#page=5) hiển thị đường lỗi dưới chú thích kiến trúc, còn [trang 548](https://henriquetmaia.github.io/pdf/papers/lecun1989.pdf#page=8) hiển thị sơ đồ tầng dưới chú thích đường lỗi. Dẫn theo trang và nội dung hình kèm §3.3 hoặc §5 để tránh đảo hai hình.

### Kiểm lại kết quả và mẫu số

[§5–5.1, trang 547–548](https://henriquetmaia.github.io/pdf/papers/lecun1989.pdf#page=7). 23 lượt qua tập học tương ứng 23 × 7.291 = 167.693 lượt trình bày. Các kết quả dưới đây tách số tác giả in khỏi phép tính lại.

| Mã | Kết quả | Mức kết luận |
|---|---|---|
| P03-C1 | Huấn luyện sai 10/7.291 ≈ 0,137%. Kiểm tra sai 102/2.007 ≈ 5,082%. Bản in ghi 0,14% và 5,0% | 5,082% làm tròn một chữ số thập phân là 5,1%. Giữ cả số in và số tính lại. Không đủ chứng cứ xác định nguyên nhân chênh |
| P03-C2 | Mạng kết nối đầy đủ có 40 nút ẩn được báo cáo sai 8,1% trên test. Chênh với mạng chia sẻ trọng số khoảng 3,1 điểm phần trăm theo số in | Độ sâu, cách nối và tham số cùng thay đổi. Không thể quy toàn bộ mức chênh cho chia sẻ trọng số |
| P03-C3 | Muốn giữ lỗi khoảng 1% trong các ảnh được nhận xử lý, mạng cục bộ từ chối 12,1% và mạng kết nối đầy đủ từ chối 19,4% | Tỷ lệ tự xử lý tương ứng 87,9% và 80,6%. Chênh 7,3 điểm phần trăm. Không được gọi đây là độ chính xác 99% trên toàn bộ thư |

**Tại sao điểm vận hành cần kiểm lại?** Tiêu chí chính là khoảng cách giữa hai đầu ra mạnh nhất. Tác giả cho biết dùng kết quả trên chính tập kiểm tra để đặt ngưỡng từ chối. Vì thế nếu áp ngưỡng sang thư mới thì mức lỗi 1% còn phải đo lại. Bài có theo dõi kết quả test sau mỗi lượt học, nhưng việc theo dõi không đủ chứng minh tác giả đã chọn số lượt theo test. Chú thích trang 549 nêu một mạng khác có mức từ chối 9%. Không gộp số này với P03-C3.

[§5.2–6, trang 549–550](https://henriquetmaia.github.io/pdf/papers/lecun1989.pdf#page=9) mô tả một hệ thống có camera và bộ xử lý tín hiệu số. Trên ảnh đã chuẩn hóa, riêng bộ xử lý vượt 30 chữ số/giây, còn quy trình có thu ảnh đạt 10–12 chữ số/giây. Khác biệt về phạm vi đo giải thích vì sao không thể lấy thông lượng riêng của mạng làm tốc độ xử lý toàn hệ thống.

## Từ lịch sử đến một câu hỏi có thể kiểm chứng

P03 trang 544 dẫn Fukushima khi giải thích vì sao cần giữ vị trí tương đối. Đây là một mối liên hệ văn bản cụ thể. Cùng kích thước 16 × 16 không khiến hai thí nghiệm tương đương. P04 xét độ ổn định của đáp ứng trước biến dạng trên hình mô phỏng. P03 có lớp đích cụ thể cho ảnh thực, nhưng lỗi cắt chữ có thể đã xảy ra trước khi ảnh đi vào mạng.

**Câu hỏi để truy tiếp.** Khi ngưỡng từ chối được cố định trên tập hiệu chỉnh sạch, lỗi trong số ảnh tự xử lý và tỷ lệ phải kiểm thủ công đổi ra sao nếu khung cắt lệch, nét bị mất hoặc dính nét chữ bên cạnh? Cần tách dịch chuyển còn đủ nét khỏi cắt mất thông tin. Giữ cùng chữ số gốc cho các biến thể, chia theo người viết hoặc nguồn trước khi tạo biến thể và đo cả hai đại lượng theo lớp. Nếu biến đổi làm nhãn trở nên mơ hồ, phải đánh dấu riêng ca đó. Không mặc định nhãn cũ còn đúng.

Đây là **hướng truy cứu**, chưa có bằng chứng về tính mới. Cần tìm cả nghiên cứu từ chối dự đoán, lỗi phân đoạn chữ và dịch chuyển phân phối. Nếu đã có đối chứng cùng điều kiện hoặc không thể tạo lỗi cắt sát thực tế, hạ ưu tiên hướng này.

## Nhật ký truy nguồn bổ sung

Ngày 24/12/2026, mở trực tiếp hai bản PDF P03 và P04 theo kế hoạch, sau đó lần ngược chú thích 1 và danh mục tài liệu của P04. Tra web theo thứ tự mặc định, không giới hạn thời gian. Các số dưới đây là số kết quả trả về trong từng lượt ngắn, có thể trùng giữa các lượt. Chỉ nhận các bản toàn văn đã kiểm và hồ sơ thư mục đã nêu ở trên.

| Mã lượt | Truy vấn | Số kết quả | Xử lý |
|---|---|---:|---|
| SD1 | `site:ijcai.org Fukushima 1979 self organization position invariant 291` | 6 | P04b, lấy PDF trực tiếp từ IJCAI |
| SD2 | `"MBE78-109" 福島 位置 1979 神経回路` | 8 | Chỉ truy được trích dẫn P04a |
| SD3 | `site:direct.mit.edu Backpropagation Applied to Handwritten Zip Code Recognition doi 541` | 5 | Đối chiếu DOI P03 qua chuyển hướng đến MIT Press, bản đọc là scan đã dẫn |
| SD4 | `site:link.springer.com Fukushima 1980 Neocognitron 193` | 12 | Đối chiếu P04 bằng DOI và Crossref |
| SD5 | `福島邦彦 位置ずれに影響されない パターン認識 神経回路 1979 研究会 MBE 109` | 11 | Đọc hồ sơ IEICE và NDL, tách khỏi P04a |
| SD6 | `福島邦彦 "MBE78-109" 自己組織化 位置ずれ 福島 1979 ネオコグニトロン pdf` | 8 | Không tìm được bản kỹ thuật gốc mới |
| SD7 | `"MBE78-109" ネオコグニトロン site:ieice.org OR site:ndlsearch.ndl.go.jp OR site:cir.nii.ac.jp` | 0 | Không có kết quả |

Bản in tại MIT Press trả HTTP 403 khi kiểm liên kết, truy vấn Crossref P03 trả 429. Bản scan P03 mở được đủ 11 trang. Bài P04 đọc từ Princeton đủ 10 trang, P04b từ IJCAI đủ 3 trang. Chưa tái lập thí nghiệm.
