# Máy tính học nhận diện ảnh từ đâu?

**Bản tổng hợp D1–D2 · 24/12/2026.** [Phương pháp đọc](protocol.md) · [Tra số liệu](evidence.csv) · [Truy cứu khoảng trống](gaps.md)

Hãy thử đọc số 7 viết tay hơi nghiêng. Có ba việc khác nhau. Máy phải lấy mẫu để nét xiên không biến mất. Nó phải giữ được quan hệ giữa nét ngang và nét xiên khi chữ dịch sang một bên. Cuối cùng, nó phải học được bằng chứng nào đủ để chọn 7 thay vì 1. Ba việc này giải thích vì sao lịch sử phân loại ảnh cần đi cùng lịch sử tạo dữ liệu.

## 1. Từ một bức ảnh đến một dãy số

Ở SEAC, ảnh đặt trên trống quay. Cảm biến đo ánh sáng, ngưỡng biến phép đo thành bit và máy lưu một lưới điểm. Với bước 0,25 mm trên cạnh 44 mm, ảnh nhị phân 176 × 176 chiếm 704 từ nhớ 44 bit. Con số này giải thích một quyết định cụ thể. Khi đếm vùng riêng rẽ, nhóm nén ngang ảnh để bớt tốn bộ nhớ. Từ đây kích thước vùng chỉ còn xấp xỉ.

Máy có thể đếm bit đen, lần theo vùng, dịch hình về tâm hoặc dùng cửa sổ 3 × 3 để tìm biên. Việc nhìn một vùng nhỏ đã xuất hiện trước khi máy học trọng số của bộ lọc. Ở Hình 5, vật tỏa tia và vòng kín cùng cho số đo 142. Nếu chỉ lưu diện tích, không bộ phân loại nào khôi phục được sự khác biệt đó từ một giá trị duy nhất. [P01, hình và phép tính](origins.md)

## 2. Nhãn xuất hiện ở bước dạy máy

Trong bài năm 1959, người dạy cho máy xem ký tự đã biết tên. Một cặp cảm biến có bốn trạng thái 00, 01, 10, 11. Máy lưu trạng thái từng gặp theo lớp. Khi ảnh mới đến, nó tra trạng thái hiện tại của từng cặp và cộng điểm cho các lớp đã từng có trạng thái ấy. Ý tưởng ở đây là một ký tự mới vẫn có thể chia sẻ nhiều bằng chứng với mẫu cũ dù không trùng toàn bộ điểm ảnh.

Cách ghép điểm có tác dụng khác nhau tùy cách tích lũy mẫu. Từ từng điểm sang cặp điểm, tỷ lệ đúng giảm 2,11 điểm khi học từng bộ riêng nhưng tăng 21,21 điểm khi học chung năm bộ. Cả hai cách mã hóa có thể dùng cùng số bit cho một bảng. Chưa đủ căn cứ quy chênh lệch cho riêng dung lượng. [P02, Hình 6–7](origins.md)

**Một lựa chọn khác là giữ mẫu.** Với 1-NN, ảnh mới lấy nhãn của mẫu gần nhất theo khoảng cách đã chọn. Điểm yếu nằm ở nghĩa của chữ “gần”. Dịch một nét có thể làm nhiều pixel khác nhau ngay cả khi nhãn giữ nguyên. Kết quả lý thuyết của Cover và Hart áp dụng dưới điều kiện của họ khi số mẫu tăng. Nó không bảo đảm ảnh gần nhất theo pixel sẽ đúng ở một bộ dữ liệu hữu hạn. [P05, ví dụ giải tích](datasets.md)

## 3. Vì sao học bộ lọc theo tầng?

Có hai cách xử lý chữ bị lệch. Ta căn ảnh trước khi so, hoặc cho bộ dò tìm cùng một nét ở nhiều vị trí rồi kết hợp đáp ứng. Cách sau giảm nhu cầu viết một quy tắc căn thật chính xác cho mọi hình. Nhưng gộp quá nhiều có thể làm mất vị trí tương đối của nét.

| Bản gốc | Cách học | Điều kết quả thực sự cho biết |
|---|---|---|
| [Fukushima 1979](https://ijcai.org/proceedings/1979/0066.pdf), 1980 | Tế bào S dò đặc trưng, C gộp đáp ứng lân cận. Các tầng tự tổ chức qua trình bày mẫu | Hình minh họa đáp ứng với dịch chuyển. Hình lặp lại giữa hai bản, thiếu mẫu số để báo accuracy quần thể |
| LeCun 1989 | Ràng buộc các vị trí cùng dùng một bộ trọng số, dùng sai số nhãn để cập nhật chúng | 64.660 kết nối nhưng 9.760 tham số tự do. Sai 102/2.007 chữ số đã tách. Muốn giảm lỗi trên phần nhận xử lý phải tính cả tỷ lệ từ chối |
| LeCun 1998 | Huấn luyện LeNet-5 và so nhiều phương pháp trên MNIST | Cùng họ k-NN, chỉnh nghiêng và cắt khung đã làm lỗi từ 5% xuống 2,4%. Tiền xử lý là một phần của hệ thống so sánh |

Đọc [P04b, P04, P03](digits.md) để kiểm mốc 1979, các tầng mạng, số tham số, số lỗi và cách chọn ngưỡng. Đọc [P08](datasets.md) để thấy khác biệt giữa USPS với MNIST. Không lấy lỗi 1989 trừ lỗi 1998 làm lợi ích của kiến trúc vì dữ liệu, quy trình và đầu ra đã thay đổi.

## 4. Từ ký tự sang ảnh tự nhiên

Với ảnh đời thường, một người có thể đang cầm điện thoại. Ai quyết định nhãn đích? Nếu mô hình học nhận mặt người giỏi hơn, lỗi chung có thể giảm ngay khi ảnh điện thoại bị gán nhầm nhiều hơn.

Ở P06, người thiết kế chọn cách tìm điểm đặc trưng, tạo từ điển các mẫu cục bộ, đếm chúng trong ảnh rồi học quy tắc phân lớp. Đổi Naïve Bayes sang SVM tuyến tính với cùng kích thước từ điển, lỗi chung tác giả báo giảm 28% xuống 15%. Riêng điện thoại, tỷ lệ nhận đúng giảm từ 70% xuống 55%. Tỷ lệ bị đoán thành mặt người tăng từ 4% lên 34%. Đây là ví dụ thực chứng cho thấy chọn bằng lỗi chung có thể đi ngược mục tiêu bảo vệ một lớp.

Ở P07, ImageNet tổ chức ảnh theo nghĩa từ và dùng người xác nhận đối tượng có mặt. Nhãn một giống chó cũng cho biết ảnh chứa chó. Vì vậy phải xác định ta đang chấm đúng giống, đúng nhóm hay đúng sự hiện diện. Quy mô cả kho không phải quy mô mọi thí nghiệm. [P06–P08, bảng dữ liệu và giới hạn](datasets.md)

## 5. Kết luận để chuyển bước

- Nhãn đã được dùng từ hệ thống học mẫu sớm. Điểm quan trọng ở CNN có giám sát là dùng lỗi cuối để học bộ lọc dùng chung trong mạng nhiều tầng.
- Cần giữ riêng ba câu hỏi về thông tin được lưu, luật gán nhãn và phép đo dùng chọn hệ thống. Cải thiện ở một bước chưa chứng minh bước khác tốt hơn.
- Dấu hiệu cần kiểm tiếp là chênh lệch giữa **điểm dùng chọn** và **kết quả cần bảo vệ**. Trong [phân tích VIBES](gaps.md), 39 mô hình cùng đứng đầu theo một phép đo nhưng điểm kiểm tra còn cách nhau tới 4,62 điểm. Đó là bằng chứng về đồng hạng trên điểm chung. Câu hỏi về lớp yếu nhất vẫn cần dự đoán chi tiết.

Phần lịch sử ở đây kết thúc tại bước hình thành kho ảnh quy mô lớn. Các nghiên cứu mới hơn chỉ được dùng để tìm tiền lệ cho gap. Việc đánh giá đầy đủ các thế hệ CNN, Transformer và mô hình học trước nằm trong D3.
