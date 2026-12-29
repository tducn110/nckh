# Nhật ký rà paper ngày 26/12/2026

[Review](review.md) · [Evidence Matrix](evidence.csv) · [Protocol dự án](../../notes/review-protocol.md)

## Phạm vi và độ phủ

Tìm theo câu hỏi, reverse search theo phương pháp tương đương và tình huống thất bại. Đơn vị ưu tiên là một ảnh, một nhãn, model đã cố định khi kiểm nhãn. Giữ bài khác domain nếu nó đã giải chính cơ chế cần bác bỏ. Ghi riêng retrieval, training coreset, deployment, classification và selective prediction. Không gộp effect size. Ngày rà là 26/12/2026, không có bằng chứng index cập nhật đầy đủ đến hết ngày này.

- **Nội bộ.** Chỉ đối chiếu file trong workspace hiện tại, gồm tasks, .tmb, topics, notes, logs, latex, daily và ytd. Chưa tìm thấy X1_X2.html, runs.csv, Literature_review_29-12_v4.md khi kiểm kê trước khi thêm bản mới. Không dùng dữ liệu Drive hoặc CoChat. Bản thảo luận lưu link Library để truy dấu, không dùng làm nguồn tái tính.
- **Google Scholar.** Năm URL tìm kiếm bị từ chối bởi công cụ web. Trình duyệt không khả dụng, kiểm tra HTTP truy vấn đầu trả 403. Chưa đọc được kết quả Scholar. Năm truy vấn có thể chạy lại dưới đây.
  - [GS1](https://scholar.google.com/scholar?q=%22prototype%20selection%22%20%22dimensionality%20reduction%22%20validation%20cost%20nearest%20neighbor) `"prototype selection" "dimensionality reduction" validation cost nearest neighbor`
  - [GS2](https://scholar.google.com/scholar?q=%22neighborhood%20preservation%22%20dimensionality%20reduction%20classification%20accuracy%20nearest%20neighbor) `"neighborhood preservation" dimensionality reduction classification accuracy nearest neighbor`
  - [GS3](https://scholar.google.com/scholar?q=%22prototype%20selection%22%20%22before%22%20%22after%22%20PCA%20instance%20selection%20order%20feature%20selection) `"prototype selection" "before" "after" PCA instance selection order feature selection`
  - [GS4](https://scholar.google.com/scholar?q=adaptive%20%22prototypes%20per%20class%22%20allocation%20imbalanced%20nearest%20neighbor%20classification) `adaptive "prototypes per class" allocation imbalanced nearest neighbor classification`
  - [GS5](https://scholar.google.com/scholar?q=model%20compression%20inference%20%22break-even%22%20training%20cost) `model compression inference "break-even" training cost`
- **arXiv.** Tìm bằng chỉ mục học thuật toàn văn và site:arxiv.org, đọc PDF gốc trực tiếp từ arXiv cùng bản proceedings hoặc bản tác giả cho các bài khác. Khi truy vấn dài trả trống, rút gọn từ khóa và tra theo trích dẫn. Kết quả arXiv không đồng nghĩa peer review.
- **Trích xuất.** 24 công trình giữ cho ma trận, 25 dòng vì NUCS có hai câu hỏi khác nhau. Đã mở PDF và kiểm phần liên quan, chưa đánh dấu bất kỳ bài mới nào full read theo R2. Kiểm thêm bằng ảnh render của Pareto Testing tr.9, SqueezeFit tr.18, NUCS tr.8, Müksch tr.8, Li tr.6. Dữ liệu ở CSV theo từng claim, tách giới hạn tác giả/phạm vi thiết kế và nhận xét của người đọc. Các phiên bản chung một bài tính một. Dẫn lại bài trong repo bằng P-ID cũ. Không tăng số dòng verified chung.
- **Phương pháp.** [Robinson et al.](https://pubmed.ncbi.nlm.nih.gov/21937195/) đã kiểm đoạn abstract được lập chỉ mục về PICOS và bốn lý do. [NBK62473](https://www.ncbi.nlm.nih.gov/books/NBK62473/) trong thảo luận là mục Seven Questions của báo cáo, [PDF AHRQ](https://effectivehealthcare.ahrq.gov/sites/default/files/pdf/research-gaps_research.pdf) đòi xác minh. [Petersen et al.](https://ebse.webspace.durham.ac.uk/ebse-bibliography/guidelines-for-conducting-systematic-mapping-studies-in-software-engineering-an-update/) kiểm abstract tại EBSE. [Wohlin 2014](https://www.wohlin.eu/ease14.pdf) kiểm đoạn lập chỉ mục về references/citations, chưa đọc trọn PDF. Không dùng các nguồn phương pháp làm bằng chứng kết quả classifier.

## Đường lần nguồn và phản chứng

| Hướng | Lần ngược | Rà bài sau và tương đương | Giới hạn |
|---|---|---|---|
| XG01 | E09 tr.19–20 dẫn E05/E06 và linear threshold. E08 dẫn E07 | E02 → E03, E07 → E08, E05/E06 → E09. Tìm thêm constrained active selection E04 | [Certified Stopping for Active Model Selection](https://openreview.net/pdf?id=n7HVyAoPNh) và forum yêu cầu browser verification. [Trang thứ cấp](https://acceptodds.com/papers/iclr2027-60682) chỉ dùng tìm link. Không lấy điểm review hay kết luận tương đương |
| XG02 | [SNC §2](https://jmlr.csail.mit.edu/proceedings/papers/v32/kusner14.pdf) dẫn NCA E11 | Rà SqueezeFit E12 và preservation E13. [QPAD](https://arxiv.org/pdf/2504.16335) giữ cho retrieval | Chưa có cùng protocol cho overlap, margin, recall và query cost |
| XG03 | E15 §6 dẫn E02 và SNC, đối chiếu với LDPP E01 | E02 → E15. E14 trực tiếp bàn order. E16 mở sang selector theo hình học | Không xác lập chuỗi citation trực tiếp E14 → E16. [Genetic algorithms in feature and instance selection](https://scholars.ncu.edu.tw/en/publications/genetic-algorithms-in-feature-and-instance-selection/) chỉ đọc abstract |
| XG04 | Kiểm E17, E20, E18–19, tách chọn training data với bank triển khai | Bài tương tự [RMM](https://arxiv.org/pdf/2301.05792) xử lý incremental memory, E22 phân bổ trong lớp 3D | Chưa có forward citation hoàn chỉnh cho NUCS, REDUCR. Không dùng 3D làm benchmark 2D |
| XG05 | E23 định nghĩa TEC và IEC, E24 phân rã chi phí | Rà bài sau theo break-even, TinyML, E25 đo trên thiết bị. Loại LLM và dịch máy khỏi đối chứng số | Các nghiên cứu tính chi phí trên biên khác nhau. Chưa xác nhận citation trực tiếp của mọi cặp |

**Điểm dừng.** Lượt last1–5 kiểm lại theo setting, giữ RMM làm tài liệu liên quan. Chưa đạt saturation có kiểm chứng. Còn thiếu citation graph đầy đủ và second reader, đặc biệt cho XG03–05. Thiếu truy cập khác với không có bài. Nếu có bản gốc Certified Stopping, so thứ tự ưu tiên cost/accuracy, loại threshold, known class totals, feasible set, điều kiện dừng và guarantee trước khi dùng từ novelty.

## Danh mục PDF đã trích

- [E01 · Villegas & Paredes 2008 · Simultaneous Learning of a Discriminative Projection and Prototypes for Nearest-Neighbor Classification](https://iacl.ece.jhu.edu/proceedings/cvpr2008/papers/250.pdf) — §§2–3, Table 1.
- [E02 · Gupta et al. ICML 2017 · ProtoNN](https://proceedings.mlr.press/v70/gupta17a/gupta17a.pdf) — Tables 1–2, Fig. 3, Remark 1, §7.
- [E03 · Müksch et al. 2020 · Quantitative Analysis of Image Classification Techniques for Memory-Constrained Devices](https://arxiv.org/pdf/2005.04968) — §5.2, Tables 4 và 7 tr.8, §6.
- [E04 · Bennett et al. WSDM 2017 · Algorithms for Active Classifier Selection](https://pages.cs.wisc.edu/~jerryzhu/pub/wsdm-2017-bennett-et-al.pdf) — Figs 1–2, phần kết.
- [E05 · Kossen et al. ICML 2021 · Active Testing](https://proceedings.mlr.press/v139/kossen21a/kossen21a.pdf) — §5.3 Fig.6, §5.5 Fig.8.
- [E06 · Kay et al. 2025 · Consensus-Driven Active Model Selection](https://arxiv.org/pdf/2507.23771) — Table 1, supplement Table 2.
- [E07 · Laufer-Goldshtein et al. 2022 · Efficiently Controlling Multiple Risks with Pareto Testing](https://arxiv.org/pdf/2210.07913) — Prop.5.1, Eqs.6–9, Fig.5 trang 9.
- [E08 · Laufer-Goldshtein et al. 2023 · Risk-Controlling Model Selection via Guided Bayesian Optimization](https://arxiv.org/pdf/2312.01692) — §7 Fig.3, App. Fig.C.4.
- [E09 · Kuboyama 2026 · How Many Labels Does Model Choice Need? Certificates and Budgets for Selective Prediction](https://arxiv.org/pdf/2609.18622) — Table 1, related work pp.19–20.
- [E10 · Cawley & Talbot JMLR 2010 · On Over-fitting in Model Selection and Subsequent Selection Bias in Performance Evaluation](https://www.jmlr.org/papers/volume11/cawley10a/cawley10a.pdf) — Fig.2.
- [E11 · Goldberger et al. NeurIPS 2004 · Neighbourhood Components Analysis](https://www.cs.toronto.edu/~hinton/absps/nca.pdf) — §4, Fig.1.
- [E12 · McWhirter et al. 2018 · SqueezeFit](https://arxiv.org/pdf/1812.02768) — Fig.4, Table 1 PDF tr.18.
- [E13 · H. Zhang & Zhao · RAE, PDF ghi ICLR 2026](https://arxiv.org/pdf/2509.25839) — Def.2 Eqs.3–4, §4.2 Table 1.
- [E14 · Kordos 2016 · Data Selection for Neural Networks](https://kordos.com/pdf/2017_TFML_Data_Selection_Neural_Networks_Kordos.pdf) — tr.160–161, §§7–8.
- [E15 · Ghose 2024 v3 · Data Selection: A General Principle for Building Small Interpretable Models](https://arxiv.org/pdf/2210.03921) — §6 Fig.3 và mô tả RBFN.
- [E16 · Eckert & Ceyhan v2 2026 · Prototype Selection Using Topological Data Analysis](https://arxiv.org/pdf/2511.04873) — §4.2 Tables 7–8.
- [E17 · Kuncheva et al. 2019 · Instance selection improves geometric mean accuracy](https://pure.bangor.ac.uk/ws/portalfiles/portal/22552346/2019_Instance_selecton_improves_geometric_mean_accuracy.pdf) — Table 2 và Conclusions.
- [E18–19 · H. Zhang et al. 2025 · Non-Uniform Class-Wise Coreset Selection for Vision Model Fine-tuning](https://arxiv.org/pdf/2504.13234) — Tables 2–4 trang 8.
- [E20 · Bankes et al. NeurIPS 2024 · REDUCR](https://papers.neurips.cc/paper_files/paper/2024/file/96ddbf813f042e8ff891b4d6f7149bb6-Paper-Conference.pdf) — Table 1, Fig.6.
- [E21 · Hooker et al. 2019, v3 2021 · What Do Compressed Deep Neural Networks Forget?](https://arxiv.org/pdf/1911.05248) — Fig.2 và đoạn class recall trang 6 PDF.
- [E22 · W. Zhang & Kubo 2026 · MAPA](https://arxiv.org/pdf/2611.09956) — Table 3 và § phân tích severity.
- [E23 · B. Li et al. 2021 · Full-Cycle Energy Consumption Benchmark for Low-Carbon Computer Vision](https://arxiv.org/pdf/2108.13465) — §4.1 Table 3 trang 6.
- [E24 · Liu & Han 2026 · Are Coreset Selection Methods Worth Their Cost?](https://arxiv.org/pdf/2609.22894) — §§4.1,4.4, App.I.
- [E25 · Fernandez et al. 2026 · A Comparative Study of CNN Optimization Methods for Edge AI](https://arxiv.org/pdf/2604.14789) — Table 5.

## Truy vấn thực chạy

seed là bài trong bản bàn, snn là reference từ SNC. Mã cục bộ độc lập với S01–S26 của nhóm. Cột “Mục trả về” đếm bản ghi hoặc đoạn có mã nguồn trong phản hồi công cụ, có thể trùng bài và bị cắt. Tổng số hit trên database và số title đã screen riêng sau dedup không được ghi nhận đầy đủ. Dấu — ở cột giữ nghĩa là không thêm dòng trực tiếp vào ma trận từ truy vấn ấy. Không diễn giải thành bằng chứng vắng mặt. Bài lệch domain, sai metric, trùng, thiếu bản gốc hoặc chỉ là tutorial không dùng làm bằng chứng định lượng.

| ID | Kênh | Query | Mục trả về | Giữ hoặc ghi chú |
|---|---|---|---:|---|
| ax0 | arXiv | `active model selection fixed pool label budget certified stopping classifier selection risk control class recall` | 0 | Rút gọn → aa0 |
| ax1 | arXiv | `nearest neighbor projection dimensionality reduction classification decision preservation neighborhood margin loss images` | 0 | Rút gọn → aa1 |
| ax2 | arXiv | `prototype selection order dimensionality reduction nearest neighbor PCA joint projection instance selection` | 0 | Rút gọn → aa2 |
| ax3 | arXiv | `adaptive prototype allocation class wise coreset selection worst-class accuracy rare class imbalance image classification` | 0 | Rút gọn → aa3 |
| ax4 | arXiv | `model compression energy inference break even cost coreset selection overhead image classification` | 0 | Rút gọn → aa4 |
| s0 | web | `"Certified Stopping for Active Model Selection" openreview` | 8 | hold OpenReview |
| s1 | web | `joint prototype selection dimensionality reduction classification nearest neighbors Villegas storage joint search` | 18 | E01 |
| s2 | web | `PCA dimensionality reduction nearest neighbor classification neighborhood preservation accuracy projection evaluation label preservation` | 20 | — |
| s3 | web | `order of instance selection and feature selection first comparison simultaneous sequential k nearest neighbor` | 18 | — |
| s4 | web | `class-wise prototype budget allocation adaptive prototypes per class nearest neighbor imbalanced classification worst class` | 18 | balanced GA, đọc một phần |
| s5 | web | `compression model inference break even cost amortization energy model optimization inference model selection cost` | 24 | — |
| d2 | web | `classification friendly dimension reduction nearest neighbor accuracy preservation random projection margin compressive classification nearest neighbor labels pdf` | 18 | SNC → NCA |
| d3 | web | `"instance selection" "feature selection first" order nearest neighbor pdf comparison` | 13 | E14 |
| d4 | web | `"number of prototypes per class" adaptive allocation prototype nearest neighbor LVQ class complexity pdf` | 18 | — |
| d5 | web | `"break-even" pruning energy inference cost compression image classification amortize inference ResNet pruning cost` | 14 | — |
| e1 | web | `constrained model selection cost testing model compression risk control calibration Pareto testing model compression label efficient learn then test 2026` | 21 | E07 |
| e2 | web | `"neighborhood preservation" "classification accuracy" projections dimensionality reduction nearest neighbors labels local pdf t-sne` | 16 | — |
| e3 | web | `"prototype selection" "PCA" order before after nearest neighbor classification PCA selection Villegas joint baseline` | 16 | — |
| e4 | web | `class adaptive coreset selection allocation budget image classification difficulty CIFAR class-wise allocation worst accuracy` | 18 | E18, E19, E24 |
| e5 | web | `"inferences" "break-even" quantization compression energy model training inference vision energy savings model optimization point` | 13 | đối chiếu cost |
| f0 | web | `"certified stopping" "active model selection" site:openreview.net OR site:arxiv.org` | — | chưa xác minh |
| f1 | web | `"risk-controlling model selection" "pruning" compression networks classification caliration pareto cost labels certification 2026` | 9 | — |
| f2 | web | `"nearest neighbor" "classification" dimensionality reduction quality measure class label preservation trustworthiness knn accuracy dimensionality reduction evaluation "projection" images Jeon` | 18 | metric |
| f3 | web | `"instance selection" "order" feature selection first instance selection first KNN ICF classification order comparison sequential pdf` | 16 | — |
| f5 | web | `"Full-Cycle Energy Consumption Benchmark" arxiv break even low carbon` | 16 | E23 |
| q0 | web | `Robinson framework research gaps insufficient imprecise biased inconsistent evidence AHRQ Petersen guidelines systematic mapping 2015` | 19 | AHRQ |
| q1 | web | `site:arxiv.org Risk Controlling Model Selection Guided Bayesian Optimization labels Pareto testing` | 10 | E08 |
| q3 | web | `"dimensionality reduction" "prototype selection" "first" LDPP sequential classification PCA feature extraction prototypes performance nearest neighbors order` | 17 | — |
| q4 | web | `site:arxiv.org "worst-class" "coreset" selection class budget worst-class accuracy allocation classification max min` | — | — |
| q6 | web | `site:arxiv.org nearest neighbor classification preservation decision dimensionality reduction projections image classification nearest neighbor margin compressive` | 10 | E12 |
| q7 | web | `site:arxiv.org label efficient evaluation model selection fixed pool guaranteed stopping active model selection 2026 top accuracy cost constraint` | 8 | E09 |
| q8 | web | `site:arxiv.org 2026 Pareto Testing adaptive risk controlling model selection label efficient cost learn then test` | 8 | — |
| w1 | web | `Wohlin 2014 Guidelines snowballing pdf forward backward EASE systematic literature studies` | 19 | Wohlin |
| w2 | web | `Petersen 2015 guidelines systematic mapping software engineering pdf mapping review` | 18 | Petersen |
| w3 | web | `"worst-class" "coreset selection" class allocation minimax class budget classes accuracy classifier classification worst case prototypes balanced` | 16 | — |
| w4 | web | `"nearest neighbor" "prototype" selection per class number prototypes allocation imbalanced LVQ budget dynamic number class adaptive class allocation k-NN class recall` | 19 | — |
| w5 | web | `"neighborhood preservation" "label" Jeon class trustworthiness label continuity reliability projection measured classification accuracy site:arxiv.org` | 6 | — |
| w6 | web | `"Pareto Testing" label-efficient model selection e-values learn then test anytime testing unlabeled calibration semi supervised prediction risk control 2026` | 13 | — |
| r1 | web | `active testing estimate recall F1 precision importance sampling Sawade active evaluation recall rare classes classification validation labels` | 20 | — |
| r2 | web | `"model selection" active testing constraints "recall" label efficient fixed pool F1 recall exact certification model evaluation active sampling safety strata` | 12 | E04 |
| r3 | web | `"prototype allocation" nearest neighbor classification class prototypes allocation adaptive vector quantization allocation LVQ imbalanced dataset per class` | 18 | E22 |
| r4 | web | `"instance selection" "prototype selection" "class imbalance" optimizing geometric mean nearest neighbor classifiers imbalanced data class-wise prototype selection nearest neighbor accuracy balanced G-mean` | 18 | E17 |
| r5 | web | `site:arxiv.org "Nearest Neighbor" joint sample feature compression nearest neighbors dimensionality reduction prototype selection learning cost trade off order projection 2025 2026` | 7 | hold, khác scope |
| r6 | web | `site:arxiv.org "fixed pool" "active model selection" stopping certificates label cost recall testing 2026 exact comparison` | — | chưa xác minh |
| r7 | web | `site:arxiv.org model compression optimization latency break even inference cost pruning edge AI image classification end-to-end performance cost memory validation` | 10 | E25 |
| aa0 | arXiv | `"active model selection"` | 12 | E06 |
| aa1 | arXiv | `"nearest neighbor" "dimensionality reduction"` | 12 | — |
| aa2 | arXiv | `"prototype selection" projection` | 12 | — |
| aa3 | arXiv | `"worst-class" data selection` | 12 | E20 |
| aa4 | arXiv | `"inference" "break-even"` | 12 | — |
| ab0 | web | `site:arxiv.org "active model selection"` | 8 | trùng CODA |
| ab1 | web | `site:arxiv.org "nearest neighbor" "dimensionality reduction"` | 10 | E13 |
| ab2 | web | `site:arxiv.org "prototype selection" projection` | 10 | E16 |
| ab3 | web | `site:arxiv.org "worst-class" data selection` | 6 | — |
| ab4 | web | `site:arxiv.org "inference" "break-even"` | 6 | — |
| z0 | arXiv | `"certified stopping" "model selection"` | 12 | — |
| z1 | arXiv | `"Pareto Testing" label efficient` | 12 | — |
| z2 | arXiv | `"SqueezeFit" nearest neighbor` | 12 | — |
| z3 | arXiv | `"ProtoNN" prototype projection` | 12 | E03, E15 |
| z4 | arXiv | `"REDUCR" worst-class accuracy` | 12 | — |
| z5 | arXiv | `"Full-Cycle Energy Consumption" image compression` | 12 | — |
| z6 | arXiv | `"feature selection" "instance selection" sequential` | 12 | — |
| z7 | arXiv | `"recall" active evaluation model selection guarantees` | 12 | — |
| last1 | web | `site:arxiv.org "model selection" "label" active constrained certification recall "fixed" partial labels disagreement 2026 model accuracy selection` | 6 | — |
| last2 | web | `site:arxiv.org classification k-nearest neighbor "decision" vote stability preserving neighbors margin robustness nearest neighbor dimensionality reduction classifier compression` | 10 | — |
| last3 | web | `site:arxiv.org "prototype selection" "dimensionality reduction" order sequential PCA before after compression nearest-neighbor selection feature selection prototypes` | 5 | — |
| last4 | web | `site:arxiv.org training-free class incremental memory allocation exemplar budgeting nearest class mean worst class recall class-wise exemplar selection memory budget difficult classes` | 10 | RMM, khác setting |
| last5 | web | `site:arxiv.org model selection full lifecycle energy inference "break-even" image classification optimization 2026 pre deployment costs` | 6 | — |
| method | web | `Robinson Saldanha Mckoy research gaps insufficient imprecise biased inconsistency right information PubMed 2011` | 18 | Robinson |
