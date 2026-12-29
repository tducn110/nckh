# Khi nào nên mở rộng từ dim sang joint?

**26/12/2026 · Review lần hai, phục vụ thảo luận 29/12.** [Nội dung đã bàn](thao-luan.md) · [25 dòng bằng chứng](evidence.csv) · [Lịch sử tìm và giới hạn](search.md) · [Kiểm tra lại](check.py)

**Kết luận để ra quyết định.** Giữ XG01 ở dạng câu hỏi có điều kiện. Phép thử đáng làm đầu tiên là tìm khi nào **mở rộng danh sách cấu hình làm thay đổi quyết định triển khai**. Nếu cấu hình dim đã vừa bộ nhớ và nhãn có sẵn, lợi ích của việc đọc ít nhãn có thể bằng 0 trong ứng dụng. Nếu dim vượt giới hạn, joint vừa giới hạn nhưng trượt recall trên lô mới, quyết định an toàn là giữ baseline nếu vừa máy hoặc báo chưa tìm được cấu hình đạt yêu cầu. Kết quả hữu ích phải phân biệt hai môi trường này.

**Chưa có hướng nào đủ bằng chứng để tuyên bố mới hoặc qua D4.5.** Các số dưới đây tách dữ liệu repo, thông tin người dùng cung cấp, kết quả paper và suy luận. Đã kiểm các mục, bảng, hình liên quan trong PDF gốc. Đây là selective review một người đọc, còn thiếu full read và second reader.

| Hướng ngày 26 | Tiền lệ gần nhất | Việc còn đáng kiểm | Khả thi và quyết định |
|---|---|---|---|
| XG01 · mở rộng search | [E02](https://proceedings.mlr.press/v70/gupta17a/gupta17a.pdf), [E04](https://pages.cs.wisc.edu/~jerryzhu/pub/wsdm-2017-bennett-et-al.pdf), [E07](https://arxiv.org/pdf/2210.07913), [E08](https://arxiv.org/pdf/2312.01692), [E09](https://arxiv.org/pdf/2609.18622) | Tăng tỷ lệ chọn được cấu hình vừa máy và đạt từng lớp trên lô mới ở cùng ngân sách xác minh? | Giữ một ứng viên chính có điều kiện. Thiếu dữ liệu từng ảnh và bối cảnh chi phí |
| XG02 · bảo toàn | [E11](https://www.cs.toronto.edu/~hinton/absps/nca.pdf), [E12](https://arxiv.org/pdf/1812.02768), [E13](https://arxiv.org/pdf/2509.25839), [E16](https://arxiv.org/pdf/2511.04873) | Khi nào thay đổi hàng xóm làm đổi phiếu, gây mất recall? | Dễ kiểm bằng ID và phiếu. Dùng giải thích XG01 |
| XG03 · thứ tự | [E01](https://iacl.ece.jhu.edu/proceedings/cvpr2008/papers/250.pdf), [E14](https://kordos.com/pdf/2017_TFML_Data_Selection_Neural_Networks_Kordos.pdf), [E15](https://arxiv.org/pdf/2210.03921) | Tách ảnh hưởng của chọn ID theo hình học khỏi fit lại basis | Phép kiểm cơ chế đầu tiên. Loại phiên bản dùng ID cố định và cùng basis |
| XG04 · phân bổ | [E17](https://pure.bangor.ac.uk/ws/portalfiles/portal/22552346/2019_Instance_selecton_improves_geometric_mean_accuracy.pdf), [E18](https://arxiv.org/pdf/2504.13234), [E19](https://arxiv.org/pdf/2504.13234), [E20](https://papers.neurips.cc/paper_files/paper/2024/file/96ddbf813f042e8ff891b4d6f7149bb6-Paper-Conference.pdf), [E22](https://arxiv.org/pdf/2611.09956) | Khi nào chuyển budget giữa lớp có ích hơn giữ đa dạng bên trong lớp ở cùng byte? | Hoãn đến khi thấy lớp yếu lặp lại và đủ mẫu |
| XG05 · hòa vốn | [E23](https://arxiv.org/pdf/2108.13465), [E24](https://arxiv.org/pdf/2609.22894), [E25](https://arxiv.org/pdf/2604.14789) | Quyết định có đảo khi tính chi phí chọn, kiểm, cập nhật và workload thực? | Dùng làm tiêu chí triển khai. Tạm gác hướng độc lập khi chưa có máy và vòng cập nhật |

## 1. Nối với phần 25/12 chưa đọc

Đọc [roadmap cũ](../task2512/roadmap_tducn.md) và [tổng hợp D4](../../topics/03_model_selection_and_research_gaps/gap-synthesis.md) theo các điểm dưới. G1 cũ nghiên cứu **validation ties**, G2 cũ nghiên cứu **đổi evaluator**. G6/G7 thuộc VLM. XG01–05 là năm câu hỏi mới. Các mức Observation, Candidate, Literature-supported, Research-ready trong thảo luận là thang đánh giá riêng.

| Dấu vết trong [repo](../../notes/evidence.csv) | Người nghiên cứu thay đổi gì? | Cách dùng hôm nay |
|---|---|---|
| P01-C2 · 1957 | Hai hình khác cấu trúc cho cùng scalar 142 | Chọn hai trường hợp cùng overlap nhưng khác vote để kiểm XG02 |
| P02-C1/C2 · 1959 | Tăng n ở cùng dung lượng bảng cho chênh −2,11 pp khi tách alphabet và +21,21 pp khi gộp | Tìm điều kiện làm đảo dấu. Writer split cũ chưa rõ. So sánh có và thiếu dư thừa theo lớp |
| P08-C1 · 1998 | MNIST k-NN error từ 5% xuống 2,4% khi deskew và framing cùng đổi | Khóa preprocessing trước khi quy kết cho PCA hoặc prototype |
| P06-C1 · 2004 | NB sang SVM, error 28% xuống 15%, phone recall 70% xuống 55% | Ghi lớp mất, lớp được và lỗi đúng thành sai dù aggregate tốt hơn |
| P13-C2, P15-C2 · 25/12 | Tie-breaking theo thứ tự có thể đổi winner. Snapshot VIBES thiếu prediction từng ảnh | Đăng ký quy tắc phá hòa trước, lưu dự đoán và ID của mỗi cấu hình |

**Tính lại trực tiếp.** [vibes-ties.csv](../../topics/03_model_selection_and_research_gaps/vibes-ties.csv) có 24 cặp dataset_shots × classifier. Kiểm tra max trừ min từng dòng, 12 nhóm có nhiều hơn một model đạt điểm validation cao nhất. Riêng k-NN là 2/4, lớn nhất 4,3889 pp ở EuroSAT 10-shot. Logistic 5/8, tối đa 4,62 pp. Nearest centroid 3/8, tối đa 5,22 pp. SVM 2/4, tối đa 3,36 pp. Các denominator khác nhau. Đây là độ rộng **test accuracy** giữa các model đồng hạng. Không suy ra worst-class recall, số nhãn đã mở hoặc tác hại của joint từ bảng này.

**Quy trình vận dụng.** Từ [Robinson et al.](https://pubmed.ncbi.nlm.nih.gov/21937195/) giữ cả setting và lý do thiếu bằng chứng. Dùng [mapping của Petersen et al.](https://ebse.webspace.durham.ac.uk/ebse-bibliography/guidelines-for-conducting-systematic-mapping-studies-in-software-engineering-an-update/) để tách nhóm bài. Lần references và bài sau theo [Wohlin](https://www.wohlin.eu/ease14.pdf). Với từng hướng, tìm tình huống phương pháp đã thành công, thay đúng một điều kiện, tìm phản ví dụ, so lời giải thay thế và quy định lúc dừng. Trạng thái truy cập của từng nguồn phương pháp ở [search.md](search.md).

## 2. Rà lại dữ liệu X1 × X2 trước khi nói về novelty

Trong [mục X](thao-luan.md), **X2 tạo bank cấu hình**, **X1 mở nhãn để chọn ít byte nhất**. Cặp bật/tắt giảm chiều và giảm mẫu trong ví dụ −4 pp chỉ minh họa factorial design. Một lưới joint gồm nhiều cấu hình huấn luyện tách rời cũng khác joint optimization cùng một loss như LDPP.

| Ngưỡng τ | joint nhẹ hơn | Nhẹ hơn và đạt trên lô mới | Δ tiết kiệm trung bình | Δ shared_q trung bình |
|---|---:|---:|---:|---:|
| 2 pp | 0/15 | 0/15 | 0,00 pp | +44,7 |
| 5 pp | 2/15 | 0/15 | 1,66 pp | +58,6 |
| 10 pp | 7/15 | 6/15 | 3,06 pp | +94,2 |

**Nguồn của bảng là trao đổi, chưa tái tính từ 225 dòng.** Tại 10 pp, 6/7 là tỷ lệ đạt **trong số cặp nhẹ hơn**, 6/15 là tần suất có đồng thời hai điều kiện trên mọi cặp. Cả hai chưa cho biết bao nhiêu lần chỉ joint vừa ngân sách, vì chưa có giới hạn byte B. Ở 2 pp tỷ lệ có điều kiện không xác định. Với τ=5 pp, mức giảm lớn nhất 12,05 và 6,00 pp vượt ngưỡng lần lượt 7,05 và 1,00 pp. Không suy diễn 2 ca thành tỷ lệ lỗi của mọi cấu hình.

**Kiểm tra nhất quán.** Nếu tính trung bình đều trên 15 cặp cùng đơn vị nhãn nguyên, 15 × 58,6 = 879. Nếu 13 cặp cùng cấu hình tăng ròng 900, hai cặp nhẹ hơn cộng lại **−21 nhãn**. Điều này có thể xảy ra nếu điều kiện dừng hoặc thứ tự query đổi. Cần xem trace. Nếu thực thi joint luôn chạy hết dim trước rồi chỉ mở thêm nhãn trên cùng pool, từng chênh lệch phải ≥ 0. Khi đó phải kiểm lại cách ghép cặp và định nghĩa shared_q. Chưa biết 225 dòng có những policy nào. Tránh coi 225 là số lần thử độc lập.

**Bằng chứng cần để tái lập.** Với mỗi dataset, split ID, seed, τ, policy và candidate ID, cần hash danh sách ảnh, nhãn thật, prediction baseline/candidate trên selection và lô mới, thứ tự query, tập ID đã mở chung, bytes và mẫu số tính % tiết kiệm. Kiểm khóa trùng, thiếu cặp và candidate dùng lại trước khi lấy hiệu. Tính chênh lệch theo cặp. Nếu cùng baseline dung lượng S, chênh tỷ lệ tiết kiệm là 100 × (bytes_dim − bytes_joint)/S pp. Đếm nhãn bằng hợp ID duy nhất trong một policy. Báo riêng số nhãn thêm nếu thực sự chạy nối tiếp sau dim.

## 3. XG01 · Điều kiện đáng mở rộng

### Các nghiên cứu trước tìm ra vấn đề thế nào?

- **Từ nén sang nhận dạng.** [E01](https://iacl.ece.jhu.edu/proceedings/cvpr2008/papers/250.pdf) Table 1 cho thấy học projection và prototype cùng lúc có thể hạ error 20,2% xuống 9,5% trong bài toán ảnh frontal cụ thể, so với PCA + NN. [E02](https://proceedings.mlr.press/v70/gupta17a/gupta17a.pdf) Table 2 cho thấy ProtoNN 63,4 kB đạt 95,88% trên MNIST-10 so với kNN 94,34%. Remark 1 đã bàn cách thu hẹp tham số theo số lớp và dung lượng.
- **Thử ngay môi trường khác.** [E03](https://arxiv.org/pdf/2005.04968) Tables 4 và 7, CIFAR-10 dưới trần 32 KB, ProtoNN đạt 14,7% tại 24,77 KB còn Direct Conv đạt 64,33% tại 19,91 KB. Nhóm tác giả nêu khả năng tối ưu mắc local optimum. Cấu hình ProtoNN được chọn chỉ có hai chiều và bốn prototype. Nếu xử lý RGB trực tiếp, cần baseline khai thác cấu trúc không gian hoặc embedding cố định. Không lấy chênh giữa hai paper làm tác động nhân quả của số lớp.
- **Từ đánh giá sang chọn.** [E04](https://pages.cs.wisc.edu/~jerryzhu/pub/wsdm-2017-bennett-et-al.pdf) Figs.1–2 đã chọn classifier theo recall có precision constraint. [E05](https://proceedings.mlr.press/v139/kossen21a/kossen21a.pdf) Fig.6 tiết kiệm nhãn để ước lượng loss. Fig.8 minh họa bias nếu dùng trung bình thô sau khi query có chủ đích. [E06](https://arxiv.org/pdf/2507.23771) Table 1 thắng 18/26 task về cumulative regret tại bước 100 nhưng thua random trên Camelyon (288,7 so với 175,2, thấp hơn tốt hơn). Đây là lý do giữ uniform random và so các cách query dưới cùng quy tắc dừng.
- **Từ tìm cấu hình sang kiểm định.** [E07](https://arxiv.org/pdf/2210.07913) Eq.8–9 và Fig.5 đã áp đặt constraint trên từng lớp khi giảm compute. [E08](https://arxiv.org/pdf/2312.01692) §7 và Fig.C.4 nhận ra duyệt Pareto front phân bổ tài nguyên cả xa vùng ngưỡng. Họ tập trung tìm gần ngưỡng, báo 50 evaluations sánh được grid hơn 6.000 điểm trên AG News. Đơn vị là số cấu hình được đánh giá. Chưa có phép quy đổi sang 50 ảnh mở nhãn.
- **Từ chọn gần đúng sang xác nhận trên pool cố định.** [E09](https://arxiv.org/pdf/2609.18622) Table 1, ba confidence scores của cùng ResNet20 trên CIFAR-10 cần đọc 90,95% nhãn với static range để chốt AUGRC, dù offline minimum chỉ cỡ 45,42–45,43%. Đây là metric dùng thứ hạng confidence. Bài này tách chi phí tìm bằng chứng khỏi lượng bằng chứng tối thiểu. [Certified Stopping](https://openreview.net/forum?id=n7HVyAoPNh) còn bị chặn, không coi hai bài là cùng công trình.

### Ba mục tiêu dễ lướt qua

Với lớp c thực sự có mặt, gọi n là số ảnh thật thuộc lớp đó, L là số ảnh baseline đúng rồi candidate sai, G là số ảnh baseline sai rồi candidate đúng.

| Câu hỏi | Đại lượng | Ví dụ n=100, L=8, G=4, τ=5 pp |
|---|---|---|
| Mỗi lớp giảm ròng tối đa bao nhiêu? | $D=\max_c (L_c-G_c)/n_c$ | Lớp này mất 4 pp, đạt |
| Bao nhiêu dự đoán đúng cũ bị mất? | $H=\max_c L_c/n_c$ theo positive part trong [E07](https://arxiv.org/pdf/2210.07913) | Lớp này mất 8 pp, trượt |
| Lớp yếu nhất còn nhận đúng bao nhiêu? | $W=\min_c Recall_c(candidate)$ | Cần thêm recall gốc để tính |

$D\le H$. Chỉ áp dụng cách tính D cho nhóm khi code hoặc dữ liệu xác nhận. Trong [E07](https://arxiv.org/pdf/2210.07913), **relative accuracy reduction** dùng hiệu hai accuracy, **positive part** bỏ phần âm khi candidate sửa lỗi. **Disjoint** yêu cầu tách phần tối ưu và kiểm định. **Fixed pool** chỉ xác nhận quyết định trên đúng các ảnh đã đóng băng. **Under every unread completion** nghĩa là mọi cách gán nhãn còn chưa biết đều cho cùng quyết định. Lô tương lai là câu hỏi khác.

### Phản ví dụ và phép thử có thể bác bỏ hướng này

Giả sử một lớp có 19 ảnh đã xác nhận, mất ròng một dự đoán đúng. Ảnh cuối có hai model đoán giống nhau. Nếu nhãn thật thuộc lớp đó thì mức giảm là 1/20 = 5%, đạt. Nếu thuộc lớp khác thì 1/19 ≈ 5,26%, trượt. **Một ảnh hai model đồng ý vẫn có thể quyết định việc đạt ngưỡng khi mẫu số lớp chưa biết.** Nếu đã biết chính xác số ảnh mỗi lớp, cơ chế này mất tác dụng. Với benchmark đã công bố histogram, phải báo riêng chế độ biết và ẩn histogram, tránh dùng nhãn ẩn để tạo thông tin đầu vào.

Kiểm toán bằng đại số cho một candidate và một lớp, τ theo tỷ lệ. Đặt $d_i=1[f_0(x_i)=c]-1[f(x_i)=c]$. Điều kiện tương đương $\sum_i \mathbf{1}_{y_i=c}\,(d_i-\tau)\le0$ khi lớp có mẫu. Với nhãn đã mở, cộng đúng đóng góp. Với nhãn chưa mở tự do, cận trên cộng $\max(0,d_i-\tau)$, cận dưới cộng $\min(0,d_i-\tau)$. Nếu đã có ít nhất một ảnh mỗi lớp, tất cả cận trên ≤0 đủ để chấp nhận. Một cận dưới >0 đủ để loại. Chưa phân định thì tiếp tục hoặc báo thiếu bằng chứng. Nếu biết histogram, các cận trên vẫn an toàn nhưng có thể lỏng. Không ghép cực trị từng lớp thành một gán nhãn chung. Để chốt ít byte nhất còn phải loại mọi candidate đứng trước theo bytes và tie-breaking đã khóa.

[check.py](check.py) so cận với vét cạn 243 trường hợp một lớp, bốn ảnh chưa mở, ba ngưỡng. Đây là kiểm toán phép biến đổi tuyến tính. [E09](https://arxiv.org/pdf/2609.18622) phần Related Work đã dẫn tiền lệ về linear threshold và certificate complexity. **Không tuyên bố công thức này mới.**

**Câu hỏi giữ lại.** Với cùng bank k-NN cố định, cùng ngân sách q nhãn và trần B byte, khi nào mở rộng có điều kiện làm tăng xác suất chọn được cấu hình vừa B và đạt D ≤ τ trên lô chưa dùng, so với luôn dim, luôn joint và quy tắc đơn giản “chỉ mở nếu dim chưa vừa B”? Đơn vị là một lần chọn trên một lô độc lập. Báo cả trường hợp không chọn được.

- Nếu mục tiêu là ít byte nhất tuyệt đối trên pool, tìm dim trước rồi bỏ qua candidate nhẹ hơn chưa kiểm có thể mất bảo đảm. Chỉ được bỏ qua khi có chứng cứ loại hoặc đã đổi mục tiêu sang tìm một cấu hình đủ tốt.
- Nếu nhãn mới tốn tiền, đo nhãn duy nhất và thời gian người kiểm. Nếu nhãn đã có, dùng đánh giá đầy đủ làm baseline, đo selection time và lô mới. Nếu mỗi thay đổi làm phải gán lại nhãn, giải thích tại sao nhãn ảnh cũ không tái sử dụng được.
- Nếu cần bảo đảm cho population, dùng calibration độc lập với phương pháp phù hợp như [E07](https://arxiv.org/pdf/2210.07913) và ghi giả định phân phối. Nếu có shift, cần đánh giá theo nguồn/thời điểm. Giữ đúng mức cam kết khi chỉ xác nhận trên pool.
- Dừng phát triển adaptive search nếu quy tắc đơn giản đạt cùng quyết định ở cùng chi phí, thiếu ứng dụng đặt B hoặc q, hoặc prior work đã xử lý cùng thông tin, metric, guarantee và cost. [E10](https://www.jmlr.org/papers/volume11/cawley10a/cawley10a.pdf) Fig.2 hỗ trợ giả thuyết selection bias, chưa giải thích riêng hai ca của nhóm.

### Đủ nhãn để nói về lô tương lai hay chưa?

**Phép tính minh họa của người đọc.** Giả sử kiểm một lần trên audit set độc lập, mẫu i.i.d. trong từng lớp, 10 lớp có đủ mẫu, model đã fit và danh sách M cấu hình cố định trước audit. Dùng biến cố baseline đúng rồi candidate sai, tức H. Nếu xác suất mất đúng bằng τ thì xác suất không quan sát lần mất nào trên n ảnh cùng lớp là $(1-\tau)^n$. Muốn xác suất này tối đa $0{,}05/(10M)$ cho mỗi kiểm định theo Bonferroni, lấy n nguyên nhỏ nhất thỏa bất đẳng thức. Tổng xác suất xác nhận sai được khống chế ở 5% cho cả họ kiểm định. Mỗi hàng dưới đây là một kịch bản riêng.

| Mức giảm cho phép | 1 model đã chốt độc lập | Kiểm đồng thời 4 model | Kiểm đồng thời 20 model |
|---|---:|---:|---:|
| 2 pp | 263 | 331 | 411 |
| 5 pp | 104 | 131 | 162 |
| 10 pp | 51 | 64 | 79 |

Đơn vị là **ảnh có nhãn thật trên mỗi lớp**, trong trường hợp thuận lợi không quan sát lần mất nào. Ở 5 pp, audit đồng thời 20 cấu hình cần 162 ảnh mỗi lớp theo cách tính này, tức 1.620 ảnh nếu cân bằng hoàn toàn. Dùng cùng ảnh cho mọi model. Nếu chọn xong một model rồi mới mở audit set độc lập, con số là 104 mỗi lớp. Đó là lý do phải phân biệt nhãn để tìm cấu hình với nhãn kiểm cuối. Lớp hiếm có thể buộc nhóm lấy thêm nhiều ảnh trước khi đủ support.

Đây là một cách kiểm bảo thủ cho H, không phải lower bound cho mọi thuật toán hoặc dự đoán shared_q. Có lỗi quan sát được thì cần tính lại cận. Nếu query thích ứng, dừng sau nhiều lần nhìn, reuse audit, thay phân phối hoặc muốn kiểm D có bù lỗi, bảng này không trực tiếp áp dụng. So sánh 4 và 20 chỉ minh họa ảnh hưởng của family size, chưa giải thích số nhãn tăng trong trao đổi.

## 4. XG02 · Khi nào mất hàng xóm làm mất quyết định?

**Vấn đề đã được nêu.** [E11](https://www.cs.toronto.edu/~hinton/absps/nca.pdf) Fig.1 học projection tối ưu xác suất phân lớp theo neighborhood. [E12](https://arxiv.org/pdf/1812.02768) Table 1 dùng khoảng cách khác lớp. Trên MNIST 4/9, k=5, error identity 1,95%, PCA rank 11 là 4,26%, SqueezeFit rank 11 là 3,61%. Có cải thiện so với PCA nhưng vẫn mất 1,66 pp so với identity. Hai cách fit dùng số mẫu khác nhau. Cũng cần xử lý chênh 11.791 và 11.971 giữa bảng và caption trước khi tái lập.

**Hiện nay đo được gì?** [E13](https://arxiv.org/pdf/2509.25839) Definition 2 dùng chính tỷ lệ giao top-k đã bàn. ImageNet 384→128 chiều, Euclidean, PCA 70,76% so RAE 71,23%. Từ dễ bỏ qua là **preservation**. Ở đây top-5 accuracy đếm ID hàng xóm được giữ. [E16](https://arxiv.org/pdf/2511.04873) Tables 7–8 còn cho thấy TPS ổn định hơn SPOTGreedy về Jaccard tập đại diện giữa các fold (0,225 so 0,076) nhưng G-Mean 1-NN thấp hơn (0,789 so 0,844). Hai mức reduction khác nhau. Không gộp ba đại lượng này.

**Thử bác bỏ bằng ví dụ.** Ba hàng xóm cũ có nhãn A,A,B. Thay một A bằng B thì phiếu thành A,B,B. Thay B bằng một B khác thì phiếu vẫn A,A,B. Cùng giữ 2/3 ID nhưng kết quả khác nhau. Với unweighted k-NN, nếu đổi r hàng xóm, khoảng cách phiếu giữa hạng nhất và hạng nhì giảm tối đa 2r. Khi margin > 2r, winner cũ được giữ. Nếu margin ≤ 2r, cần xem nhãn và tie-breaking. Với distance weighting, ngay cả thứ tự và trọng số trong cùng tập ID cũng có thể làm đổi kết quả.

**Cách quyết định.** Nếu mục tiêu là retrieval, dùng overlap và latency. Nếu mục tiêu là nhận dạng, lưu ID, khoảng cách, vote margin, prediction trước/sau, true label và class support. Tách đúng→sai, sai→đúng, sai→sai đổi nhãn. Với prototype tổng hợp không có ID gốc, so phân phối phiếu theo lớp trên cùng query. Với prototype là tập con, báo phần hàng xóm cũ còn trong bank và mức đổi thứ tự trên phần còn lại.

**Phép thử tối thiểu.** Cố định train bank, k, tie-breaking, metric. So identity, PCA, random projection cùng rank, thêm NCA khi train có nhãn. So raw pixel với một embedding cố định ở cùng split. Trên validation so dự báo lỗi đúng→sai từ overlap đơn thuần với overlap + margin và baseline margin đơn thuần, tại cùng số ảnh có thể kiểm. Chỉ giữ nếu ưu tiên được nhiều lỗi hơn trên lô độc lập hoặc thay đổi được lựa chọn cấu hình. Xếp làm chẩn đoán phụ vì cả metric lẫn mục tiêu giữ lớp đã có tiền lệ.

## 5. XG03 · Tách thứ tự chọn ID khỏi việc học lại PCA

[E14](https://kordos.com/pdf/2017_TFML_Data_Selection_Neural_Networks_Kordos.pdf) tr.160 thử cả hai thứ tự và simultaneous selection cho neural network, báo feature selection trước tốt hơn. **Feature selection** giữ một số cột có sẵn, PCA tạo trục mới. [E15](https://arxiv.org/pdf/2210.03921) §6 chủ động tắt reduction khi so các classifier theo số prototype. [E01](https://iacl.ece.jhu.edu/proceedings/cvpr2008/papers/250.pdf) học chung projection và prototype. Ba thiết kế trả lời ba câu hỏi khác nhau. Chưa có bằng chứng từ các bài này cho quy tắc PCA-first luôn tốt hơn với bank k-NN.

**Trường hợp bỏ ngay.** Gọi I là tập chỉ số cố định và D là cùng một affine transform đã fit. Khi đó $D(X_I)=D(X)_I$. Dùng cùng seed vẫn phải kiểm hash của I. Nếu I giống nhau, số chiều, mean và basis giống nhau, khác biệt prediction cần xem rounding, sorting và tie-breaking. Thời gian vẫn có thể khác vì số hàng phải project khác.

**Trường hợp có thể khác.** Bốn điểm (0,−2), (0,2), (3,0), (−3,0) có mean 0, covariance chéo bằng 0, variance trục x lớn hơn y. Bắt đầu farthest-first ở (0,−2). Khoảng cách trong 2D đến (0,2) là 4, lớn hơn √13. Sau PCA 1D trên x, hai điểm đầu trùng nhau. Điểm thứ hai được chọn là (3,0) nếu phá hòa theo ID tăng. [Phép kiểm](check.py) xác nhận đổi ID. Chưa gán nhãn cho ví dụ nên chỉ kết luận về lựa chọn mẫu.

| Nhánh | Dùng gì để chọn I? | Basis dùng khi phân loại | Hiệu cần đọc |
|---|---|---|---|
| A | Hình học gốc trên train | PCA toàn train | Mốc |
| B | Hình học sau PCA toàn train | Chính PCA đó | B−A cô lập thay ID do projection |
| C | Giữ đúng ID của A | PCA fit trên subset A | C−A cô lập refit gồm cả mean |
| D | Giữ đúng ID của B | PCA fit trên subset B | D−B kiểm refit ở bank khác |
| Control | Cùng ID random đã lưu | PCA toàn train trước hoặc sau lấy hàng | Prediction phải trùng nếu không có sai số ảnh hưởng tie |

Cố định m, rank khả thi ở mọi subset, số mẫu mỗi lớp, seed khởi đầu, metric, precision, k và query. Lưu Jaccard ID, margin, D, W, bytes và thời gian chọn. Nếu chỉ C−A khác thì nghiên cứu refit. Nếu chỉ B−A khác thì nghiên cứu hình học selector. Nếu ID đổi mà quyết định và chi phí nằm trong mức tương đương thực tiễn, dừng nhánh. Dùng cách rẻ hơn nếu đã đo được chênh lệch.

## 6. XG04 · Cấp thêm prototype cho lớp nào?

**Câu hỏi rộng đã có kết quả trực tiếp về lựa chọn dữ liệu.** [E17](https://pure.bangor.ac.uk/ws/portalfiles/portal/22552346/2019_Instance_selecton_improves_geometric_mean_accuracy.pdf) cho thấy instance selection có thể cải thiện geometric mean của 1-NN và random có thể thắng cách chọn có cấu trúc. [E20](https://papers.neurips.cc/paper_files/paper/2024/file/96ddbf813f042e8ff891b4d6f7149bb6-Paper-Conference.pdf) Table 1, CIFAR10 qua 10 runs, worst-class test accuracy của REDUCR là 83,29 ± 0,84% so với Uniform 75,01 ± 1,37% và RHO-LOSS 78,80 ± 2,09% (SD). Cơ chế là ưu tiên lớp khi chọn batch để học.

**Đảo chiều đáng đọc.** [E18](https://arxiv.org/pdf/2504.13234) Table 2, ResNet18, AUM, pruning 90% tức giữ 10%. NUCS-O so với uniform đạt 48,1 so 42,4% trên CIFAR100-LT, nhưng 65,9 so 66,3% trên Food101. Chênh −0,4 pp là điểm ước lượng, chưa đủ kết luận thua ổn định. [E19](https://arxiv.org/pdf/2504.13234) Table 3 trên Food101 báo worst-class accuracy 35,6% với NUCS, 29,6% với CCS-CP, 20,4% với random. Hai bảng khác metric và đối chứng. Chưa thể quy chênh 15,2 pp cho riêng chia ngân sách.

**Giới hạn chuyển giao.** Fine-tuning thay đổi trọng số, còn thêm prototype trong k-NN thay đổi trực tiếp số phiếu và có thể lấn lớp khác. [RMM](https://arxiv.org/pdf/2301.05792) đã phân bổ bộ nhớ theo lớp trong class-incremental learning, với old/new classes. [E22](https://arxiv.org/pdf/2611.09956) Table 3 đi sâu vào mode trong lớp trên ảnh 3D. Nhóm nhỏ nhất chỉ có một ca nên chỉ dùng như cảnh báo về support. [E21](https://arxiv.org/pdf/1911.05248) ghi nhận class recall thay đổi không đều khi pruning mạng. Cần kiểm trên bank cố định trước khi chuyển kết luận.

**Đừng trộn hai đích.** Baseline recall [100,60]%, A [87,65]%, B [99,59]%. A thắng theo worst-class recall 65 so 59%, B thắng theo max drop 1 so 13 pp. Với τ=5 pp, A trượt dù cải thiện lớp yếu nhất. Ưu tiên D cho XG01, báo thêm W. Nếu ứng dụng yêu cầu W tối thiểu, khóa riêng trước.

**Phép thử.** Ở cùng serialized bytes, cùng representation và selector nội lớp, so equal quota, proportional, class-balanced random và quota theo độ khó ước lượng từ train bằng out-of-fold. Cùng số m chỉ tương đương cùng byte nếu encoding và overhead không đổi. Thử chuyển từng phần budget giữa lớp so với giữ quota và tăng đa dạng trong lớp. So bên nhận, bên mất, min recall và D. Nếu lỗi do overlap hoặc nhãn nhiễu, thử giữ quota và thay representation hoặc kiểm chất lượng nhãn trước. Nếu lớp yếu thay đổi thất thường giữa split hoặc chênh lệch mất sau khi khóa balancing, hoãn XG04.

## 7. XG05 · Bao nhiêu lượt dùng thì đáng nén?

[E23](https://arxiv.org/pdf/2108.13465) Table 3 tính năng lượng cả vòng đời GPU. [E24](https://arxiv.org/pdf/2609.22894) §4.4 chỉ ra chi phí quét gần cố định của Herding, 95,3–99,8% thời gian chọn trong mô hình fit ở bốn dataset. Trên hai lưới tám mốc của CIFAR-10 và Tiny ImageNet, các phương án thắng là class-balanced random, repeated random hoặc train full. Chi phí từ timing probes, phạm vi selection + training. [E25](https://arxiv.org/pdf/2604.14789) Table 5 cho thấy MobileNet-V2 trên CPU Jetson Orin Nano mất trung bình 26,6 ms ở baseline, 10,2 ms với PTQ, 37,7 ms với DQ. Cần đo đúng runtime. Tên kỹ thuật nén không quyết định được dấu của hiệu latency.

**Tính thử trên số gốc.** [E23](https://arxiv.org/pdf/2108.13465) VGG16 CIFAR100 → APoZ. Tăng chi phí GPU ban đầu 154,27 − 138,59 = 15,68 Wh. Mỗi inference tiết kiệm (8,93 − 5,61) × 10⁻⁷ Wh. Hòa vốn khoảng **47,23 triệu lượt** từ số làm tròn. Accuracy giảm 73,37% xuống 70,59%, tức 2,78 pp. Nếu đặt điều kiện minh họa giảm accuracy tối đa 2 pp thì loại trước khi tính hòa vốn. Chưa có D từng lớp từ bảng này. Đây là phép tính của người đọc, không dùng 47,23 triệu làm ngưỡng cho k-NN.

**Dùng cho nhóm.** Mỗi vòng cập nhật tính thêm chi phí tạo ứng viên, chọn và kiểm so với baseline, trừ các phần có thể dùng chung. Với chi phí thêm F>0 và tiết kiệm mỗi lượt s>0, hòa vốn ở ceil(F/s). Nếu s≤0 và F>0, không hòa vốn trong đơn vị đó. Nếu F≤0 và s≥0 thì không phải chờ. Với F<0 và s<0, lợi thế ban đầu giảm dần. Nếu cập nhật làm mất khả năng tái sử dụng, dùng số lượt giữa hai lần cập nhật. Tách giây, Wh, nhãn và byte. Ràng buộc bộ nhớ cứng có thể khiến baseline không khả thi ngay từ đầu.

Cho bank dense m×r, input d, PCA lưu mean và basis, số thực b byte, label l byte mỗi prototype, ước lượng $b(d+dr+mr)+ml$ trước metadata. Identity có thể bỏ mean và basis. Thêm index, scale, encoder nếu deploy, rồi đo serialized size, peak RAM, warm/cold latency, batch size và selection time riêng. Không dùng công thức dense cho sparse ProtoNN. Khi encoder dùng chung nặng, đo end-to-end cả preprocessing và encoder. Nếu chưa có thiết bị, số lượt dùng và chu kỳ cập nhật, giữ XG05 làm điều kiện đánh giá.

## 8. Thiết kế phản chứng chung trước buổi 29/12

1. **Khóa môi trường.** [Protocol](../../notes/review-protocol.md) quy định một ảnh tĩnh, prespecified boundary, một nhãn closed-vocabulary. Ghi nguồn, quyền dùng, duplicate checks, source-aware split, writer-disjoint split nếu có writer ID. Chia trước learned transforms và data augmentation. Không suy đoán writer khi thiếu metadata. Tách train, selection, calibration nếu cần guarantee, và lô xác nhận chưa dùng. Ghi n từng lớp, lớp thiếu nhận trạng thái chưa đủ evidence.
2. **Tạo cùng tập ứng viên.** Thực hiện E0–E4 của bản bàn, thêm control XG03. Đầu tiên so dim-4 với joint-20 như mô tả. Tách tác động số lượng bằng dim-4 với joint-4 và dim-20 với joint-20 khi có đủ cấu hình khác biệt. Khóa dải byte chung và lấy nhiều subset lưới định trước. Equal count chưa đảm bảo equal diversity. Báo số vector prediction duy nhất và mật độ disagreement. Khóa class balancing hoặc thêm cặp random giữ nguyên tỷ lệ lớp.
3. **Tách policy khỏi chất lượng bank.** Trên cùng pool có nhãn ẩn, tính oracle full-label cho mỗi grid, đo có tồn tại cấu hình đạt và byte thấp nhất. Trên lưới lồng nhau, cùng baseline, split và ràng buộc, optimum byte của joint không thể cao hơn dim khi dim khả thi. Nếu ngược lại, kiểm missing candidate, code, early stop và định nghĩa byte. Query theo random, disagreement, CODA nếu phù hợp và policy của nhóm, chỉ đổi một thành phần mỗi lượt. Đếm cả chi phí tính prediction trước mở nhãn.
4. **Chốt outcome có ích.** Với mỗi lô, ghi thành công khi chọn được model trong q nhãn, ≤B byte và D trên lô mới ≤τ. Báo chênh tỷ lệ thành công theo cặp, số lần chỉ mỗi bên thắng, số lần không quyết định, số lần chứng nhận trên pool nhưng trượt lô mới. Tách câu hỏi đạt B khỏi tối thiểu byte giữa các cấu hình cùng đạt. Nếu chưa có B, q hoặc chi phí nhãn thật, chỉ vẽ bảng trade-off, không đặt ngưỡng hậu nghiệm.
5. **Định lượng bất định.** Tách dataset, báo trung bình, median, độ phân tán và số cặp. Dùng paired resampling theo nguồn độc lập khi đủ cụm. Tính lại max qua lớp trong từng lần, báo khoảng đồng thời nếu cam kết từng lớp. Không bootstrap 15 seed trùng ảnh như 15 population độc lập. Nếu ước lượng quá rộng, ghi chưa đủ lực phân biệt. Ngưỡng thực tế nhỏ nhất có ý nghĩa là vượt được trần thiết bị hay tránh một đợt gán nhãn có chi phí đã biết. Cần chốt trước khi xem lô mới.
6. **Quyết định.** Nếu full-label oracle không đem lại lợi ích dưới B, dừng tối ưu X1 ở setting đó. Nếu oracle thắng nhưng query tốn, kiểm cơ chế mẫu số. Nếu đạt trên pool nhưng trượt lô mới, so XG02 và XG03, tách selection bias với shift bằng lô cùng nguồn rồi khác nguồn. Nếu một lớp liên tục thất bại mới mở XG04. Nếu ích lợi biến mất khi tính vòng cập nhật, báo giới hạn XG05.

**Câu có thể trình bày với thầy.** “Nhóm đang kiểm tra khi nào mở rộng từ chọn chiều sang chọn cả mẫu giúp đáp ứng giới hạn bộ nhớ và recall trên lô mới ở cùng ngân sách xác minh. Các nghiên cứu trước đã xử lý nén, lựa chọn có kiểm soát rủi ro và phân bổ mẫu. Nhóm sẽ kiểm riêng ảnh hưởng của số ứng viên, thông tin về số mẫu từng lớp và thay đổi hình học của prototype.” Để chuyển sang D5 còn cần kiểm được dữ liệu, công trình gần nhất chưa đọc, ngưỡng có chủ sở hữu và phản biện độc lập theo [PLAN §5](../../.tmb/PLAN.md).
