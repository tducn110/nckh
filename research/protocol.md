# D1 · Phạm vi, quy trình và nhật ký

24/12/2026 · [Kết quả](review.md) · [Bảng nguồn](evidence.csv) · [Rà khoảng trống](gaps.md)

## D1.1 · Đơn vị dự đoán

Một trường hợp là một ảnh tĩnh x đã được xác định trước ranh giới, một nhãn đích y trong danh sách C lớp. Hệ thống cho một nhãn dự đoán. Lỗi trên tập cố định là số ảnh sai chia số ảnh có nhãn hợp lệ. Nếu được phép bỏ qua ảnh, phải báo thêm tỷ lệ tự động xử lý và lỗi trong phần đã xử lý. Nếu nhiều ảnh cùng thuộc một người, cảnh hay vật thể, chia theo nguồn trước khi học biến đổi, kiểm cả bản sao và ảnh tăng cường. Đây là tiêu chí phân tích, không mặc định tác giả đều làm được.

| Ví dụ | Quyết định | Lý do |
|---|---|---|
| Một chữ số đã cắt, phải chọn 0–9 | Nhận | Một đầu ra được chấm trên một ảnh |
| Ảnh vừa có người vừa có điện thoại, bộ dữ liệu quy định nhãn đích là điện thoại | Nhận kèm cảnh báo | Câu trả lời phụ thuộc quy ước ưu tiên, có thể có tín hiệu gây nhiễu |
| Cùng ảnh nhưng phải liệt kê mọi vật, vẽ hộp hoặc gán lớp từng pixel | Loại khỏi bảng so sánh | Đổi không gian đầu ra và đơn vị chấm |
| Đếm vùng, sắp cụm, so khớp hai vật thể | Giữ để giải thích lịch sử khi cần | Chưa có quyết định một nhãn đích trên mỗi ảnh |
| Đánh giá nhiều quyết định có/không bằng ROC | Tách phép đo | Không đổi AUC thành accuracy đa lớp |

## D1.2 · Tìm, chọn và kiểm

Phạm vi có chủ đích theo cơ chế, từ số hóa, học mẫu, láng giềng, học theo tầng, đặc trưng thủ công đến xây kho ảnh. Truy từ [PLAN](../PLAN.md), tác giả, bản lưu ở trường, DOI, hội nghị và arXiv. Chọn công trình có thể trả lời một bước chuyển hoặc cung cấp đối chứng. Tách tài liệu mô tả, chứng minh toán, minh họa và đo trên tập kiểm tra. Chỉ so trực tiếp trong cùng điều kiện xác định. Không cộng kết quả giữa các bộ ảnh.

1. Đối chiếu tiêu đề, tác giả, năm, bản lưu và trang gốc. Một bài có nhiều URL vẫn chỉ có một mã. P04b và P04 là hai văn bản khác nhau có kết quả chồng lấn. Không tính hình minh họa trùng làm hai bằng chứng độc lập.
2. Đọc theo trang, xem cả chú thích hình và bảng. Truy từ kết luận về đầu vào, nhãn, dữ liệu, mô hình, phép so và mẫu số. Trường không ghi rõ giữ nguyên trạng thái chưa biết. Các bài toán học không bắt buộc có tập ảnh.
3. Ghi một dòng cho mỗi phép kiểm tại [evidence.csv](evidence.csv). Phân biệt số in, phép tính lại và diễn giải. Một mã được dùng ở nhiều dòng không làm tăng số bài. Các phiếu Markdown là phần giải thích đi kèm.
4. Bài dùng ngữ cảnh từ điển được giữ ở lịch sử P02 nhưng loại khỏi so sánh ký tự đơn. [SIFT](https://www.cs.ubc.ca/~lowe/papers/ijcv04.pdf) giữ làm tài liệu về mô tả và ghép điểm. Các nghiên cứu về near-duplicate detection không được dùng để xếp hạng phân loại đa lớp. Không lấy Medium làm bằng chứng cho con số.
5. Truy cứu gap bằng truy vấn độc lập cả thuật ngữ ủng hộ lẫn phản bác. Ghi riêng bài mới chỉ xem một phần. Nếu chưa kiểm đủ thì để mở. Đây là tổng quan có chọn lọc, chưa có hai người sàng lọc độc lập hoặc thống kê PRISMA đầy đủ.

## D1.3 · Sổ đọc

| Nguồn | Bản toàn văn trong D1–D2 | Kết quả kiểm |
|---|---:|---|
| [P01, P02](origins.md) | 9 + 8 trang | Số hóa, thuật toán ảnh, bộ nhớ, phản ví dụ và phép so cách gộp mẫu |
| [P03, P04b, P04](digits.md) | 11 + 3 + 10 trang | Ảnh bưu chính, mạng tự tổ chức, kết nối và tham số, lỗi và từ chối |
| [P05, P06, P07, P08](datasets.md) | 7 + 16 + 8 + 47 trang | Điều kiện lý thuyết, ma trận nhầm lẫn, cách gán nhãn và chia tập |

**Tổng 9 bản, 119 trang** kể cả phụ lục nằm trong các bản trên. P04a chỉ có trích dẫn. Bài tạp chí Nhật năm 1979 còn thiếu toàn văn. Không cộng vào tổng. Các nguồn mở rộng tìm gap được đọc theo phần liên quan và không nằm trong con số 9. Không coi danh sách này là toàn bộ kho công bố 1950–2026.

Nhật ký lịch sử nằm cuối từng phiếu, OR1–OR3, SD1–SD7, SC1–SC4. Số kết quả ban đầu của các truy vấn không có lưu đếm được xem là chưa ghi, không suy ra là 0. Số lượt đọc và số công trình là hai đại lượng khác nhau.

## Tìm công trình gần nhất cho gap

Các lượt dưới dùng xếp hạng mặc định, không lọc năm. Cột cuối là số dòng tiêu đề có URL nhận diện trong đầu ra công cụ trước khử trùng, có thể bao gồm nhiều đoạn của cùng bài. Đây không phải tổng kết quả của cơ sở dữ liệu hay số bài đã đọc. Lượt tìm học thuật dùng chỉ mục có tìm nội dung bài. Đã mở lại bản gốc cho các kết luận trong [bảng đối chiếu](gaps.md).

| Mã | Kênh | Cụm truy vấn nguyên văn | Dòng đầu mối |
|---|---|---|---:|
| S1 | Web | `vision "linear probing" kNN ranking disagreements evaluation metrics self supervised model selection ranking "k-NN" vision` | 19 |
| S2 | Web | `transferability estimation model selection regret image classification kNN few-shot benchmark models labels budget transfer learning` | 21 |
| S3 | Tìm học thuật | `"model selection" "linear probe" transferability ranking kNN budget image classification regret` | 12 |
| S4 | Tìm học thuật | `"LAION-C" calibration corruption expected calibration error vision models` | 12 |
| S5 | Web | `"backbone selection" few-shot classification labeled samples model selection CVPR 2026 vision foundation model ranking` | 10 |
| S6 | Web | `"worst-class" "model selection" validation few labels recall selection image classification worst group accuracy label-efficient model selection class-wise` | 18 |
| S7 | Tìm học thuật | `"transferability" "worst-class" few shot backbone selection worst class performance labels minority classes selection` | 12 |
| S8 | Web | `"model selection" "worst-group" few labels validation active model selection worst-group accuracy confidence intervals unobserved group validation` | 20 |
| S9 | Web | `"VIBES" "backbone" selection low data regimes "Guerin" 2026 nearest centroid few shot regret transferability dataset specific selection` | 9 |
| S10 | Web | `"Which Model to Transfer" few shot "regret" kNN linear probing selection top 1 transferability regret 2026 budget validation images` | 10 |
| S11 | Web | `"worst-class accuracy" "model selection" small validation sets uncertainty few-shots shrinkage image classification confidence bound` | 12 |
| S12 | Web | `"few-shot" "model selection" validation set unreliable cross-validation vision backbone model selection frozen feature evaluation small validation set hyperparameter peer reviewed` | 21 |
| S13 | Web | `"worst-group" model selection small validation sets group accuracy uncertainty model selection Bayesian shrinkage classifier group performance small sample size` | 19 |
| S14 | Web | `"worst-class" "backbone selection" few shot classification labels worst-class accuracy model selection vision transferability metrics 2026` | 12 |
| S15 | Web | `site:openreview.net "Evaluating the Evaluators" "Fit for Purpose" few shot TMLR` | 6 |
| S16 | Web | `site:arxiv.org "worst-class" "selection" worst-class recall small validation set classification "tie" classifier candidates few shot` | 0 |
| S17 | Web | `"Evaluating the Evaluators" few-shot model selection 2025 2026 small validation "few-shot" cross validation ranking classification vision limitations` | 16 |
| S18 | Web | `"ties" "model selection" validation accuracy ties small validation set many classifiers break ties accuracy low data maximin discrete validation image classification` | 13 |
| S19 | Web | `"tie-breaking" model selection validation accuracy discrete ties classifiers competing validation set model selection few shot maximin small group accuracy minimax risk` | 14 |
| S20 | Web | `"worst group accuracy" "model selection" maximin small-group estimation validation tie breaking minority groups` | 16 |

- S1–S5, S9–S10 dẫn đến Renggli, Agostinelli, VIBES, EGiME và các bài về độ tin cậy. Với EGiME, dùng PDF từ arXiv sau khi trang xem trực tiếp không hiển thị. Không dùng tóm tắt tự động để trích số.
- S6–S8, S11–S17 dẫn đến Yang và Shimabucoro. Khi bản cuối bị giới hạn truy cập, ghi rõ bản đã dùng. S16 không có kết quả trong công cụ.
- S18–S20 truy phá hòa, nhiều mô hình tương đương và nhóm nhỏ. Đối chiếu thêm Marx và cộng sự. Chưa hoàn thành truy dẫn xuôi trên tất cả công trình.
- Đã đọc cấu trúc kho VIBES, hai tệp mã về chia tập và ghi điểm, cùng toàn bộ tám CSV trong thư mục kết quả. Cách tổng hợp và phiên bản nguồn ghi ở [gaps.md](gaps.md).
