# Từ tín hiệu quang điện tới nhãn ký tự

**D1.3, D2.1–D2.3 · 24/12/2026.** Đã đọc trực tiếp toàn bộ hai bản quét, gồm cả hình, bảng và phần thảo luận. Mã P01 và P02 theo [kế hoạch](../PLAN.md). Các phép quy đổi và suy luận dưới đây được tách khỏi số tác giả công bố.

**Khi nào máy bắt đầu phân loại?** Hãy nhìn chỗ xuất hiện tên lớp. Trong bước quét của P01, giá trị 1 chỉ có nghĩa là điểm đủ tối. Trong bảng nhớ của P02, giá trị 1 ở cột I cho biết máy đã thấy tổ hợp điểm đó trong một mẫu được dạy là chữ I. Đến bước dự đoán, máy cộng các bằng chứng cho từng tên lớp rồi chọn điểm cao nhất. Như vậy P02 đã học có giám sát. Đây là hai mốc minh họa, chưa đủ căn cứ để nhận định ai là người đầu tiên.

| Câu hỏi | P01 · Kirsch và cộng sự | P02 · Bledsoe và Browning |
|---|---|---|
| Đầu vào | Ảnh vật lý trên trống quay, ngưỡng sáng đặt được | Ký tự chiếu lên lưới cảm biến 10 × 15 |
| Con người chọn gì? | Bước quét, ngưỡng và chuỗi thao tác theo mục tiêu | Cách chia nhóm cảm biến, bộ ký tự, mẫu có nhãn và luật chấm điểm |
| Máy ghi gì? | Ma trận nhị phân của ảnh đang xử lý | Trạng thái từng nhóm đã gặp khi học mỗi lớp |
| Kết quả | Ảnh đã biến đổi hoặc số đo như số vùng và diện tích | Điểm từng lớp, nhãn thắng. Có biến thể dùng thêm từ điển |
| Hạn chế ảnh hưởng đến việc so sánh | Không có tập train/test phân lớp | Có tỷ lệ nhận dạng theo cấu hình nhưng thiếu hồ sơ tách người viết để kiểm khả năng khái quát |

## P01 · Ảnh trở thành dữ liệu như thế nào?

R. A. Kirsch, L. Cahn, C. Ray và G. H. Urban, *Experiments in Processing Pictorial Information with a Digital Computer*, tr. 221–229, [DOI](https://doi.org/10.1145/1457720.1457763) · [Toàn văn NIST, 9 trang](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=821692).

### Đọc đúng mốc thời gian

| Mốc | Chứng cứ | Cách dùng |
|---|---|---|
| 11/1956 | [Tr. 222, §II.C](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=821692#page=2) | Thời điểm nối máy quét vào SEAC lần đầu theo tác giả |
| 12/1957 | [Đầu bản in](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=821692#page=1) và [trường event của Crossref](https://api.crossref.org/works/10.1145/1457720.1457763) | Hội nghị Eastern Joint Computer Conference, Washington, D.C. |
| 1958 | [Crossref, trường published](https://api.crossref.org/works/10.1145/1457720.1457763) | Năm xuất bản trong dữ liệu DOI |
| 01/01/1960 | [NIST, trường Published](https://www.nist.gov/publications/experiments-processing-pictorial-information-digital-computer) | Năm theo hồ sơ NIST. Mục này ghi riêng Kirsch và dùng “with Processing” trong tựa. Khi dẫn bài gốc dùng bốn tác giả và tựa trên bản in |

Trong lịch sử có thể viết “tại hội nghị năm 1957, Kirsch và cộng sự mô tả…”. Chưa có căn cứ ở ba nguồn này để giải thích vì sao hai trường xuất bản khác nhau. Đếm một công trình.

### Từ ảnh giấy đến phép tính

Ở [§I–II, Hình 1–3](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=821692#page=2), vấn đề đặt ra là giảm phần việc người phải nhìn ảnh rồi mô tả lại để nhập máy. Nhóm gắn thêm thiết bị quét và hiển thị cho máy tính đa dụng SEAC.

1. Gắn ảnh lên trống. Khi trống quay, đầu thu di chuyển dọc trục. Mỗi bước đo ánh sáng phản xạ từ một ô vuông cạnh 0,25 mm.
2. So tín hiệu với ngưỡng đặt bằng tay. Ô tối dưới ngưỡng cho bit 1, ô đủ sáng cho bit 0. Đây là hai quyết định khác nhau, lấy mẫu ở đâu và giữ bao nhiêu mức sáng.
3. SEAC lưu các bit. Khi hiển thị, chương trình chuyển vị trí bit 1 thành tọa độ chấm trên màn hình. Ở Hình 3, tác giả thay đổi ngưỡng trong một lần quét để mật độ chấm gợi cảm giác mức xám. Một lựa chọn khác là quét nhiều lần với ngưỡng khác nhau.

**Kiểm số tại tr. 222–223.** 44 / 0,25 = 176 ô mỗi cạnh. Tổng là 176² = 30.976 bit = 704 từ nhớ với 44 bit dữ liệu mỗi từ. Quy đổi theo byte 8 bit là 3.872 byte nếu đóng gói liên tục. So với 1.500 từ nhớ ở cấu hình mô tả, riêng ảnh chiếm xấp xỉ 46,9%. Đây là phép tính từ dữ liệu bài báo, chưa gồm chương trình hay biến trung gian. Quét cả ảnh mất khoảng 25 giây. [Phần hỏi đáp tr. 229](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=821692#page=9) báo khoảng 30 giây cho tính tổng diện tích, một đến ba phút hoặc lâu hơn cho đếm vùng tùy ảnh. Các thời gian này đo những thao tác khác nhau trên SEAC.

### Những thuật toán đã thật sự chạy

| Thao tác | Cơ chế và bằng chứng | Điều cần giữ khi diễn giải |
|---|---|---|
| Đếm diện tích và vùng đen | [Tr. 224–225, Hình 4–5](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=821692#page=4). Đếm bit đen cho tổng diện tích. Để tách vùng, tìm một điểm đen, lần theo vùng, đếm và xóa điểm đã xử lý rồi tìm vùng kế tiếp | Do giới hạn bộ nhớ, thuật toán tách vùng nén ngang theo hệ số 4. Diện tích ở Hình 5 là xấp xỉ và chưa hiệu chỉnh. Bộ đếm khác giữ độ phân giải đầy đủ mới ở mức kế hoạch |
| Căn giữa | [Tr. 225, Hình 6](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=821692#page=5). Tính trọng tâm rồi tịnh tiến hình chữ L | Giảm khác biệt vị trí bằng quy tắc được lập trình sẵn |
| Lấy biên | [Hình 7–8](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=821692#page=5). Xét cửa sổ 3 × 3. Nếu cả chín điểm đều đen, xóa điểm giữa. Điểm đen cạnh vùng trắng còn lại tạo biên | Lặp lấy biên và đảo màu có thể làm hạt bụi lớn lên đến khi dính vào chữ. Không suy ra càng lặp càng tốt |
| Thử với nhiễu | [Tr. 226, Hình 9–10](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=821692#page=6). Thêm nhiễu vào chữ P rồi lặp phép biến đổi 50 lần | Tác giả còn nhận ra hình. Đây là quan sát thị giác trên ví dụ, chưa đo độ chính xác máy trên nhiều ảnh |

**Phản ví dụ D2.3 lấy trực tiếp từ Hình 5.** Vật số 3 có các tia tỏa ra ngoài, vật số 8 là một vòng kín. Cả hai cùng có số đo 142 sau bước nén. Nếu nhãn cần phân biệt hai hình này mà bộ phân loại chỉ nhận một số diện tích, một hàm quyết định cố định buộc trả cùng kết quả cho cả hai. Có thể mất thông tin từ lúc thu và nén ảnh hoặc khi gộp thành một số. Bảng chưa tách được phần mất mát ở mỗi bước.

**Điểm dừng của chứng cứ.** [§III–VI, tr. 226–229](https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=821692#page=6) phân biệt phân tích, biến đổi và mô phỏng. Trong bài toán ảnh hàng không, hai bước tìm vùng tương ứng và căn chỉnh đã làm xong, bước tạo kết quả địa hình còn thiếu. Mô phỏng nhận dạng ký tự theo điểm khóa còn ở mức đề xuất. Bài không báo điểm đúng/sai trên tập nhãn độc lập. Không dùng P01 để xếp hạng bộ phân loại.

## P02 · Gán nhãn trước thời CNN dùng lan truyền ngược

W. W. Bledsoe và I. Browning, *Pattern Recognition and Reading by Machine*, Eastern Joint Computer Conference 1959, tr. 225–232, [DOI](https://doi.org/10.1145/1460299.1460326) · [Crossref](https://api.crossref.org/works/10.1145%2F1460299.1460326) · [Bản quét toàn văn, 8 trang](https://haralick.org/ML/pattern_recognition_and_reading_by_machine.pdf).

### Học chữ I và đọc một ký tự chưa thấy

Theo [tr. 225–227, Hình 1–4](https://haralick.org/ML/pattern_recognition_and_reading_by_machine.pdf#page=2), lưới có 150 vị trí nhị phân, chia ngẫu nhiên thành 75 cặp không trùng vị trí. Mỗi cặp có bốn trạng thái 00, 01, 10, 11. Mỗi trạng thái của mỗi cặp trỏ tới một từ nhớ 36 bit. Mỗi bit chỉ một lớp trong bảng ký tự do người thiết kế quy định.

1. **Dạy.** Ở Hình 1b, cặp thứ nhất thấy hai điểm tối nên đọc 11, cặp thứ hai thấy hai điểm sáng nên đọc 00. Biết nhãn là I, chương trình đặt bit thứ 19 bằng 1 trong hai từ được chọn và làm tương tự cho 73 cặp còn lại.
2. **Dạy tiếp.** Khi I lệch sang bên, cặp thứ nhất có thể đọc 00. Ghi thêm 00 cho I và vẫn giữ dấu đã gặp 11. Trong phiên bản cơ bản, lặp lại một trạng thái đã gặp không tăng trọng số của nó.
3. **Đọc.** Ảnh mới chọn 75 từ nhớ. Với từng lớp, cộng các bit ở cột tương ứng trên 75 từ. Điểm nằm từ 0 đến 75. Chọn lớp cao nhất, nếu hòa thì quy tắc gốc chọn tùy ý một lớp đồng hạng. Không diễn giải 60/75 là xác suất đúng 80%.

**Tại sao có thể nhận cả mẫu chưa trùng hệt?** Mỗi cặp chỉ cần khớp trạng thái từng gặp ở một mẫu cùng lớp. Các cặp khớp có thể đến từ nhiều mẫu. Cơ chế này cũng giải thích thất bại khi quá nhiều trạng thái đã được đánh dấu cho nhiều lớp. Nếu mọi cặp đều đã gặp đủ bốn trạng thái của mọi lớp thì mọi ảnh đều cho mọi lớp 75 điểm.

### Phép so đáng giữ lại nhất

Ở [tr. 228, Hình 6–7 và đoạn ngay dưới hình](https://haralick.org/ML/pattern_recognition_and_reading_by_machine.pdf#page=4), nhóm tác giả đổi số điểm trong một nhóm từ một sang hai trên chữ in tay rời. Một “alphabet” là một bộ mẫu ký tự. Cột cuối dưới đây là phép trừ lại từ tỷ lệ nhận đúng được in trong bài.

| Cách học năm bộ mẫu | Từng điểm, n = 1 | Từng cặp, n = 2 | n = 2 trừ n = 1 |
|---|---:|---:|---:|
| Học riêng từng bộ, báo trung bình | 56,12% | 54,01% | −2,11 điểm phần trăm |
| Học chung cả năm bộ | 46,42% | 67,63% | +21,21 điểm phần trăm |

**Kiểm dung lượng.** Theo [công thức tr. 228–229](https://haralick.org/ML/pattern_recognition_and_reading_by_machine.pdf#page=5), nhóm rời nhau trên 150 cảm biến hai trạng thái và 36 lớp cần `2^n × (150/n) × 36` bit trong bảng nhớ. Với n = 1 và n = 2 đều là 10.800 bit cho một bảng. Đây là dung lượng lý thuyết của bảng, chưa tính mô tả cách ghép điểm, chương trình, RAM tạm hay thời gian.

**Diễn giải.** Đổi từ điểm đơn sang cặp thay đổi quan hệ không gian mà bảng có thể lưu. Khi mẫu thay đổi vị trí, mỗi điểm đơn có thể đã thấy cả sáng và tối, trong khi cặp vẫn còn tổ hợp chưa xuất hiện. Dấu chênh lệch đảo theo cách học. Bài chưa chứng minh cơ chế bão hòa giải thích toàn bộ chênh lệch. Không có đủ thông tin về số người viết, phân tách theo người, kết quả từng ảnh và độ bất định của phép so để kết luận hiệu ứng trên người viết mới.

### Ba chi tiết dễ bị bỏ sót nếu chỉ đọc tóm tắt

- [Tr. 229–230, Bảng I–II](https://haralick.org/ML/pattern_recognition_and_reading_by_machine.pdf#page=6). Nhóm thử nhiều cách xử lý vị trí, kể cả dịch ảnh qua nhiều vị trí rồi lấy điểm cao nhất. Điều này tăng số lần tính. Với chữ viết liền, việc chọn gốc cho từng ký tự còn phụ thuộc tách chữ.
- [Tr. 230–231, Hình 9–10](https://haralick.org/ML/pattern_recognition_and_reading_by_machine.pdf#page=7). Có biến thể so cả vector điểm đã chuẩn hóa với phân bố điển hình của từng lớp bằng tổng độ lệch tuyệt đối. Hình 10 thử năm cách nhóm ngẫu nhiên trên cùng tập mẫu. Đây chỉ là biến thiên do cách ghép, chưa phải năm tập người viết độc lập.
- [Tr. 232, Hình 11–12](https://haralick.org/ML/pattern_recognition_and_reading_by_machine.pdf#page=8). Từ điển giúp chọn chuỗi ký tự có tổng điểm lớn nhất. Từ “the” có 49 + 47 + 50 = 146 điểm, hơn “tie” 2 điểm. Bài dùng từ điển 677 từ ngắn. Mức 94,32% ở dòng cuối Bảng II có cả ngữ cảnh và căn vị trí. Loại dòng này khỏi đối chứng chỉ dựa vào ảnh ký tự đơn.

## Chuyển sang nghiên cứu tiếp theo

Hai phép kiểm trên gợi ra một câu hỏi có thể thử lại. Khi so cách biểu diễn, kết quả có đổi nếu cùng số ảnh học nhưng phân bổ cho nhiều người viết hơn? Giữ số ảnh mỗi lớp, dung lượng bảng và cùng tập kiểm tra gồm người viết chưa thấy. Thay đổi có kiểm soát số người cung cấp ảnh học, rồi đo tỷ lệ đúng, tỷ lệ hòa và mức bão hòa theo lớp. Ghi mã người viết ngay từ đầu. Nếu không có mã, chưa kiểm được câu hỏi này. Đây là **giả thuyết phương pháp**. Cần tra các nghiên cứu phân tách theo người viết và các mô hình dùng bảng tra trước khi nhận định về tính mới.

## Nhật ký nguồn

Ngày 24/12/2026. Chọn trước hai bài theo D1.3, không giới hạn năm hoặc ngôn ngữ bổ sung. Đọc 9/9 và 8/8 trang bằng ảnh kết xuất từ PDF. Phóng to Hình 5 của P01 và Hình 1 của P02 để kiểm các ô. Truy vấn web dùng để định danh nguồn, không dùng số kết quả làm mẫu thống kê.

| Lượt | Đường tra | Kết quả giữ |
|---|---|---|
| OR1 | Mở trực tiếp hai PDF ở đầu các phiếu và hồ sơ NIST từ PLAN | Hai bài, hồ sơ NIST là đối chiếu siêu dữ liệu |
| OR2 | `"Experiments" "pictorial information" Kirsch 1957 DOI ACM` | P01, đối chiếu DOI trên Crossref với trang mở đầu |
| OR3 | `"Pattern recognition and reading by machine" Bledsoe Browning DOI 1959 ACM` | P02, đối chiếu DOI trên Crossref với tiêu đề, tác giả và số trang |

Không tính các bản ghi chỉ mục thành bài khác. Không tái lập thí nghiệm. Số trang dẫn ở trên là số in của bài, liên kết PDF trỏ đến trang tương ứng trong bản quét.
