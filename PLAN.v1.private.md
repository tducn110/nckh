<!-- trustmebro -->
# Kế hoạch phân tích phân loại ảnh có nhãn cho buổi báo cáo 29/12/2026

**Bản nháp ngày 24/12. Tất cả các phần đang chờ Đức duyệt.** Giờ Việt Nam. Mốc giờ lấy từ tab Công việc, là hạn đề xuất. Duyệt từng mã L độc lập hoặc duyệt theo cụm ở cuối. Duyệt cách làm chưa có nghĩa là đồng ý với kết luận.

## Đọc trước trong hai phút

Đức phụ trách bản nền từ đầu đến cuối. Bắt đầu ở L01 bằng câu “một ảnh đã cắt chứa đúng một chữ số, máy phải chọn một nhãn từ 0 đến 9”. Sau đó mở tab MNIST, dòng 8 và 15. Một bảng đủ để tập tách hai câu hỏi.

| Câu hỏi | Giữ gì, đổi gì? | Phép đọc thử từ Sheet | Có thể kết luận đến đâu? |
|---|---|---|---|
| Ảnh được mô tả bằng gì? | Giữ 60.000 ảnh train và họ SVM, đổi pixel sang scattering bậc tối đa 2 (S2) | 1,40% − 0,43% = 0,97 điểm phần trăm lỗi giảm | S2 có lợi trong cấu hình này. Ở 300 ảnh, S1 lỗi 8,0%, cao hơn Fourier 7,4%. |
| Ai quyết định nhãn? | Giữ S2, so hai quy trình affine và SVM | Lỗi affine trừ SVM ở 300 ảnh là 4,70% − 5,60% = −0,90 điểm. Ở 60.000 ảnh là 0,70% − 0,43% = +0,27 điểm. | Thứ hạng đổi. Chuẩn hóa cũng khác, nên chưa tách được tác động riêng của số mẫu. |

Đây là ví dụ đọc số trong bảng phân công, chờ kiểm lại P01 §4.2, Bảng 4 và phương trình 19. Bảng này không đo dung lượng hoặc recall từng lớp. Muốn đi đến đề tài nghiên cứu cần thêm phép so thứ ba ở L07.

## 0. Căn cứ và lựa chọn cần duyệt

| Vấn đề | Nguồn và điểm khác nhau | Đề xuất |
|---|---|---|
| Hướng chính | Bản rà soát trước đây (không có trong workspace hiện tại) §4 ưu tiên độ tin cậy xác suất trên LAION-C. Tab Lead dòng 13 và Tổng hợp dòng 8 hỏi về nén kho, nhãn và recall. | Theo phân công cho buổi 29/12. Giữ LAION-C làm nhánh riêng, chỉ mở lại nếu mục tiêu chuyển sang xác suất dự đoán. |
| Lịch sử | Yêu cầu cá nhân đi từ số hóa ảnh tới hiện tại. L03 yêu cầu tối thiểu bốn mốc. | Viết tuyến đầy đủ trong phụ lục. Thân bài giữ các bước đổi cách biểu diễn, quyết định và chi phí. |
| Trách nhiệm | Tiến độ dòng 16–20 yêu cầu Lead khóa bản riêng trước A05/B05. | Đức viết cả hai phần. A và B kiểm độc lập. Chỉ đối chiếu sau L08. |
| Bằng chứng | Sheet có số V4 làm tròn. Repo hiện chỉ có bản rà soát, thiếu runs.csv. | Dùng V4 để đặt câu hỏi. Chưa dùng làm kết quả kiểm định. Chưa chạy mô hình cho buổi tổng quan. |

## 1. Mục tiêu và sản phẩm

Đến 26/12 có bản nền tự đứng được. Đến 29/12 trình bày được vì sao cùng ảnh nhưng đổi biểu diễn hoặc luật phân lớp có thể đổi kết quả, rồi bảo vệ một câu hỏi có thể bác bỏ. Nếu công trình trước đã trả lời, báo cáo lý do loại.

Đầu ra đề xuất gồm bản nền ở `research/lead-review.md` có phụ lục phiếu đọc và lịch sử, bản ghép ở `research/synthesis.md`, bản trình bày kèm bản ngoại tuyến và biên bản. Đường dẫn bản nền tại L08 phải trỏ đúng phiên bản đã khóa. Giữ dữ liệu nhóm chưa công bố trong tài liệu nội bộ.

## 2. Cách phân tích từng bài

Mỗi phiếu LP1–LP5 tương ứng P01–P05, theo Lead dòng 21–26. Ghi tác giả, năm, URL, phiên bản, trang/bảng, dữ liệu và cách chia, đầu vào, biểu diễn, luật quyết định, biến giữ cố định, biến thay đổi, kết quả có đơn vị, giới hạn và một câu được phép viết. Ghi rõ đã đọc toàn văn, một mục hay chỉ abstract. P06 và bài mới dùng cùng cấu trúc.

Với từng kết luận, viết theo thứ tự **vấn đề → cách xử lý → phép so sánh → số liệu → ngoại lệ → câu hỏi còn lại**. Ví dụ hai ảnh nhị phân 10/10 và 11/00 đều có hai điểm sáng. Histogram đếm mức sáng giống nhau dù một vạch dọc, một vạch ngang. Nếu nhãn là hướng, bộ phân loại chỉ nhận histogram không thể gán đúng cả hai. Đây là mất thông tin ở khâu biểu diễn.

## 3. Câu hỏi nghiên cứu và cách bác bỏ

- **RQ1** Khi giữ cùng họ phân loại, thay đặc trưng nào giúp giảm lỗi và tín hiệu nào có thể mất?
- **RQ2** Khi giữ biểu diễn, thứ hạng hai quy trình đổi ở những cỡ mẫu nào? Khác biệt nào còn gây nhiễu?
- **RQ3** Với cùng ngân sách nhãn xác minh, khi nào chọn cả số mẫu và số chiều (Joint) tiết kiệm thêm dung lượng so với chỉ chọn số chiều (Dim) mà mọi lớp vẫn đạt yêu cầu trên ảnh độc lập?

### Phép kiểm đề xuất cho RQ3 nếu được duyệt nghiên cứu tiếp

1. Cố định bộ trích xuất, luật phân loại, kiểu số, khoảng cách, tập chia và ngân sách nhãn. So kho gốc, chỉ giảm mẫu, Dim và Joint. Phân biệt chọn mẫu thật với học điểm đại diện mới.
2. Chia theo nguồn ảnh trước khi học. Học phép chiếu trên train. Dùng tập chọn để hỏi nhãn và chọn cấu hình. Khóa cấu hình trước khi đánh giá trên tập độc lập. Tách nhãn dùng chọn khỏi nhãn test. Không tính lại nhiều lần cùng một nhãn đã biết.
3. Đếm byte của vector, nhãn, phép chiếu, chỉ mục và các thành phần riêng cần để dự đoán. Báo riêng phần dùng chung. Mức giảm bằng 100 × (1 − byte cấu hình / byte gốc). So Joint trừ Dim theo điểm phần trăm trên cùng lần chia.
4. Recall lớp c bằng số ảnh lớp c đoán đúng chia số ảnh thật thuộc lớp c. So với kho gốc trên cùng tập. Tạm dùng ngưỡng giảm tối đa 5 điểm mỗi lớp theo ví dụ V4, chờ GV3. Lớp thiếu ảnh kiểm ghi chưa đánh giá được. Báo cả số lần đạt trên tổng số lần, kể cả lượt không tìm được cấu hình.
5. Giả thuyết ứng viên cho từng bộ dữ liệu là Joint tiết kiệm thêm khi cả hai đạt, với tỷ lệ đạt không thấp hơn Dim ở cùng ngân sách. Loại lợi thế thực dụng nếu không tiết kiệm thêm hoặc tỷ lệ đạt giảm. Nếu thiếu cặp cùng đạt, ghi chưa đủ dữ liệu. Chốt mức tiết kiệm đáng dùng với GV2 trước khi xem test.

**Vì sao cần kiểm lại?** Tab MNIST dòng 29–35 ghi Fashion-MNIST giảm thêm 0,00 điểm nhưng tốn thêm 52,6 nhãn trung bình. Trên ba bộ, chênh lệch là +1,66 điểm, +58,6 nhãn và 11/15 so với 13/15 lượt đạt. Chi phí nhãn khác nhau nên chưa trả lời được RQ3. Không suy ra ý nghĩa thống kê từ các trung bình này.

## 4. Dữ liệu và điều kiện làm việc

Buổi tổng quan dùng bài gốc, Sheet và phép tính tay. Nếu chuyển sang thực nghiệm, lưu phiên bản dữ liệu, ID ảnh theo tập, seed, ngân sách, cấu hình, thiết bị, commit và số đếm từng lớp cho từng lần chạy. Giữ nguyên các tập đã khóa. Chỉ so tốc độ khi biết thiết bị, batch và cách đo.

## 5. Lịch duyệt từng việc của Đức

| Mã và hạn | Làm và viết gì? | Bằng chứng đủ để duyệt |
|---|---|---|
| L01 · 24/12 10:00 | Viết định nghĩa một ảnh, một nhãn, tập lớp và lỗi trên mỗi ảnh. Xử lý ảnh hai loài chim khi chưa có quy tắc chọn loài chính. | Một ví dụ nhận, một ví dụ loại. Phân biệt đa nhãn, phân vùng, phân cụm. Nếu dùng SUP, chỉ rõ bước ánh xạ cụm sang nhãn. |
| L02 · 24/12 14:00 | Dùng truy vấn tab Nguồn dòng 17, 22, 23 trên Scholar và arXiv. Truy tài liệu tham khảo và bài trích dẫn. Ghi ngày, truy vấn, URL, lý do chọn hoặc loại. | Có ít nhất một bài loại có lý do. Gộp bản in và preprint, tách ảnh thật và mô phỏng. Dùng Medium để tìm từ khóa, kiểm claim ở bài gốc. |
| L03 · 24/12 20:00 | Dựng bảng vấn đề cũ, dữ liệu, thuật toán, chi phí mới, nguồn. Từ SEAC, nhận dạng mẫu, Neocognitron tới CNN học bộ lọc cục bộ dùng chung trọng số. Nối ImageNet, AlexNet, ResNet, ViT và đặc trưng học sẵn. | Đặt P02, P01, P03, P04, P05 theo năm, thêm một bài gần đây. Giải thích vì sao CNN giảm công thiết kế đặc trưng và cần dữ liệu, tính toán. Tách matching, detection và phân loại. |
| L04 · 25/12 10:00 | Lập bảng mã lớp, hạng mờ, °C nếu có, byte tương ứng định danh, thứ bậc, khoảng, tỷ lệ. Vẽ sơ đồ chia tập, học PCA trên train rồi áp dụng cho các tập còn lại. | Bác phép trừ mã nhãn và chỉ ra rò rỉ khi học PCA trên test. Nêu cách nhóm ảnh cùng nguồn. |
| L05 · 25/12 14:00 | Tự viết bảng pixel, Fourier, S1, S2, vector CNN P03 §3.1 không tăng cường. Phân biệt chọn cột và tạo trục PCA. | Kiểm hai phép so ở phần mở đầu về biểu diễn, ví dụ mất vị trí và giới hạn khi chuyển sang ảnh tự nhiên. |
| L06 · 25/12 20:00 | So 3-NN bỏ phiếu, SVM học biên, affine chọn sai số chiếu nhỏ. Ghi thứ học, thứ lưu và cách dự đoán. | Kiểm dấu hai chênh lệch ở 300 và 60.000 ảnh. Kiểm P02 nguồn [63]. Tách huấn luyện, byte lưu, RAM và độ trễ. |
| L07 · 26/12 12:00 | Đọc ProtoNN P04 và CODA P05. Lập bảng tiền lệ theo chọn mẫu, phép chiếu, chọn mô hình, nhãn hỏi, byte, recall từng lớp và test độc lập. | Có bài gần nhất, vị trí chứng cứ, điểm trùng, điểm chưa rõ, một giả thuyết và điều kiện loại. Nếu cùng câu hỏi đã có lời giải, bỏ tuyên bố mới. |
| L08 · 26/12 19:30 | Khóa L01–L07 kèm phiếu đọc, ghi giờ và liên kết phiên bản. | Mỗi kết luận chính có nguồn và vị trí. Bản nền đọc được khi chưa có cả A và B. |
| L09 · 27/12 20:00 | Đối chiếu A05/B05 theo Q1–Q8 ở Tổng hợp dòng 11–18. Ghi câu cũ, chứng cứ, câu sửa và lý do. | Mỗi dòng có quyết định giữ, sửa, bỏ hoặc để mở. Ghi nhánh chưa nhận. Chọn tối đa ba bất đồng. |
| L10 · 28/12 20:00 | Họp 30 phút gồm 5 phút chọn vấn đề, 10 phút nghe hai phản ví dụ, 10 phút kiểm nguồn, 5 phút chốt. | Biên bản có kết luận hoặc điểm mở, người sửa, hạn và vị trí. Chỉ ghi điều thực tế đã thảo luận. |
| L11 · 29/12 09:00 | Mở thử bản trình bày và bản ngoại tuyến. Chuẩn bị GV1–GV3 về đơn vị dự đoán, ưu tiên tài nguyên, lớp và ngưỡng cần bảo vệ. | Mỗi ví dụ có nguồn. 09:00 là giờ chuẩn bị đề xuất. Ghi phản hồi sau buổi báo cáo. |

### Hai phần kiểm độc lập, cùng hạn bàn giao 26/12 lúc 20:00

- **A01–A05** chọn P01 và P03, dựng ví dụ hai vạch, tính chênh lệch khi giữ SVM, so bộ lọc cố định với CNN học sẵn, nộp một trang ở A đặc trưng dòng 22.
- **B01–B05** kiểm P01 và P02, minh họa ba láng giềng M/N/N, kiểm đảo thứ hạng, tra chi phí với P04, nộp một trang ở B phân loại dòng 22.
- Mỗi trang gồm đoạn 120–180 từ, bảng, hai nguồn có vị trí, phản ví dụ và câu đề nghị sửa. Không cần slide riêng.

## 6. Bố cục trình bày

| Phần | Việc tạo nội dung | Hình hoặc bảng |
|---|---|---|
| 1. Máy phải đoán gì và tìm tài liệu ra sao? | L01–L02 | Ảnh nhận và loại, tiêu chí chọn bài |
| 2. Vì sao cách làm thay đổi? | L03–L04 | Lịch sử và sơ đồ chia tập |
| 3. Đổi đặc trưng hay đổi luật quyết định? | L05–L06, L09 | Hai vạch, hai phép so MNIST |
| 4. Khi nào nén thêm đáng làm? | L07–L09 | Ma trận tiền lệ và phản ví dụ V4 |
| 5. Cần giảng viên chốt gì? | L10–L11 | GV1–GV3 |

## 7. Rủi ro và cách xử lý

| Dấu hiệu | Cách xử lý |
|---|---|
| Hạn đầu đã qua nhưng Sheet chưa cập nhật | Kiểm chứng cứ L01–L02 trước khi viết L03. Không suy trạng thái thực từ ô trống. |
| Thiếu toàn văn hoặc số liệu gốc | Ghi phần đã đọc. Loại con số không truy được. Thiếu runs.csv thì giữ V4 ở mức minh họa. |
| Trùng nghiên cứu trước | Kiểm cả prototype selection, instance selection, joint projection, class-wise recall và label-efficient model selection. Phân biệt bài không báo cáo với bài chưa đọc. |
| A hoặc B trễ | Giữ bản khóa, đánh dấu luận điểm thiếu đối chiếu và mở lại đúng phần liên quan. |

## 8. Duyệt và thay đổi

| Cụm | Quyết định cần duyệt | Trạng thái |
|---|---|---|
| D1 · L01–L02 | Một nhãn mỗi ảnh và cách chọn nguồn | Chờ duyệt |
| D2 · L03–L04 | Tuyến lịch sử, dữ liệu và cách chia tập | Chờ duyệt |
| D3 · L05–L06 | Hai phép đối chứng MNIST | Chờ duyệt |
| D4 · L07 | Ưu tiên Dim và Joint, điều kiện bác bỏ | Chờ duyệt |
| D5 · L08–L11 | Khóa bản nền, đối chiếu và trình bày | Chờ duyệt |

Chưa có thay đổi được phê duyệt. Có thể phản hồi theo cụm hoặc mã riêng, ví dụ “Duyệt L01, sửa L02 để thêm tiêu chí loại bài chỉ có abstract”.
