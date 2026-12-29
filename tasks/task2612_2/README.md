# Câu hỏi và bối cảnh nghiên cứu · 26/12/2026

**Bản bổ sung lần hai** tiếp nối [task2612](../task2612/README.md). Mở [toàn bộ câu hỏi gốc và bốn tin nhắn tiếp theo](cau-hoi-goc.md) để đọc nguyên văn. Phần hướng dẫn dưới đây tách riêng bối cảnh và kết quả review trước. Cuối file có danh sách 90 lượt hỏi kèm số dòng để đối chiếu.

## 1. Vì sao lưu riêng?

[Bản trước](../task2612/thao-luan.md) đã biên tập 17 mục. Để đối chiếu chính xác yêu cầu, bản này giữ cả ví dụ, công thức, sơ đồ, bảng số liệu, truy vấn, phân công dự kiến và lịch đến buổi báo cáo 29/12. Đọc cuối mục XVII, dòng 1239, để thấy yêu cầu thực hiện sau phần thảo luận.

## 2. Câu hỏi xuyên suốt

> **Phương pháp này đã giải quyết được điều gì, dựa trên giả định nào, phải đánh đổi cái gì, và điều gì sẽ xảy ra khi giả định đó không còn đúng?**

Theo [mục XVII và tin nhắn 2–5](cau-hoi-goc.md), cần áp dụng quy trình cho cả năm hướng. Với từng hướng, tìm môi trường phương pháp hoạt động tốt, điều kiện khiến nó thất bại, nguyên nhân khả dĩ và cách người khác xử lý. Đọc paper gốc để xem hiệu quả có đủ lớn, tái lập được và đáng theo đuổi hay nên đổi hướng. Tra nội bộ trong repo hiện tại, loại Google Drive và CoChat. Sau khi Google Scholar bị chặn, chuyển sang arXiv. [Nhật ký nguồn](../task2612/search.md) ghi giới hạn truy cập.

## 3. Bối cảnh cần giữ khi review

[Ngày 25/12](../task2512/roadmap_tducn.md), nhóm xem xét validation ties và worst-class recall. Đến [mục X của bản gốc](cau-hoi-goc.md), X2 tạo cấu hình giảm mẫu và chiều, X1 mở dần nhãn để chọn cấu hình ít byte nhất. Mục VII dùng ký hiệu X1, X2 riêng cho ví dụ tương tác.

Theo [số liệu được kể lại](../task2612/review.md), ở ngưỡng giảm recall 5 điểm phần trăm, joint nhẹ hơn dim trong 2/15 cặp nhưng cả hai đều trượt lô mới. Ở 10 điểm phần trăm, 6/7 cặp nhẹ hơn đạt yêu cầu. Repo thiếu `runs.csv` và `X1_X2.html` để kiểm lại 225 dòng. Số ứng viên cũng đổi từ 4 lên 20, nên còn phải tách tác động của việc mở rộng tìm kiếm khỏi giảm mẫu.

## 4. Năm câu hỏi và quyết định đang để ngỏ

[Mục XI–XIII](cau-hoi-goc.md) nêu câu hỏi ban đầu. Bảng diễn giải [review lần trước](../task2612/review.md) theo [bằng chứng đã trích](../task2612/evidence.csv). Tiền tố XG phân biệt với mã ngày 25/12.

| Hướng | Thay đổi gì để trả lời? | Khi nào tiếp tục? |
|---|---|---|
| XG01 · Mở rộng tìm kiếm | So dim, joint và mở rộng có điều kiện cùng ngân sách nhãn | Tăng tỷ lệ vừa bộ nhớ và đạt recall trên lô mới so với quy tắc đơn giản |
| XG02 · Bảo toàn quyết định | Đổi representation, theo dõi hàng xóm, phiếu và lỗi từng lớp | Dự báo được lỗi hoặc thay đổi lựa chọn |
| XG03 · Thứ tự | Tách đổi ID prototype khỏi fit lại PCA | Đổi thứ tự ảnh hưởng quyết định hoặc chi phí |
| XG04 · Phân bổ | Đổi quota giữa lớp ở cùng số byte | Lớp yếu lặp lại, đủ mẫu để so worst-class recall |
| XG05 · Hòa vốn | Đổi số lượt dùng giữa hai lần cập nhật | Có thiết bị và chi phí thực để xác định điểm hòa vốn |

## 5. Thay đổi và phần cần review tiếp

Thêm `README.md`, `cau-hoi-goc.md` và mục trong [danh sách task](../README.md). Giữ nguyên hai bản trước, kể cả 11 highlight trên PDF ngày 25/12. Bản gốc có link Library chứa ID tài khoản, nên giữ local.

Ưu tiên kiểm XG01 bằng XG02–03. Cần xác định ai cần gán nhãn mới và chi phí thực tế, trần bộ nhớ và mức giảm recall chấp nhận được. Nếu nhãn sẵn có, xem chi phí xử lý. Chưa chốt novelty hoặc vượt [D4.5](../../.tmb/PLAN.md).

## Phụ lục · Tra từng câu hỏi trong lời gốc

Có 90 lượt hỏi trên 86 dòng sau khi bỏ dấu hỏi trong URL. Giữ cả tiêu đề, câu trong bảng, sơ đồ và bản tiếng Anh hoặc tiếng Việt của cùng một ý. Các ô trống dùng để đánh dấu khi đọc. Số dòng dẫn về [bản nguyên văn](cau-hoi-goc.md). Các yêu cầu viết dưới dạng mệnh lệnh nằm ở [cuối tin nhắn đầu](cau-hoi-goc.md#L1239) và [các tin nhắn tiếp theo](cau-hoi-goc.md#L1243).

### I–III. Nhận diện gap và giới hạn phạm vi

- [ ] [Dòng 13](cau-hoi-goc.md#L13) · Research Gap thực sự là gì?
- [ ] [Dòng 27](cau-hoi-goc.md#L27) · Chúng ta đã giải quyết được vấn đề gì?
- [ ] [Dòng 28](cau-hoi-goc.md#L28) · Giải quyết được trong điều kiện nào?
- [ ] [Dòng 29](cau-hoi-goc.md#L29) · Khi điều kiện thay đổi, phương pháp hiện tại còn hoạt động không?
- [ ] [Dòng 30](cau-hoi-goc.md#L30) · Chúng ta chưa giải thích hoặc chưa giải quyết được điều gì?
- [ ] [Dòng 68](cau-hoi-goc.md#L68) · Khi nào nên giảm cả hai thay vì chỉ giảm chiều?
- [ ] [Dòng 78](cau-hoi-goc.md#L78) · II. Có những loại Research Gap nào?
- [ ] [Dòng 86](cau-hoi-goc.md#L86) · Chúng ta chưa hiểu điều gì?
- [ ] [Dòng 86](cau-hoi-goc.md#L86) · Vì sao một số lớp mất nhiều độ chính xác hơn khi giảm chiều?
- [ ] [Dòng 87](cau-hoi-goc.md#L87) · Có điều gì chưa được giải thích hoặc chứng minh về mặt lý thuyết?
- [ ] [Dòng 87](cau-hoi-goc.md#L87) · Điều kiện nào giúp bảo toàn quyết định của bộ phân loại sau biến đổi đặc trưng?
- [ ] [Dòng 88](cau-hoi-goc.md#L88) · Phương pháp hiện tại có hạn chế gì?
- [ ] [Dòng 89](cau-hoi-goc.md#L89) · Bằng chứng thực nghiệm còn thiếu ở đâu?
- [ ] [Dòng 90](cau-hoi-goc.md#L90) · Kết quả giữa các công trình có mâu thuẫn không?
- [ ] [Dòng 91](cau-hoi-goc.md#L91) · Cách đánh giá có bỏ sót vấn đề quan trọng không?
- [ ] [Dòng 92](cau-hoi-goc.md#L92) · Có khoảng cách giữa nghiên cứu và triển khai không?
- [ ] [Dòng 93](cau-hoi-goc.md#L93) · Các thành phần tương tác với nhau như thế nào?
- [ ] [Dòng 93](cau-hoi-goc.md#L93) · Giảm chiều ảnh hưởng ra sao đến hiệu quả chọn mẫu đại diện?
- [ ] [Dòng 128](cau-hoi-goc.md#L128) · Có giá trị nghiên cứu?

### IV. Tám câu hỏi cho mỗi stage và ví dụ PCA

- [ ] [Dòng 223](cau-hoi-goc.md#L223) · Input của nó là gì?
- [ ] [Dòng 224](cau-hoi-goc.md#L224) · Output của nó là gì?
- [ ] [Dòng 225](cau-hoi-goc.md#L225) · Nó thực hiện phép biến đổi gì?
- [ ] [Dòng 226](cau-hoi-goc.md#L226) · Nó tối ưu hàm mục tiêu nào?
- [ ] [Dòng 227](cau-hoi-goc.md#L227) · Nó dựa trên giả định nào?
- [ ] [Dòng 228](cau-hoi-goc.md#L228) · Nó giữ lại và loại bỏ thông tin gì?
- [ ] [Dòng 229](cau-hoi-goc.md#L229) · Nó tiêu tốn tài nguyên gì?
- [ ] [Dòng 230](cau-hoi-goc.md#L230) · Output của nó ảnh hưởng thế nào đến giai đoạn tiếp theo?
- [ ] [Dòng 264](cau-hoi-goc.md#L264) · Giữ lại 95% phương sai có giữ được 95% thông tin phân loại không?
- [ ] [Dòng 265](cau-hoi-goc.md#L265) · Bao nhiêu hàng xóm gần nhất bị thay đổi sau PCA?
- [ ] [Dòng 266](cau-hoi-goc.md#L266) · Bao nhiêu quyết định phân loại thực sự bị thay đổi?
- [ ] [Dòng 267](cau-hoi-goc.md#L267) · Những điểm nào có nguy cơ thay đổi quyết định cao nhất?
- [ ] [Dòng 268](cau-hoi-goc.md#L268) · Có cần giữ cùng số chiều cho mọi ảnh không?
- [ ] [Dòng 269](cau-hoi-goc.md#L269) · Có thể xác định số chiều dựa trên độ ổn định của quyết định không?

### VI–VII. Đọc paper, tìm bottleneck, theo dõi thông tin và chi phí

- [ ] [Dòng 451](cau-hoi-goc.md#L451) · Đã giải quyết điều gì?
- [ ] [Dòng 474](cau-hoi-goc.md#L474) · Nếu điều kiện thay đổi?
- [ ] [Dòng 529](cau-hoi-goc.md#L529) · Có cần trích xuất toàn bộ đặc trưng của mọi ảnh không?
- [ ] [Dòng 530](cau-hoi-goc.md#L530) · Có thể biết trước ảnh nào dễ phân loại không?
- [ ] [Dòng 531](cau-hoi-goc.md#L531) · Có thể dừng trích xuất đặc trưng sớm không?
- [ ] [Dòng 532](cau-hoi-goc.md#L532) · Có thể dùng bộ phân loại đơn giản trước rồi mới chuyển sang mô hình phức tạp không?
- [ ] [Dòng 533](cau-hoi-goc.md#L533) · Chi phí ra quyết định có triệt tiêu lợi ích của việc tính toán thích ứng không?
- [ ] [Dòng 561](cau-hoi-goc.md#L561) · Có thể xác định phần thông tin thực sự cần thiết cho một quyết định phân loại cụ thể hay không?
- [ ] [Dòng 613](cau-hoi-goc.md#L613) · Có thể tìm phương pháp đạt chất lượng như B nhưng chi phí gần C không?
- [ ] [Dòng 614](cau-hoi-goc.md#L614) · Trong điều kiện nào B hợp lý hơn A?
- [ ] [Dòng 615](cau-hoi-goc.md#L615) · Có thể tự động chọn cấu hình tùy theo ngân sách không?
- [ ] [Dòng 616](cau-hoi-goc.md#L616) · Chi phí để tìm cấu hình tối ưu là bao nhiêu?

### VII–VIII. Tương tác giữa các stage và bằng chứng cho gap

- [ ] [Dòng 675](cau-hoi-goc.md#L675) · PCA có làm thay đổi những điểm đại diện tốt nhất không?
- [ ] [Dòng 676](cau-hoi-goc.md#L676) · Các prototype được chọn trước PCA có còn đại diện tốt sau PCA không?
- [ ] [Dòng 677](cau-hoi-goc.md#L677) · Thứ tự thực hiện hai phép biến đổi có ảnh hưởng không?
- [ ] [Dòng 678](cau-hoi-goc.md#L678) · Việc giảm chiều có làm một số lớp cần nhiều prototype hơn không?
- [ ] [Dòng 679](cau-hoi-goc.md#L679) · Có thể phân bổ số mẫu theo cấu trúc hình học từng lớp không?
- [ ] [Dòng 695](cau-hoi-goc.md#L695) · Người ta đã biết gì?
- [ ] [Dòng 696](cau-hoi-goc.md#L696) · Bằng chứng hiện tại còn thiếu gì?
- [ ] [Dòng 697](cau-hoi-goc.md#L697) · Vì sao hạn chế đó có thể tồn tại?
- [ ] [Dòng 698](cau-hoi-goc.md#L698) · Hạn chế gây ảnh hưởng gì?
- [ ] [Dòng 699](cau-hoi-goc.md#L699) · Câu hỏi nào vẫn chưa được trả lời?

### IX. Kiểm tra novelty và phản biện

- [ ] [Dòng 728](cau-hoi-goc.md#L728) · Research Gap và Novelty khác nhau thế nào?
- [ ] [Dòng 732](cau-hoi-goc.md#L732) · Điều gì còn chưa được giải quyết?
- [ ] [Dòng 732](cau-hoi-goc.md#L732) · Nghiên cứu của mình có gì mới?
- [ ] [Dòng 745](cau-hoi-goc.md#L745) · Đã có người nghiên cứu cùng bài toán chưa?
- [ ] [Dòng 746](cau-hoi-goc.md#L746) · Có cùng hàm mục tiêu không?
- [ ] [Dòng 747](cau-hoi-goc.md#L747) · Có cùng thông tin đầu vào và giả định không?
- [ ] [Dòng 748](cau-hoi-goc.md#L748) · Cơ chế toán học có tương đương không?
- [ ] [Dòng 749](cau-hoi-goc.md#L749) · Có cùng giới hạn tài nguyên không?
- [ ] [Dòng 750](cau-hoi-goc.md#L750) · Có đo cùng đại lượng không?
- [ ] [Dòng 751](cau-hoi-goc.md#L751) · Có cùng mức bảo đảm không?
- [ ] [Dòng 752](cau-hoi-goc.md#L752) · Kết luận của mình đã được biết chưa?
- [ ] [Dòng 760](cau-hoi-goc.md#L760) · Có paper nào đã giải quyết bài toán dưới thuật ngữ khác không?
- [ ] [Dòng 761](cau-hoi-goc.md#L761) · Có thể suy ra giải pháp trực tiếp từ một phương pháp hiện có không?
- [ ] [Dòng 762](cau-hoi-goc.md#L762) · Tại sao một baseline đơn giản chưa đủ?
- [ ] [Dòng 763](cau-hoi-goc.md#L763) · Tại sao cần thêm thành phần mà nhóm đề xuất?
- [ ] [Dòng 764](cau-hoi-goc.md#L764) · Tại sao phải nghiên cứu điều kiện này?
- [ ] [Dòng 765](cau-hoi-goc.md#L765) · Kết quả có phụ thuộc vào dataset được chọn không?
- [ ] [Dòng 766](cau-hoi-goc.md#L766) · Nếu đổi kiến trúc, kết quả có còn đúng không?
- [ ] [Dòng 767](cau-hoi-goc.md#L767) · Nếu phương pháp thất bại, nghiên cứu vẫn tạo ra kiến thức gì?

### XI. Năm gap đề xuất

- [ ] [Dòng 880](cau-hoi-goc.md#L880) · Gap 01. Khi nào việc mở rộng không gian tìm kiếm thực sự có lợi?
- [ ] [Dòng 884](cau-hoi-goc.md#L884) · Under what conditions does joint prototype selection and dimensionality reduction provide sufficient storage savings to justify its additional validation cost?
- [ ] [Dòng 888](cau-hoi-goc.md#L888) · Khi nào việc giảm đồng thời số mẫu và số chiều mang lại lợi ích đủ lớn để bù đắp chi phí xác minh?
- [ ] [Dòng 913](cau-hoi-goc.md#L913) · Gap 02. Mức độ bảo toàn thông tin có phản ánh mức độ bảo toàn quyết định không?
- [ ] [Dòng 917](cau-hoi-goc.md#L917) · How does feature compression affect neighborhood structure and classification decisions across different image representations?
- [ ] [Dòng 949](cau-hoi-goc.md#L949) · Giữ hàng xóm có giúp giữ quyết định không?
- [ ] [Dòng 950](cau-hoi-goc.md#L950) · Giữ quyết định có giúp duy trì độ chính xác không?
- [ ] [Dòng 951](cau-hoi-goc.md#L951) · Có thể dự đoán trước trường hợp suy giảm chất lượng không?
- [ ] [Dòng 957](cau-hoi-goc.md#L957) · Gap 03. Thứ tự thực hiện các phương pháp nén có quan trọng không?
- [ ] [Dòng 961](cau-hoi-goc.md#L961) · How does the ordering of dimensionality reduction and prototype selection affect classification performance and resource efficiency?
- [ ] [Dòng 1001](cau-hoi-goc.md#L1001) · Can class-adaptive prototype budgets improve worst-class recall under a fixed memory budget?
- [ ] [Dòng 1032](cau-hoi-goc.md#L1032) · Gap 05. Chi phí lựa chọn mô hình có triệt tiêu lợi ích của mô hình nhẹ không?
- [ ] [Dòng 1036](cau-hoi-goc.md#L1036) · When does the cost of selecting and validating a compressed classifier outweigh its deployment benefits?

### XV–XVII. Chọn hướng và tìm trường hợp phương pháp mất tác dụng

- [ ] [Dòng 1185](cau-hoi-goc.md#L1185) · Khi nào joint search đáng thực hiện?
- [ ] [Dòng 1233](cau-hoi-goc.md#L1233) · Phương pháp này đã giải quyết được điều gì, dựa trên giả định nào, phải đánh đổi cái gì, và điều gì sẽ xảy ra khi giả định đó không còn đúng?
- [ ] [Dòng 1239](cau-hoi-goc.md#L1239) · ví dụ em thấy cái này nó chỉ apply được cho 1 số trường hợp, vì sao lại thế thế trường hợp này k áp dụng được thì sử dụng gì đã có state lên chưa?
