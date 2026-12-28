# Giao việc — Review phân loại ảnh có nhãn

Cập nhật: 28/12/2026  
Repo [tducn110/nckh](https://github.com/tducn110/nckh)<br>
Nhánh làm việc ưu tiên: [tducn](https://github.com/tducn110/nckh/tree/tducn)  
Mốc báo cáo đang dùng: 29/12/2026

## 1. Mục tiêu

Hoàn thiện bản review để nhóm có thể trình bày một mạch lập luận có thể kiểm tra:

1. Bài toán phân loại ảnh có nhãn là gì và phạm vi đang xét.
2. Các thuật toán, cơ chế và lý do chuyển đổi qua những giai đoạn chính.
3. Literature trả lời những câu hỏi nghiên cứu nào.
4. Các phương pháp, dữ liệu, kết quả và giới hạn liên quan đến từng câu hỏi.
5. Bằng chứng nào cho thấy một vấn đề còn mở, vấn đề nào đã được giải quyết hoặc còn thiếu dữ liệu để kết luận.
6. Nếu một hướng vượt qua kiểm tra gap, thiết kế proposal gồm giả thuyết, baseline, metric, dữ liệu và điều kiện dừng.

Đây là tài liệu giao việc cho đợt review. Các hướng G1/G6/G7 đang là ứng viên để kiểm tra; chưa được xem là novelty đã xác nhận. Chỉ chọn tối đa một hướng chính để đưa sang proposal.

## 2. Tài liệu làm việc

Dùng [nhật ký S28](logs/source-search-history.md) và [sổ bằng chứng](notes/evidence.csv) để tra những thay đổi sau S27. Hai bản `main*.pdf` ghi lại tiến độ đến S27. Khi trình bày trước nhóm, dùng [báo cáo tiếng Việt](latex/research_gap_report_vi.pdf) hoặc [bản tiếng Anh](latex/research_gap_report_en.pdf).

- [Roadmap và trạng thái thực thi](.tmb/ROADMAP.md)
- [Plan và các cổng quyết định D1–D5](.tmb/PLAN.md)
- [Bảng giao việc/claim hiện tại](.tmb/DELEGATES.md)
- [Tổng hợp gap và quyết định ứng viên](topics/03_model_selection_and_research_gaps/gap-synthesis.md)
- [Ghi chú gap G1 và kiểm tra VIBES](topics/03_model_selection_and_research_gaps/gaps.md)
- [Các pathway nghiên cứu và thiết kế thử nghiệm sơ bộ](topics/03_model_selection_and_research_gaps/research-pathways.md)
- [Bản tổng quan tiếng Việt](latex/main_vi.tex)
- [Báo cáo research gap tiếng Việt](latex/research_gap_report_vi.tex)
- [Sổ bằng chứng](notes/evidence.csv)
- [Lịch sử truy vấn và kiểm tra nguồn](logs/source-search-history.md)

## 3. Trạng thái đến S28

| Hạng mục | Hiện trạng theo bằng chứng | Việc còn lại |
|---|---|---|
| Historical context | Có chương lịch sử trong main_vi.tex; D1–D2 được roadmap ghi là hoàn tất. | Rà lại chuyển đoạn và bảo đảm câu chuyện giải thích cơ chế, lý do thay đổi, dữ liệu và giới hạn; không biến ví dụ đơn lẻ thành kết luận tổng quát. |
| Topic & scope | Đã có đơn vị dự đoán, phương pháp review và ranh giới nhiệm vụ. | Nhóm cần xác nhận scope cuối; G6/G7 là đề xuất mở rộng scope theo PLAN §7. |
| Research Questions | Có câu hỏi cho nhiều ứng viên trong synthesis/pathways. | So sánh bằng chứng, giá trị ứng dụng và khả năng kiểm chứng trước khi chọn tối đa một RQ chính. |
| Related work | Có nhiều nguồn sơ cấp, bảng so sánh và evidence.csv; D3.1–D3.4 đã được kiểm tra ở lượt S27. | Hoàn thiện phần còn mở, sắp xếp trực tiếp theo RQ đã chọn và nhờ người thứ hai rà claim trọng yếu. |
| Research Gap | Có nhiều ứng viên và bảng quyết định. | D4.5 chưa qua: novelty chưa chứng minh; còn thiếu reviewer thứ hai, ngưỡng hiệu quả có căn cứ ứng dụng và một số kiểm tra dữ liệu/đối chứng. |
| Research proposal | Có thiết kế sơ bộ trong research-pathways.md và báo cáo gap. | D5 chưa bắt đầu; chưa có proposal.md được duyệt; chưa chạy thí nghiệm mới. |

### Ba ứng viên trong báo cáo

Gap 1, Gap 2 và Gap 3 tương ứng với G1, G6 và G7 trong sổ nghiên cứu. 65 dòng trong `evidence.csv` gồm các nhận định, kết quả rà mã nguồn và phép tính lại. Một paper có thể đóng góp nhiều dòng.

- **G1 · Chọn backbone khi ít nhãn.** Kiểm tra `worst-class recall` và ảnh hưởng của `tie-breaking`. Trong [bảng VIBES](topics/03_model_selection_and_research_gaps/vibes-ties.csv), 12/24 nhóm đồng hạng theo validation accuracy. `P15-C1/C2` chỉ có điểm tổng hợp. Để đo tác động lên từng lớp cần dự đoán từng ảnh, nhãn, split và ID mô hình.
- **G6 · Selective abstention và conformal prediction.** S27 đã rà toàn văn SCRC và Kandinsky CP (`P44-C1`, `P45-C1`). Cần đối chiếu giả định dưới distribution shift, số ảnh được chấp nhận ở từng lớp và ngân sách nhãn calibration. Hướng này cần duyệt mở rộng scope.
- **G7 · Adapt, Keep hoặc Reset.** S27 đã rà CLIPTTA và TTABC (`P46-C1`, `P47-C1`). S28 đã đọc L-TTA (`P53-C1`, giải quyết O1) và bài về chuẩn hóa logit (`P54-C1`). Cần đối chiếu quyết định của từng phương pháp với ECE và worst-class recall, gồm cả baseline dùng temperature scaling trên dữ liệu nguồn. Hướng này cần duyệt mở rộng scope.

G2–G5, G8, H1–H2 và XG01–XG05 được ghi trong `research-pathways.md` ở vai trò dự phòng, đã hoãn hoặc ngoài sổ chính. Không gộp chúng thành ba ứng viên chính nếu chưa có quyết định scope.

## 4. Phân công

A và B là vai trò đề xuất. Mỗi bạn tự nhận việc và ghi tên người đọc chéo trong [bảng nhận việc](.tmb/DELEGATES.md#3-claim-task). Nhóm dùng các mốc tương đối dưới đây để chuẩn bị báo cáo ngày 29/12/2026.

| Việc | Người làm dự kiến | Người đọc chéo dự kiến | Hạn | Bàn giao | Trạng thái |
|---|---|---|---|---|---|
| C1–C5 · Khung lịch sử và scope | Đức | A hoặc B | Trước buổi họp | [Bản tổng hợp](topics/01_image_processing_and_recognition/review.md) và danh sách RQ | Open |
| R1–R5 · G1 | A | B | Trước buổi họp | [Bảng G1](topics/03_model_selection_and_research_gaps/gaps.md) và ID bằng chứng | Open |
| R1–R5 · G6, G7 | B | A | Trước buổi họp | [Hai bảng đối chiếu](topics/03_model_selection_and_research_gaps/gap-synthesis.md) và ID bằng chứng | Open |
| R6 · Kết luận và giới hạn | Đức tổng hợp | A và B | Sau thảo luận, trước báo cáo | [Roadmap](.tmb/ROADMAP.md) và bản báo cáo đã rà | Open |

### Đức — Lead, tích hợp và điều phối

**Đầu việc**

1. Dùng bảng trạng thái ở mục 3 làm checklist; rà tính nhất quán giữa roadmap, synthesis và hai báo cáo LaTeX.
2. Cùng nhóm thống nhất phạm vi báo cáo và các RQ dùng để sắp xếp tài liệu.
3. Tổng hợp historical context thành một chương có trình tự: ảnh vật lý và số hóa → phép xử lý/biểu diễn → đưa nhãn vào nhận dạng → nearest-neighbour/đặc trưng → học phân cấp/CNN → dữ liệu và đánh giá hiện đại. Với mỗi chuyển tiếp, nêu cơ chế, động lực, bằng chứng và giới hạn.
4. Nhận hai handoff, gỡ trùng, kiểm tra mọi kết quả định lượng với evidence ID và nguồn gốc.
5. Viết phần kết luận gap theo mức chắc chắn thật: đã được trả lời, trả lời một phần, mâu thuẫn, hay chưa đủ bằng chứng.
6. Chỉ hoàn thiện proposal nếu nhóm chọn một candidate và các điều kiện D4.5 được giải quyết.

**Bàn giao**

- Bản tổng hợp theo sáu bước của đề bài.
- Danh sách RQ và lý do chọn hướng chính hoặc hoãn quyết định.
- Bảng trạng thái còn thiếu/đang chờ, link tới nguồn và evidence ID.
- Danh sách thay đổi cần thực hiện trong LaTeX; không ghi novelty là đã xác nhận khi cổng D4.5 còn mở.

### Thành viên A — Literature review: G1 và model selection

**Đầu việc**

1. Đọc/đối chiếu các paper gần nhất đã gắn với G1 trong gap-synthesis.md: task, label budget, backbone/model pool, validation procedure, metric, test protocol và tie handling.
2. Kiểm tra claim về worst-class selection, validation ties và các kết quả VIBES; xác nhận CSV, commit revision, split và giới hạn aggregate-only bằng sổ nguồn.
3. Tìm bằng chứng có thể bác G1: công trình đã dùng cùng setting, cùng quy tắc chọn và cùng outcome; hoặc dữ liệu cho thấy tie không đổi lựa chọn/không tạo khác biệt thực tế.
4. Không dùng “chưa thấy paper” làm bằng chứng novelty. Ghi rõ phạm vi truy vấn, thời điểm, paper chưa đọc toàn văn và điều chưa thể kết luận.

**Bàn giao**

Một bảng paper card theo mẫu mục 5, tối thiểu gồm các nguồn gần nhất và bằng chứng ủng hộ/phản bác. Ghi chính xác vị trí trang/bảng, evidence ID hoặc bổ sung evidence row sau khi xác minh.

### Thành viên B — Literature review: G6/G7 và hướng mở rộng

**Đầu việc**

1. Tách G6 và G7 thành hai cụm; không gộp conformal/abstention với test-time adaptation thành một RQ.
2. Với G6, đọc chéo `P27–P31` và `P44–P45`. Đối chiếu giả định exchangeability, cách chia tập, class/group coverage, ngân sách nhãn target và số mẫu mỗi lớp.
3. Với G7, đọc chéo `P32–P35`, `P46–P47` và `P53–P54`. Ghi rõ hành động nào dùng nhãn target, loại shift, kiểu stream, ECE, worst-class recall và kết quả so với no-adapt hoặc source-fitted temperature scaling nếu paper có báo cáo.
4. Đánh dấu rõ đây là scope mở rộng theo PLAN §7. Nêu điều gì làm hướng này có giá trị hơn G1 và điều gì khiến nó bị bác bỏ hoặc phải hoãn.

**Bàn giao**

Hai bảng paper card riêng G6 và G7, kèm danh sách counterevidence đã kiểm tra/chưa kiểm tra, evidence ID, nguồn/trang/bảng và đề xuất giữ, thu hẹp, hoãn hoặc bỏ. Không tự đổi scope dự án.

### Cả nhóm — Đọc chéo và chốt

1. Mỗi người đọc phần bàn giao của người khác; đánh dấu claim cần sửa bằng nguồn hoặc lý do cụ thể.
2. Cùng thống nhất:
   - scope được phép dùng cho báo cáo;
   - RQ chính và các RQ phụ nếu có;
   - tiêu chí để gọi một vấn đề là gap;
   - reviewer thứ hai cho các claim quyết định;
   - ngưỡng hiệu quả có ý nghĩa ứng dụng, nếu đủ căn cứ để đặt.
3. Chọn tối đa một pathway làm hướng chính. Ghi lý do chọn và lý do hoãn/bỏ các hướng còn lại.
4. Mọi quyết định được ghi vào file phù hợp và cập nhật roadmap; không xem kế hoạch pilot là kết quả thực nghiệm.

## 5. Mẫu bàn giao cho mỗi paper/claim

| Trường | Nội dung phải ghi |
|---|---|
| RQ/candidate | Paper liên quan tới câu hỏi nào; nếu không trực tiếp trả lời thì ghi rõ vai trò nền/đối chứng. |
| Bài toán và đơn vị dự đoán | Classification setting, class/label, group, shift hoặc decision unit. |
| Dữ liệu và protocol | Dataset/version, split, số mẫu, label budget, model/backbone, train/validation/test và giới hạn truy cập. |
| Phương pháp | Cách biểu diễn/chọn/calibrate/adapt/abstain; giả định quan trọng. |
| Baseline và metric | So sánh với phương pháp nào; định nghĩa metric và đơn vị. |
| Kết quả | Số paper báo cáo, bảng/trang; phân biệt phép tính lại với con số nguyên bản. |
| Giới hạn/đối chứng | Confound, điều kiện không thử, kết quả phản bác, paper đã giải quyết một phần. |
| Evidence | Evidence ID, query/search ID, URL/DOI và vị trí nguồn. |
| Kết luận tạm | Solved / partly answered / conflicting / unresolved / insufficient evidence; giải thích ngắn. |

## 6. Trình tự thực hiện

### Trước buổi thảo luận nhóm

- Đức rà scope và cách gọi ba ứng viên trong abstract, bảng so sánh và kết luận. Ghi rõ quyết định D4.5 đang chờ nhóm đọc chéo.
- A: hoàn thiện bảng G1 và nguồn phản bác/giới hạn.
- B: hoàn thiện bảng G6/G7 và đánh dấu rõ các kiểm tra counterevidence còn thiếu.
- Tất cả: gắn link/evidence ID vào bàn giao để người khác kiểm tra được.

### Trong buổi thảo luận

- Chốt scope. Chọn tối đa một RQ chính nếu đủ bằng chứng, hoặc ghi rõ lý do hoãn.
- Kiểm tra paper gần nhất và bằng chứng đối lập.
- Chốt trạng thái novelty theo bằng chứng.
- Chốt phần nào có thể trình bày ở báo cáo hiện tại; phần nào phải ghi là giả thuyết/việc tiếp theo.

### Trước khi nộp báo cáo ngày 29/12

- Đức tích hợp nội dung và sửa claim vượt quá trạng thái bằng chứng.
- Một thành viên khác rà độc lập RQ, bảng kết quả và kết luận gap.
- Kiểm tra liên kết, citation, bảng, thuật ngữ, phụ lục và PDF sau khi compile.
- Ghi rõ limitations: review có chọn lọc, trạng thái single-reviewer ở các phần chưa được kiểm chéo, D4.5 chưa qua nếu còn blocker, và không có thí nghiệm mới.

## 7. Cổng chất lượng và điều kiện hoàn thành

Bản review chỉ được coi là hoàn thành cho buổi báo cáo khi:

- Sáu bước có nội dung hoặc ghi rõ phần nào còn mở.
- Mỗi RQ có phạm vi, comparator, outcome và điều kiện có thể bác bỏ.
- Related work được tổ chức theo RQ đã chọn; mỗi claim chính truy được về nguồn và vị trí.
- Research gap phân biệt novelty, giá trị ứng dụng và khả năng kiểm chứng.
- Cách trình bày về tính mới trong báo cáo khớp với quyết định D4.5 trên roadmap.
- Proposal được gọi là sơ bộ cho đến khi qua D4.5 và được duyệt D5.
- Chưa có phê duyệt thì không chạy thí nghiệm mới và không trình bày kết quả đề xuất như kết quả đã đo.

## 8. Quy ước trạng thái

- **Open:** chưa nhận việc.
- **In progress:** đang làm.
- **Review:** đã bàn giao đủ link/evidence để người khác đọc.
- **Done:** reviewer đã kiểm theo tiêu chí hoàn thành.
- **Blocked:** ghi rõ dependency đang thiếu.
- **Deferred:** chủ động hoãn; ghi lý do và điều kiện mở lại.

Khi cập nhật bảng giao việc trong .tmb/DELEGATES.md, giữ file này làm brief chung và đặt owner/deadline thực tế theo thống nhất của nhóm.
