# Phụ lục · Định nghĩa nào đến từ nguồn nào?

**26/12/2026.** Phần này đối chiếu hai nguồn phương pháp luận trong nghiên cứu sức khỏe. Các ví dụ k-NN ở cột cuối và tiêu chí quyết định cho nhóm là diễn giải áp dụng vào [năm câu hỏi của dự án](../task2612_2/README.md).

## 1. Từ thiếu bằng chứng đến nhu cầu ra quyết định

Trong [Robinson, Saldanha và Mckoy, AHRQ 2011, Background, trang in 1](https://effectivehealthcare.ahrq.gov/sites/default/files/pdf/methods-future-research-steps-framework_research.pdf#page=17), **research gap** là chủ đề mà thông tin thiếu hoặc chưa đáp ứng yêu cầu khiến người tổng hợp bằng chứng bị hạn chế khi đưa ra kết luận cho một câu hỏi cụ thể. **Research need** xuất hiện khi khoảng trống ấy cản trở quyết định của người sử dụng kết quả. Việc xếp ưu tiên và đánh giá tính khả thi nằm ngoài mục tiêu của báo cáo này.

Khi đọc đoạn định nghĩa, chú ý ba cụm dễ lướt qua.

- **For a given question** buộc người viết nêu rõ câu hỏi đang xét. Cùng một bảng có thể trả lời câu hỏi về accuracy và để ngỏ câu hỏi về worst-class recall.
- **Limits the ability** cho phép kết luận một phần. Cần nói rõ ta còn bất định về chiều tác động, độ lớn hay khả năng áp dụng.
- **Decision makers** yêu cầu chỉ ra người sẽ thay đổi hành động. Nếu mọi cấu hình đều vừa máy, biết cách tiết kiệm thêm byte có thể ít giá trị đối với quyết định mua thiết bị.

## 2. Hai bước kiểm một phát biểu về gap

[Robinson et al., Results, Step 4, trang in 15–17](https://effectivehealthcare.ahrq.gov/sites/default/files/pdf/methods-future-research-steps-framework_research.pdf) đề xuất xác định **phần nào của câu hỏi** còn thiếu bằng chứng theo PICOS và **vì sao** khó kết luận. Ở đây chữ S là *setting*. Đối với nhóm, có thể ghi P là ảnh và nguồn ảnh, I là joint search, C là dim-only, O là tỷ lệ đạt đồng thời giới hạn byte và recall trên lô mới, S là thiết bị, điều kiện gán nhãn và chu kỳ cập nhật.

| Lý do theo tác giả | Dấu hiệu | Ví dụ giả định của nhóm |
|---|---|---|
| Insufficient or imprecise information | Dữ liệu ít hoặc ước lượng quá rộng để phân định | Lớp hiếm chỉ có vài mẫu, khoảng ước lượng chứa cả mức đạt và trượt |
| Biased information | Thiết kế có nguy cơ làm lệch ước lượng | Dùng cùng lô để chọn cấu hình rồi báo chất lượng cuối |
| Inconsistency or unknown consistency | Kết quả khác nhau đáng kể hoặc chưa biết có lặp lại | Một nghiên cứu lớn vẫn chưa cho biết kết quả có nhất quán giữa các nghiên cứu độc lập |
| Not the right information | Dữ liệu, môi trường hoặc outcome không khớp câu hỏi | Chỉ đo FLOPs khi quyết định phụ thuộc latency trên CPU |

Một gap có thể có nhiều lý do. Ví dụ, tăng cỡ mẫu giúp giảm bất định của accuracy, nhưng câu hỏi về từng lớp vẫn cần số liệu theo lớp.

## 3. Vì sao ưu tiên một gap?

[Tong et al., REPRISE, 2019, Purpose and context và mục 23–24](https://link.springer.com/article/10.1186/s12874-019-0889-3) hướng dẫn báo cáo cách các bên tham gia chọn ưu tiên, tiêu chí sử dụng và cách loại câu hỏi. Tác giả lưu ý điểm số có thể tạo cảm giác khách quan quá mức. Hướng dẫn này dành cho quy trình có sự tham gia trực tiếp của các bên liên quan.

Nhóm có thể mượn cách trình bày ấy bằng việc ghi ai đặt trần bộ nhớ, vì sao mức thay đổi đáng quan tâm và kết quả nào khiến nhóm dừng. Khi chỉ có người đọc tài liệu đánh giá, thứ tự ưu tiên vẫn là đề xuất cá nhân.

## 4. Dấu vết kiểm nguồn

- `Robinson "research need" "research gap" important decision makers definition AHRQ gaps definition PICOS` — đọc bản trích xuất trực tiếp của PDF AHRQ, phần Background, Executive Summary và Results, Step 4. Số trang theo mục lục in.
- `site:link.springer.com REPRISE reporting guideline priority setting Tong methods prioritization 31 importance criteria` — kiểm các đoạn từ bài gốc do chỉ mục tìm kiếm trả về. Mở trực tiếp trang nhà xuất bản gặp lỗi, chưa kiểm toàn văn.
