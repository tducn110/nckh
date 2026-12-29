# Cẩm nang Đọc Toàn bộ Codebase Nghiên cứu (`READING.md`)

**Cập nhật:** 29/12/2026 *(Đồng bộ hoàn chỉnh đến mốc `S30` & bản bàn giao phản biện [FINAL.md](FINAL.md) + kiểm toán L1–L4 `PLAN1.md`: **53 tệp** trong kho, **81 dòng bằng chứng xác thực** `P01-C1`–`P70-C1`, **72 mục BibTeX**, 25+3 dòng cục bộ `E01`–`E25`/`N01`–`N03`, 16 mã ứng viên `G1`–`G9`/`H1`–`H2`/`XG01`–`XG05`, phán quyết tiền-`D4.5`: **giữ `G1` ở `D4` để kiểm thêm trước khi mở `D5`**, **0 thí nghiệm GPU/CPU đã chạy**)*.  
**Mục đích của tài liệu này:** Đây là **bản đọc hoàn chỉnh và tự đủ cho toàn bộ codebase `nckh`**. Bạn có thể đọc tuần tự từ Phần 1 đến Phần 8 để hiểu trọn vẹn cơ chế kỹ thuật, con số gốc, mã kiểm chứng, giải phẫu `research gap` và quyết định `D5` của toàn bộ dự án mà không bị đứt mạch, đồng thời bấm trực tiếp vào từng liên kết để mở tệp nguồn gốc tương ứng.

---

## Cách dùng nhanh tài liệu này (3 lộ trình theo mục tiêu)

1. **Đọc nhanh 15 phút để nắm toàn cảnh và quyết định tiền-`D4.5`:** Đọc trực tiếp **[FINAL.md](FINAL.md)** (bản bàn giao phản biện chủ quản ngày 28/12 sau `S30`: giữ `G1` ở `D4`) $\to$ **Bảng Thứ tự Đọc** (mục `#15`–`#20`, `#53`) $\to$ Phần 5 & Phần 6 ([D5_reason.md](D5_reason.md) & [latex/main_vi.pdf](latex/main_vi.pdf)) $\to$ Phần 8 ([.tmb/DELEGATES.md](.tmb/DELEGATES.md) gói `L4`).
2. **Đọc học nền tảng cơ chế từ đầu (`D1`–`D3`, tách khỏi các hướng gap):** Đọc Phần A (Phương pháp đọc) $\to$ Phần 1 $\to$ Phần 2 (đúng mạch `P01 -> P02 -> P04b/P04 -> P03`, rồi `P05`–`P08`) $\to$ Phần 3 (4 bảng so sánh `D3.1`–`D3.4` & chế độ thất bại 2024–2026).
3. **Đọc kiểm toán độc lập (vai trò `second reader`):** Đọc Phần 1 ([review-protocol.md](notes/review-protocol.md)) $\to$ Phần 4 ([evidence.csv](notes/evidence.csv), [verification-audit.md](notes/verification-audit.md) & [source-search-history.md](logs/source-search-history.md)) $\to$ Phần 7 (chạy thử [check.py](tasks/task2612/check.py)) $\to$ Phần 8 (nhận việc trong [.tmb/DELEGATES.md](.tmb/DELEGATES.md)).

---

## Phần A — Hướng dẫn Phương pháp Đọc, Nghiên cứu & Tricks/Tips Hiệu quả

Quy tắc số 1 của đọc tài liệu khoa học: **đừng bao giờ đọc một paper hay một codebase dài theo kiểu tuyến tính từ chữ đầu đến chữ cuối trong một lần ngồi.** Áp dụng đúng quy trình 4 lớp dưới đây (đã được kiểm chứng rộng rãi trong khoa học máy tính và gắn trực tiếp vào kho `nckh`):

### A.1. Bốn phương pháp đọc & nghiên cứu chuẩn học thuật

1. **Phương pháp 3 lượt — Three-Pass Approach (S. Keshav, *ACM SIGCOMM CCR* 2007):**
   - **Pass 1 (`5–10 phút` — Quét toàn cảnh):** Chỉ đọc *Title, Abstract, Introduction, toàn bộ tiêu đề mục/tiểu mục, Conclusion* và lướt *References*. Kết thúc Pass 1 phải trả lời được **5C**: `Category` (bài thuộc loại nào: đo lường, hệ thống, lý thuyết hay khảo sát?), `Context` (nối với công trình nào?), `Correctness` (giả định có vẻ hợp lý không?), `Contributions` (đóng góp chính là gì?), và `Clarity` (viết có rõ không?).
   - **Pass 2 (`~1 giờ` — Nắm nội dung cốt lõi, tạm bỏ chứng minh toán nặng):** Xem kỹ mọi hình vẽ, đồ thị, bảng biểu (kiểm tra trục, đơn vị, `error bars`), đọc phần còn lại để hiểu luồng phương pháp, đánh dấu các tài liệu trích dẫn cần đọc thêm. Kết thúc Pass 2 phải tóm tắt được lập luận chính và bằng chứng cho người khác hiểu.
   - **Pass 3 (`1–5 giờ` — Tái tạo ảo / Virtual Re-implementation):** Tự dựng lại phương pháp, phép tính hoặc code từ đầu, soi từng giả định ẩn và tìm lỗi/giới hạn mà tác giả né tránh.
   - **Quy tắc phân bổ công sức `80 / 15 / 5`:** Trong một đợt tìm tài liệu, khoảng **80%** bài chỉ dừng ở Pass 1 (đủ để loại hoặc xếp nhóm), **15%** đọc đến Pass 2, và chỉ **5%** bài trụ cột hoặc đối thủ trực tiếp mới đọc Pass 3.

2. **Chiến lược đọc song song nhiều bài cho ML/DL (Andrew Ng, Stanford CS230 Lecture 8):**
   - Gom trước một danh sách `5–10` bài cùng nhánh rồi chạy **Pass 1 cho tất cả** trước khi đọc sâu một bài đơn lẻ — giúp nhìn ra bản đồ chung và tránh sa lầy vào một bài ngoại lệ.
   - Luôn đọc **Title + Abstract + Figures/Tables** ngay từ phút đầu vì trong CV/ML hầu hết kiến trúc pipeline và số đo đều gói gọn trong hình và bảng.
   - Sau mỗi bài tự kiểm bằng **4 câu hỏi chốt:** *(1) Tác giả muốn giải quyết điều gì? (2) Thành phần cốt lõi của cách làm là gì? (3) Ta dùng lại được gì cho đề tài của mình? (4) Trích dẫn nào cần lần tiếp?*
   - **Nấc thang tích lũy:** Đọc `5–20` bài giúp bạn hiểu đủ để cài đặt một hướng; đọc `50–100` bài giúp nhìn ra bức tranh toàn ngành để đặt câu hỏi nghiên cứu mới *(kho `nckh` hiện đã tích lũy 81 dòng `P01`–`P70` + 25+3 dòng cục bộ)*. Với bài lõi cần làm chủ toán/code: gấp bài lại, tự dẫn lại công thức trên giấy trắng hoặc viết script kiểm chứng nhỏ (như [check.py](tasks/task2612/check.py)).

3. **Khung bóc tách thực nghiệm `QALMRI` (Kosslyn & Ochsner):**
   Dùng làm mẫu ghi chú cho mọi bài thực nghiệm để chuyển văn bản dài thành chuỗi logic bác bỏ được:
   - **Q (`Question`):** Tách rõ *Broad Question* (`Scoping Question`) và *Specific Question* (`Falsifiable RQ`).
   - **A (`Alternatives`):** Những giả thuyết cạnh tranh nào đang được đặt lên bàn cân?
   - **L (`Logic`):** Suy luận *Nếu–Thì*: *"Nếu giả thuyết A đúng thì phương pháp M sẽ cho ra X; nếu B đúng thì ra Y."*
   - **M (`Method`):** Dữ liệu, cách chia tập (`split`), biến giữ cố định (`frozen`), biến thay đổi (`intervention`), baseline.
   - **R (`Results`):** Kết quả đo thực tế kèm đúng **mẫu số, đơn vị và khoảng tin cậy**.
   - **I (`Inferences`):** Kết quả chứng minh được gì và **CHƯA** chứng minh được gì? *(Chữ `I` chính là chỗ lộ ra `Research Gap`.)*

4. **Vòng lặp biến bài đọc thành `Research Gap` (đang vận hành trong kho `nckh`):**
   - **Backward & Forward Snowballing (Wohlin, EASE 2014):** Từ bài hạt giống (`seed paper`), đi ngược danh mục References để hiểu gốc cơ chế (`Backward`) và đi xuôi các bài trích dẫn nó qua OpenAlex/arXiv (`Forward`, như lượt `S24`–`S25`) để kiểm tra xem lỗ hổng đã bị giải trong năm 2025–2026 chưa.
   - **Ma trận bằng chứng cố định (AHRQ/Robinson 2011 `PICOS`):** Không để kiến thức nằm rời trong từng file PDF — đọc xong bài nào, ép ngay vào 1 dòng 10 cột trong [notes/evidence.csv](notes/evidence.csv) (gồm cả cột `limitation`).
   - **Phản biện ngược (`Counterevidence-First`):** Thấy một ý tưởng hay, việc đầu tiên là tự viết 2 truy vấn arXiv/OpenAlex để **cố chứng minh đã có người làm rồi** (như lượt `S29` kiểm `LipCache` + `CascadePerturb` + `GATEKEEPER` + `Model Stitching`) thay vì chỉ tìm bài ủng hộ mình.

### A.2. Sáu Tricks & Tips thực chiến khi đọc tài liệu tiếng Anh & codebase `nckh`

1. **Trick 1 — Đọc Hình/Bảng trước, tự đoán kết luận rồi mới đọc chữ:** Mở bất kỳ PDF hoặc báo cáo nào, nhìn `Fig. 1` (sơ đồ luồng), bảng kết quả chính và mục `Limitations` trước. Tự đoán bài báo nói gì trong 3 phút rồi mới đối chiếu văn bản — não bạn chuyển từ đọc thụ động sang kiểm chứng chủ động.
2. **Trick 2 — Checklist "4 Từ Khóa Bẫy" chống bỏ sót khi đọc lướt (`skim`) tiếng Anh (theo [AGENTS.md](AGENTS.md)):** Khi `skim` tiếng Anh, rất dễ lướt qua 4 loại cụm từ quyết định ý nghĩa kỹ thuật — hãy luôn dừng mắt và đánh dấu chúng:
   - *Từ khóa giới hạn phạm vi (`Scope qualifiers`):* `prespecified`, `closed-vocabulary`, `i.i.d.`, `in-distribution`, `GuardNet-side` vs `MainNet-side` *(vd thực tế: `LipCache` Remark 5.2 chỉ chứng nhận nội bộ `GuardNet`, không phải `MainNet`)*.
   - *Từ khóa mẫu số & tập con (`Denominators & subsets`):* `accepted cases`, `automatic coverage`, `per-class`, `worst-class`, `conditional` *(vd: `LipCache` báo overall agreement `0.967`, nhưng chia cho hit rate `0.342` thì bất đồng trên cache hit là `9.65%`; `P03` lỗi `1%` chỉ tính trên `87.9%` mẫu chấp nhận)*.
   - *Từ khóa yếu tố gây nhiễu (`Confounds`):* `learned transforms`, `source-aware split`, `writer-disjoint`, `training recipe` *(vd: `ConvNeXt` `P42-C1` chỉ đổi recipe đã tăng `ResNet-50` `+2.7 pp`)*.
   - *Từ khóa rẽ nhánh quyết định (`Decision terms`):* `abstention`, `rejection`, `tie-breaking`, `fallback`, `deferral`.
3. **Trick 3 — Đọc ngược từ `Limitations`, `Remark` và `Table Footnotes` để tìm Gap nhanh gấp 3 lần:** `Abstract` và `Introduction` luôn nhấn mạnh điểm mạnh; nơi mô hình gãy thường được tác giả ghi thật nhất ở `Limitations`, `Remark`, chú thích dưới bảng hoặc `Appendix` (vd: `LipCache` Remark 5.2 tr. 9 & Fig. 10 tr. 16; `SubpopBench` `model_selection.py` dòng 247).
4. **Trick 4 — Luật "1 phép tự kiểm số học cho mỗi bài trụ cột":** Đừng tin tròn con số tóm tắt; hãy tự bấm máy kiểm lại ít nhất một tỷ lệ hoặc hiệu số trong bảng gốc (như `102/2,007 = 5.082%` ở `P03`, `0.033/0.342 = 9.65%` ở `LipCache`, hay `12/24` nhóm tie ở `VIBES`). Tự tính lại một con số giúp nhớ cơ chế sâu gấp nhiều lần đọc chay.
5. **Trick 5 — Giữ nguyên thuật ngữ tiếng Anh chuẩn trong ghi chú tiếng Việt:** Luôn giữ nguyên các từ khóa chuẩn (`worst-class recall`, `data leakage`, `abstention`, `calibration`, `ECE`, `certified reuse radius`, `model cascade`) khi ghi chú. Việc này tránh hiểu sai nghĩa khi dịch và cho phép bạn ném thẳng từ khóa đó lên arXiv/OpenAlex để tra cứu.
6. **Trick 6 — Kiểm tra hiểu thật bằng "Feynman 3 câu":** Sau khi đọc xong mỗi tệp quan trọng (hoặc mỗi chặng), gấp tài liệu lại và tự nói/viết đúng 3 câu: *(1) Đầu vào/đầu ra là gì? (2) Cơ chế chính chạy ra sao? (3) Khi nào nó thất bại hoặc không áp dụng được?* Chỗ nào ngập ngừng thì quay lại đọc Pass 2 đúng đoạn đó.

---

## Phần B — Bảng Thứ tự Đọc Hoàn chỉnh Toàn bộ 53 Tệp Codebase (`#01`–`#53`)

Bảng dưới đây liệt kê **đầy đủ 100% các tệp trong codebase (53/53 tệp, không tính `READING.md`)** theo đúng thứ tự đọc tuần tự từ `#01` đến `#53`, gắn rõ mức Pass theo phương pháp Keshav và phân tách vùng lưu trữ (`Repo chung` vs `Cục bộ gitignored`):

| STT | Chặng / Nhóm | Tệp (Link trực tiếp) | Vai trò & Nội dung chính | Mức đọc đề xuất | Vùng lưu trữ |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **01** | Chặng 0 · Khởi động | [README.md](README.md) | Cổng vào kho: trạng thái branch `tducn`, mốc 24–27/12, danh sách gap mở & quy trình Git/PR | Pass 1 (`5p`) | Repo chung |
| **02** | Chặng 0 · Khởi động | [AGENTS.md](AGENTS.md) | Quy tắc đọc tiếng Anh (`skim`), giữ nguyên thuật ngữ chuẩn và diễn đạt trung tính | Pass 1 (`5p`) | Repo chung |
| **03** | Chặng 0 · Khởi động | [.tmb/PLAN.md](.tmb/PLAN.md) | Hợp đồng phạm vi 5 phase `D1`–`D5`, cổng quyết định 4 cột §5, quy tắc §6–§7 | Pass 2 (`15p`) | Repo chung |
| **04** | Chặng 0 · Khởi động | [.tmb/LAYOUT.md](.tmb/LAYOUT.md) | Sơ đồ thư mục, trách nhiệm sở hữu từng tệp và lệnh build LaTeX / roadmap | Pass 1 (`5p`) | Repo chung |
| **05** | Chặng 0 · Khởi động | [notes/review-protocol.md](notes/review-protocol.md) | Khóa `prediction unit`, luật đưa vào/loại trừ, chống `data leakage`, sổ đọc 119 tr. | Pass 2 (`15p`) | Repo chung |
| **06** | Chặng 0 · Khởi động | [.gitignore](.gitignore) | Ranh giới tệp push GitHub vs tệp cá nhân cục bộ (`tasks/`, `daily.md`, `ytd.md`, aux) | Pass 1 (`2p`) | Repo chung |
| **07** | Chặng 1 · `D2` Lịch sử | [topics/01_image_processing_and_recognition/origins.md](topics/01_image_processing_and_recognition/origins.md) | Mạch `P01` Kirsch 1957 (SEAC, phản ví dụ diện tích `142`) $\to$ `P02` Bledsoe–Browning 1959 (`n=1` vs `n=2`: `+21.21 pp`) | Pass 2 (`20p`) | Repo chung |
| **08** | Chặng 1 · `D2` Lịch sử | [topics/01_image_processing_and_recognition/digits.md](topics/01_image_processing_and_recognition/digits.md) | Mạch `P04b/P04` Fukushima 1979/80 (`Neocognitron`) $\to$ `P03` LeCun 1989 (`USPS`, `9,760` tham số, `rejection` `12.1%`) | Pass 2 (`25p`) | Repo chung |
| **09** | Chặng 1 · `D2` Lịch sử | [topics/01_image_processing_and_recognition/review.md](topics/01_image_processing_and_recognition/review.md) | Tổng hợp đối chiếu 4 cơ chế nhận diện Chủ đề 1 và ranh giới so sánh | Pass 2 (`15p`) | Repo chung |
| **10** | Chặng 1 · `D2` Dữ liệu | [topics/02_datasets_and_evaluation/datasets.md](topics/02_datasets_and_evaluation/datasets.md) | Chủ đề 2 (`P05`–`P08`): Cover–Hart, Csurka `BoVW` (`phone recall` tụt `15 pp`), ImageNet, MNIST | Pass 2 (`20p`) | Repo chung |
| **11** | Chặng 2 · Bằng chứng | [notes/evidence.csv](notes/evidence.csv) | Sổ bằng chứng trung tâm 10 cột: **81 dòng xác thực `P01-C1`–`P70-C1`** (đã vá `P06`/`P13`/`P22` `li25aw`/`P32`/`P50 v2` & thêm `S30`) | Tra cứu / Pass 3 | Repo chung |
| **12** | Chặng 2 · Bằng chứng | [logs/source-search-history.md](logs/source-search-history.md) | Toàn bộ truy vấn `OR1`–`S30` (gồm 3 vòng OpenAlex `970 -> 97` ID ngày 28/12), xử lý `O1` và rào cản `O2`/`O3` | Tra cứu / Pass 2 | Repo chung |
| **13** | Chặng 2 · Bằng chứng | [topics/03_model_selection_and_research_gaps/vibes-ties.csv](topics/03_model_selection_and_research_gaps/vibes-ties.csv) | Tái tính độc lập 24 nhóm `VIBES`: `12/24` có tie, biên độ test tới `5.22 pp` | Pass 2 (`10p`) | Repo chung |
| **14** | Chặng 2 · Bằng chứng | [topics/03_model_selection_and_research_gaps/gaps.md](topics/03_model_selection_and_research_gaps/gaps.md) | Khởi nguồn `G2 -> G1`, mệnh đề giải tích $m=1$, câu lệnh SQL tái tính VIBES & rà `S24`–`S25` | Pass 2 (`20p`) | Repo chung |
| **15** | Chặng 2 · Kiểm toán `L1`–`L4` | [PLAN1.md](PLAN1.md) | Kế hoạch rà soát số liệu công bố & khung kiểm chứng "chưa ai làm" 4 tầng `L1`–`L4` + bộ `synonym` chuẩn | Pass 2 (`10p`) | Repo chung |
| **16** | Chặng 2 · Kiểm toán `L1`–`L4` | [notes/verification-audit.md](notes/verification-audit.md) | Kết quả kiểm toán `69` dòng gốc (`353` numeric tokens, `0` số bịa đặt) + mục §5 cập nhật `S30` (`81` dòng), thu hẹp `G1`/`G7` | Pass 2–3 (`15p`) | Repo chung |
| **17** | Chặng 3 · `D4` Gap | [topics/03_model_selection_and_research_gaps/gap-synthesis.md](topics/03_model_selection_and_research_gaps/gap-synthesis.md) | Bảng §5, Decision Cards `G1`–`G9`, phụ lục `S27`–`S28` (đã cập nhật L1/L2), và **§6.5 giải phẫu `G9` (`LipCache`)** | Pass 3 (`45p`) | Repo chung |
| **18** | Chặng 3 · `D4` Gap | [topics/03_model_selection_and_research_gaps/research-pathways.md](topics/03_model_selection_and_research_gaps/research-pathways.md) | Hợp nhất 3 tầng quản trị, 4 bảng `D3.1`–`D3.4`, 16 mã `G1`–`G9`/`H1`–`H2`/`XG01`–`XG05`, 5 `Pilot-0`, cây quyết định & EGM | Pass 3 (`45p`) | Repo chung |
| **19** | Chặng 4 · Bối cảnh `D5` | [D5_reason.md](D5_reason.md) | Luận giải gốc sau `S29` (27/12) ánh xạ 2 câu `TAO.md` & `Rule E` (phán quyết `D4.5` đã được [FINAL.md](FINAL.md) cập nhật ngày 28/12) | Pass 2 (`20p`) | Repo chung |
| **20** | Chặng 4 · Báo cáo PDF | [latex/main_vi.pdf](latex/main_vi.pdf) | Báo cáo nội bộ RQ-first tiếng Việt (**25 tr.**, mốc `S30` + `L1`–`L3`: đồng bộ `FINAL.md`, `P06`/`P13`/`P22`/`P50 v2`, 81 dòng) | Pass 2–3 (`40p`) | Repo chung |
| **21** | Chặng 4 · Báo cáo PDF | [latex/main.pdf](latex/main.pdf) | Bản tiếng Anh song song 1-đối-1 với `main_vi.pdf` (**25 tr.**, mốc `S30` + `L1`–`L3`) | Pass 2 / Đối chiếu | Repo chung |
| **22** | Chặng 4 · Báo cáo PDF | [latex/research_gap_report_vi.pdf](latex/research_gap_report_vi.pdf) | Báo cáo Research Gap chuẩn học thuật tiếng Việt (**14 tr.**, `72` BibTeX, mốc `S30` + `L1`–`L3`, gồm `G1` giữ ở `D4` & `G9` sơ bộ) | Pass 2 (`25p`) | Repo chung |
| **23** | Chặng 4 · Báo cáo PDF | [latex/research_gap_report_en.pdf](latex/research_gap_report_en.pdf) | Bản học thuật tiếng Anh song song (**14 tr.**, `72` BibTeX, mốc `S30` + `L1`–`L3`, gồm `G1` giữ ở `D4` & `G9` sơ bộ) | Pass 2 / Đối chiếu | Repo chung |
| **24** | Chặng 4 · Nguồn LaTeX | [latex/references.bib](latex/references.bib) | Cơ sở dữ liệu **72** trích dẫn BibTeX đã xác thực (1957–2026, đã sửa `li2025laionc`/`deng2026does` & thêm `S30`) | Tra cứu BibTeX | Repo chung |
| **25** | Chặng 4 · Nguồn LaTeX | [latex/main_vi.tex](latex/main_vi.tex) | Mã nguồn XeLaTeX của `main_vi.pdf` | Khi biên tập | Repo chung |
| **26** | Chặng 4 · Nguồn LaTeX | [latex/main.tex](latex/main.tex) | Mã nguồn XeLaTeX của `main.pdf` | Khi biên tập | Repo chung |
| **27** | Chặng 4 · Nguồn LaTeX | [latex/research_gap_report_vi.tex](latex/research_gap_report_vi.tex) | Mã nguồn XeLaTeX của `research_gap_report_vi.pdf` | Khi biên tập | Repo chung |
| **28** | Chặng 4 · Nguồn LaTeX | [latex/research_gap_report_en.tex](latex/research_gap_report_en.tex) | Mã nguồn XeLaTeX của `research_gap_report_en.pdf` | Khi biên tập | Repo chung |
| **29** | Chặng 5 · Quản trị | [.tmb/ROADMAP.md](.tmb/ROADMAP.md) | Trạng thái thực thi (`2/5` research phase vs `70%` checklist) & `Next actions` | Pass 1 (`10p`) | Repo chung |
| **30** | Chặng 5 · Quản trị | [.tmb/DELEGATES.md](.tmb/DELEGATES.md) | Bảng tự nhận việc `C1`–`C5`/`R1`–`R6`, phân công `second reader` (`L4`), 3 mẫu `Card` | Pass 2 (`15p`) | Repo chung |
| **31** | Chặng 6 · Phản tư RQ | [latex/TAO.md](latex/TAO.md) | Tự review của `tducn`: 2 câu hỏi gốc `Q1-TAO`/`Q2-TAO` & nhận diện vai trò của RQ | Pass 1 (`5p`) | Repo* (cá nhân) |
| **32** | Chặng 6 · Phản tư RQ | [latex/REVIEW_TAO.md](latex/REVIEW_TAO.md) | Đối chiếu `TAO.md` với 6 cụm RQ trong repo, tách $n_{\text{test}}$ vs $m_{\text{val}}$ & phễu tìm kiếm 5 tầng | Pass 2 (`15p`) | Repo* (cá nhân) |
| **33** | Chặng 7 · Cục bộ 25/12 | [tasks/README.md](tasks/README.md) | Chỉ mục chung chuỗi bản chụp làm việc theo ngày trong `tasks/` | Pass 1 (`3p`) | Cục bộ (gitignored) |
| **34** | Chặng 7 · Cục bộ 25/12 | [tasks/task2512/README.md](tasks/task2512/README.md) | Tóm tắt đợt làm việc ngày 25/12 | Pass 1 (`5p`) | Cục bộ (gitignored) |
| **35** | Chặng 7 · Cục bộ 25/12 | [tasks/task2512/plan_tducn.pdf](tasks/task2512/plan_tducn.pdf) | Bản đọc cá nhân kế hoạch (**có 11 native highlights trang 4 — không biên dịch đè**) | Pass 2 (`15p`) | Cục bộ (gitignored) |
| **36** | Chặng 7 · Cục bộ 25/12 | [tasks/task2512/plan_tducn_en.tex](tasks/task2512/plan_tducn_en.tex) | Mã nguồn lưu trữ của `plan_tducn.pdf` (chỉ tham khảo, không recompile đè PDF) | Lưu trữ | Cục bộ (gitignored) |
| **37** | Chặng 7 · Cục bộ 25/12 | [tasks/task2512/roadmap_tducn.md](tasks/task2512/roadmap_tducn.md) | Lộ trình đọc cá nhân ngày 25/12 (đã sửa đủ 20 link tương đối) | Pass 1 (`10p`) | Cục bộ (gitignored) |
| **38** | Chặng 7 · Cục bộ 25/12 | [tasks/task2512/vlm_failure_modes_map.html](tasks/task2512/vlm_failure_modes_map.html) | Bản đồ tương tác trực quan hóa các chế độ thất bại VLM & Generative (mở bằng trình duyệt) | Xem trực quan (`10p`) | Cục bộ (gitignored) |
| **39** | Chặng 7 · Cục bộ 26/12 | [tasks/task2612/README.md](tasks/task2612/README.md) | Tổng kết nhánh nén k-NN `XG01`–`XG05` (phiên 1 ngày 26/12) | Pass 1 (`5p`) | Cục bộ (gitignored) |
| **40** | Chặng 7 · Cục bộ 26/12 | [tasks/task2612/thao-luan.md](tasks/task2612/thao-luan.md) | Bản ghi 17 mục thảo luận quanh thí nghiệm `X1 × X2` | Pass 1–2 (`15p`) | Cục bộ (gitignored) |
| **41** | Chặng 7 · Cục bộ 26/12 | [tasks/task2612/review.md](tasks/task2612/review.md) | Review 5 nhánh `XG01`–`XG05`, bảng cỡ mẫu Bonferroni 10 lớp & điều kiện mở rộng `dim -> joint` | Pass 2 (`20p`) | Cục bộ (gitignored) |
| **42** | Chặng 7 · Cục bộ 26/12 | [tasks/task2612/evidence.csv](tasks/task2612/evidence.csv) | 25 dòng bằng chứng cục bộ `E01`–`E25` cho nhánh k-NN biên (chưa đưa vào `notes/evidence.csv`) | Tra cứu | Cục bộ (gitignored) |
| **43** | Chặng 7 · Cục bộ 26/12 | [tasks/task2612/search.md](tasks/task2612/search.md) | Nhật ký tìm kiếm arXiv/Scholar/OpenReview cho nhánh `XG01`–`XG05` | Tra cứu | Cục bộ (gitignored) |
| **44** | Chặng 7 · Code kiểm chứng | [tasks/task2612/check.py](tasks/task2612/check.py) | Script Python duy nhất của kho (78 dòng): kiểm 6 khối `assert` cho `VIBES` và `XG01`–`XG05` | Pass 3 (`Chạy code`) | Cục bộ (gitignored) |
| **45** | Chặng 7 · Cục bộ 26/12 | [tasks/task2612_2/README.md](tasks/task2612_2/README.md) | Tổng kết phiên 2 ngày 26/12 | Pass 1 (`3p`) | Cục bộ (gitignored) |
| **46** | Chặng 7 · Cục bộ 26/12 | [tasks/task2612_2/cau-hoi-goc.md](tasks/task2612_2/cau-hoi-goc.md) | Truy ngược câu hỏi gốc & bản chất chứng minh Research Gap | Pass 2 (`15p`) | Cục bộ (gitignored) |
| **47** | Chặng 7 · Cục bộ 26/12 | [tasks/task2612_3/README.md](tasks/task2612_3/README.md) | Tổng kết phiên 3 ngày 26/12 | Pass 1 (`3p`) | Cục bộ (gitignored) |
| **48** | Chặng 7 · Cục bộ 26/12 | [tasks/task2612_3/nguon-phuong-phap.md](tasks/task2612_3/nguon-phuong-phap.md) | Phụ lục chuẩn phương pháp AHRQ/Robinson (2011) `PICOS` & Tong et al. REPRISE (2019) | Pass 2 (`15p`) | Cục bộ (gitignored) |
| **49** | Chặng 7 · Cục bộ 26/12 | [tasks/task2612_3/research-gap.md](tasks/task2612_3/research-gap.md) | 3 ghi chú bổ sung `N01`–`N03` (`ALT-MAS`, `Xu et al.`, `PPAT`) cho nhánh `XG01` | Pass 2 (`15p`) | Cục bộ (gitignored) |
| **50** | Chặng 7 · Cục bộ 27/12 | [tasks/task2712/README.md](tasks/task2712/README.md) | Tổng kết toàn bộ công việc ngày 27/12 (`S27`–`S29`, EGM, LaTeX, `D5_reason.md`, `G9`) | Pass 1 (`10p`) | Cục bộ (gitignored) |
| **51** | Chặng 7 · Nhật ký ngày | [ytd.md](ytd.md) | Nhật ký làm việc cá nhân ngày 25/12/2026 | Tra cứu lịch sử | Cục bộ (gitignored) |
| **52** | Chặng 7 · Nhật ký ngày | [daily.md](daily.md) | Nhật ký ngày 26/12 & 27/12/2026 (gồm đánh giá sơ bộ hiện trạng & kiểm toán L1–L4) | Tra cứu lịch sử | Cục bộ (gitignored) |
| **53** | Chặng 4 · Bàn giao `S30` | [FINAL.md](FINAL.md) | **Tài liệu bàn giao & phản biện chủ quản (28/12, sau `S30`):** đối chiếu `P50 v2`, `P13` balanced acc, `Zhang`/`Marchenko`, DP `ImageNet-X` & quyết định **giữ `G1` ở `D4`** | Pass 3 (`35p`) | Repo chung |

*Chú thích cột Vùng lưu trữ:* `Repo* (cá nhân)` đánh dấu hai tệp [latex/TAO.md](latex/TAO.md) và [latex/REVIEW_TAO.md](latex/REVIEW_TAO.md) hiện nằm trong `latex/` (chưa vào `.gitignore`); nếu chỉ giữ cá nhân trước khi push GitHub thì chuyển vào `tasks/task2712/` hoặc thêm vào `.gitignore`.

---

## Phần 0 — Bản đồ Kiến trúc Toàn bộ Codebase & Ranh giới Tập tin

Kho `nckh` là một **kho nghiên cứu có cấu trúc bằng chứng** (không phải ứng dụng web hay cơ sở dữ liệu động). Luồng dữ liệu chuẩn vận hành một chiều theo quy tắc trong [.tmb/LAYOUT.md](.tmb/LAYOUT.md):

```text
.tmb/PLAN.md (Phạm vi & cổng duyệt)
   -> logs/source-search-history.md (Truy vấn OR1..S30)
   -> topics/01..02/ (Ghi chép nguồn gốc D1-D2) + notes/evidence.csv (81 dòng P01..P70)
   -> topics/03_model_selection_and_research_gaps/ (gap-synthesis.md, research-pathways.md)
   -> FINAL.md (Bàn giao phản biện chủ quản tiền-D4.5) & D5_reason.md & latex/*.pdf
   -> .tmb/ROADMAP.md & .tmb/DELEGATES.md (Trạng thái thực thi & gói L4 second reader §3.1)
```

Cần phân biệt rạch ròi **hai vùng tập tin** theo [.gitignore](.gitignore):
- **Vùng 1 — Hồ sơ chính thức của kho (push lên GitHub):** `README.md`, `FINAL.md`, `READING.md`, `PLAN1.md`, `AGENTS.md`, `D5_reason.md`, `.gitignore`, `.tmb/`, `notes/` (gồm `verification-audit.md`), `logs/`, `topics/`, và các báo cáo LaTeX trong `latex/` *(lưu ý: `latex/TAO.md` và `latex/REVIEW_TAO.md` hiện nằm trong `latex/`, chưa bị `.gitignore` chặn; nếu chỉ giữ cá nhân khi push thì chuyển vào `tasks/` hoặc thêm vào `.gitignore`)*.
- **Vùng 2 — Hồ sơ làm việc cục bộ (nằm trong `.gitignore`, không push):** `tasks/` (bản chụp ngày `25/12`, `26/12`, `27/12`, nhánh `XG01`–`XG05` và script `check.py`), `ytd.md`, và `daily.md`. Không coi dữ liệu vùng cục bộ là đã qua kiểm duyệt `second reader`.

---

## Phần 1 — Phạm vi, Quy tắc & Khung Phương pháp luận (`Phase D1`)

**Câu hỏi dẫn dắt của Phần 1:** *Kho này đang nghiên cứu đơn vị bài toán nào, loại trừ gì, và cần tiêu chuẩn bằng chứng nào trước khi được phép nói "đây là một `research gap`"?*

### 1.1. Các tệp nền tảng quản trị và quy tắc ngôn ngữ
- **[README.md](README.md):** Cổng vào mặc định của kho. Tóm tắt nhánh `tducn` trên GitHub, kết quả các ngày `24/12`, `25/12`, `27/12`, danh sách 4 hướng gap mở (`G1`, `G6`, `G7`, `G9`) + nhánh phụ `XG01`, quy trình claim task và quy ước tạo branch/PR.
- **[AGENTS.md](AGENTS.md):** Luật ngôn ngữ và phân tích áp dụng trong workspace:
  1. Khi highlight PDF phải highlight trước, giải thích sau; hiểu đúng đọc lướt (`skim`) là dễ bỏ qua từ khóa mang tải nghĩa (`prespecified`, `abstention`, `source-aware`, `learned transforms`).
  2. **Giữ nguyên thuật ngữ kỹ thuật tiếng Anh chuẩn** trong câu tiếng Việt (`prediction unit`, `worst-class recall`, `data leakage`, `tie-breaking`, `OOD`, `ECE`, `Lipschitz`, `model cascade`, v.v.).
  3. Không dựng giả định sai (tránh mẫu câu đối lập *"không phải A mà là B"* khi người đọc chưa từng phát biểu A).
- **[.tmb/PLAN.md](.tmb/PLAN.md):** Hợp đồng phạm vi (`source of truth` về kế hoạch 5 phase):
  - `D1` (Phạm vi & kiểm nguồn) và `D2` (Từ ảnh số đến quyết định nhãn): **hoàn tất lượt 1**.
  - `D3` (Vì sao CNN và những gì đổi sau đó): 4 bảng sơ cấp `D3.1`–`D3.4` đã xác thực ở `S27`; các so sánh kiến trúc mở rộng và đo latency thiết bị thực vẫn mở.
  - `D4` (Kiểm định `research gap`): yêu cầu bảng quyết định 4 cột (§5) gồm: *(1) vấn đề có lặp lại không? (2) phần nào còn bỏ ngỏ so với bài gần nhất? (3) quyết định của ai thay đổi kèm đơn vị? (4) có đo được công bằng với tài nguyên hiện có không?* — **Cổng `D4.5` hiện CHƯA vượt qua**.
  - `D5` (Đề cương thực nghiệm `proposal.md`): chỉ mở sau khi chốt tối đa 1 hướng, khóa ngưỡng thực tiễn $\delta$, có `second reader` người thật, và ký duyệt mở rộng phạm vi §7 nếu chọn hướng thuộc Tầng 2 (`G6`–`G9`) hoặc Tầng 3 (`XG01`).
- **[.tmb/LAYOUT.md](.tmb/LAYOUT.md):** Bản đồ sở hữu mọi thư mục, tệp, lệnh biên dịch LaTeX và lệnh cập nhật thanh tiến độ `roadmap_progress.py`.

### 1.2. Đơn vị dự đoán và khung phương pháp tìm Gap
- **[notes/review-protocol.md](notes/review-protocol.md):** Khóa **`prediction unit`** của toàn dự án: một ảnh tĩnh $x$ có biên định sẵn (`prespecified boundary`), một nhãn mục tiêu $y$ thuộc tập đóng $C$ lớp (`closed-vocabulary`), và hệ thống trả về đúng một nhãn dự đoán.
  - **Đưa vào:** phân loại chữ số đã cắt `0–9`, phân loại ảnh tự nhiên đơn nhãn (ghi chú rõ nếu ảnh có nhiều vật thể dễ gây nhiễu).
  - **Loại khỏi bảng so sánh chính:** liệt kê mọi vật thể (`multi-label`), vẽ hộp (`detection`), gán nhãn từng pixel (`segmentation`), video hoặc đo `ROC/AUC` nhị phân (nếu giữ làm ngữ cảnh phải báo riêng, không trừ thẳng với multiclass accuracy).
  - **Quy tắc chống `data leakage`:** nếu nhiều ảnh thuộc cùng người viết, vật thể hoặc bối cảnh, phải thực hiện `source-aware split` / `writer-disjoint split` *trước* khi học biến đổi (`learned transforms`) hay `data augmentation`, và chạy `duplicate checks`. Nếu cho phép `abstention`, bắt buộc báo cặp đôi `automatic coverage` + `conditional error` (`error among accepted cases`).
  - **Sổ đọc gốc `D1.3`:** 9 văn bản đầy đủ (`P01`–`P08`, gồm `P04b` và `P04`), tổng **119 trang** đã đọc trọn vẹn cả hình/bảng/phụ lục (lưu ý `P04a` và bản tạp chí tiếng Nhật 1979 chưa mở toàn văn nên không tính vào 9 bản này).
- **[tasks/task2612_3/nguon-phuong-phap.md](tasks/task2612_3/nguon-phuong-phap.md):** Chuẩn hóa cơ sở phương pháp luận từ **Robinson, Saldanha & McKoy (AHRQ 2011)** và **Tong et al. (REPRISE 2019)**:
  - `Research gap` chỉ tồn tại *for a given question* (ứng với một câu hỏi cụ thể), cho phép kết luận một phần (*limits the ability*), và trở thành `research need` khi cản trở hành động của *decision makers*.
  - Bốn nguyên nhân thiếu bằng chứng theo khung `PICOS` (`Setting`): *(1) Insufficient/imprecise information*, *(2) Biased information*, *(3) Inconsistency/unknown consistency*, *(4) Not the right information* (vd: chỉ đo FLOPs khi quyết định phụ thuộc latency CPU).
  - Bốn nhãn nguồn bằng chứng thống nhất toàn kho: `[Reported]` (in trong nguồn gốc), `[Recalculated]` (tính lại độc lập từ bảng/CSV), `[Audited]` (kiểm trực tiếp từ PDF/code/git), `[Open/Unverified]` (chưa truy cập toàn văn, chưa đo hoặc chờ `second reader`).

---

## Phần 2 — Nền tảng Cơ chế Lịch sử & Bộ dữ liệu (`Phase D2`: Chủ đề 1 & Chủ đề 2)

**Câu hỏi dẫn dắt của Phần 2:** *Thông tin hình ảnh và nhãn đi vào hệ thống ở đâu qua lịch sử `1957–2009`, vì sao cần học bộ lọc tích chập có giám sát, và các bộ dữ liệu chuẩn áp đặt những giới hạn đánh giá nào?* (Phần này là nền tảng cơ chế, tách bạch khỏi các hướng gap ở Phần 5).

### 2.1. Chủ đề 1 — Mạch tiến hóa cơ chế `P01 -> P02 -> P04b/P04 -> P03`

1. **`P01` · Kirsch, Cahn, Ray & Urban (EJCC 1957, SEAC) — [topics/01_image_processing_and_recognition/origins.md](topics/01_image_processing_and_recognition/origins.md)**
   - *Câu hỏi trả lời:* Làm thế nào chuyển một bức ảnh vật lý thành bit trong máy tính số, và chuyện gì xảy ra khi rút gọn ảnh quá mạnh?
   - *Cơ chế & kiểm tra số học (`[Reported]` + `[Recalculated]`):* Trống quay nối vào máy tính SEAC (11/1956) quét từng ô vuông `0.25 mm` trên cạnh `44 mm` $\Rightarrow$ lưới `176 × 176 = 30,976 bits` = `704` từ `44-bit` (`3,872 bytes`), chiếm tới `46.9%` bộ nhớ `1,500` từ của SEAC. Quét tốn `~25 giây`; tính tổng diện tích tốn `~30 giây`; đếm vùng liên thông tốn `1–3+ phút` và vì thiếu bộ nhớ phải **nén ngang 4 lần**.
   - *Phản ví dụ kinh điển (Hình 5):* Vật 3 (các tia tỏa ra) và Vật 8 (một vòng kín) sau khi nén cùng cho diện tích bằng **`142`**. Nếu bộ phân loại chỉ nhận con số vô hướng `142`, nó không thể phân biệt hai hình dạng khác nhau. Đây là bằng chứng đầu tiên cho việc **mất thông tin hình dạng do thu nhận/nén/rút gọn**. `P01` chưa có thí nghiệm phân loại train/test có nhãn nên không dùng để xếp hạng classifier.

2. **`P02` · Bledsoe & Browning (EJCC 1959) — [topics/01_image_processing_and_recognition/origins.md](topics/01_image_processing_and_recognition/origins.md)**
   - *Câu hỏi trả lời:* Nhãn (`label`) đi vào máy tính từ khi nào, và cách gom nhóm pixel thay đổi kết quả nhận diện ra sao?
   - *Cơ chế:* Ký tự chiếu lên lưới cảm biến `10 × 15 = 150` điểm nhị phân, chia ngẫu nhiên thành `75` cặp rời (`n=2`, mỗi cặp 4 trạng thái `00, 01, 10, 11`), mỗi trạng thái trỏ tới 1 từ nhớ `36-bit` ứng với 36 lớp ký tự. Khi dạy (`teaching`) một ảnh nhãn `I`, máy bật bit `I` tại 75 từ nhớ khớp với ảnh đó; khi đọc (`reading`) ảnh mới, máy cộng số bit khớp cho từng lớp (`0..75`) và lấy lớp lớn nhất (hòa thì chọn tùy ý; điểm `60/75` không phải xác suất `80%`).
   - *So sánh then chốt (`[Reported]` p. 228):* Cả `n=1` (điểm đơn) và `n=2` (cặp điểm) đều cần đúng `2^n × (150/n) × 36 = 10,800 bits` dung lượng bảng lý thuyết. Khi dạy 5 bảng chữ cái **riêng rẽ**, `n=2` thua `n=1` (`54.01%` vs `56.12%`, **`-2.11 pp`**); nhưng khi dạy **gộp cả 5 bảng**, `n=2` vượt mạnh (`67.63%` vs `46.42%`, **`+21.21 pp`**). Lý do cơ chế: điểm đơn dễ bị bão hòa (mọi điểm đều từng thấy cả sáng lẫn tối khi chữ dịch chuyển), trong khi cặp điểm giữ lại được quan hệ không gian. Lưu ý: con số `94.32%` ở Bảng II dùng từ điển `677` từ và hiệu chỉnh vị trí, bị loại khỏi so sánh ký tự cô lập; bài báo cũng thiếu `writer-disjoint split`.

3. **`P04b` (Fukushima, IJCAI 1979) & `P04` (Fukushima, *Biol. Cybern.* 1980, `Neocognitron`) — [topics/01_image_processing_and_recognition/digits.md](topics/01_image_processing_and_recognition/digits.md)**
   - *Câu hỏi trả lời:* Làm sao mạng thần kinh tự học các bộ phát hiện nét ở nhiều vị trí mà không cần người thiết kế tay từng bảng tra cứu?
   - *Cơ chế:* Ghép cặp tầng `S-cell` (nhìn vùng cục bộ, chia sẻ mẫu kết nối trong một mặt phẳng để bắt cùng một nét ở nhiều vị trí) và `C-cell` (gộp phản hồi `S-cell` lân cận bằng trọng số cố định kèm ức chế và bão hòa — không đơn thuần là `max pooling`). Học bằng **tự tổ chức không giám sát** (cạnh tranh chọn tối đa 1 tế bào đại diện mỗi mặt phẳng `S` để tăng trọng số), hoàn toàn **không dùng `backpropagation` hay nhãn lớp**.
   - *Giới hạn bằng chứng:* Chỉ thử trên lưới `16 × 16` với 3 cặp S/C, 5 mẫu cơ sở `0–4` chiếu mỗi mẫu 20 lần (`100` lần trình diễn), lặp lại hình giữa `P04b` và `P04` (không phải lặp độc lập), và **không có tập test độc lập hay mẫu số để tính accuracy**.

4. **`P03` · LeCun et al. (*Neural Comput.* 1989) — [topics/01_image_processing_and_recognition/digits.md](topics/01_image_processing_and_recognition/digits.md)**
   - *Câu hỏi trả lời:* Khi kết hợp nhãn lớp, chia sẻ trọng số cục bộ và `backpropagation` trên ảnh chữ số thực tế, hệ thống đạt gì và bộc lộ giới hạn vận hành nào?
   - *Dữ liệu & kiến trúc (`[Recalculated]`):* Chữ số mã bưu điện `USPS` tại Buffalo (không phải `MNIST`): `7,291` ảnh train + `2,007` ảnh test = `9,298` ảnh `16 × 16` chuẩn hóa `[-1, 1]` (đã được nhà thầu bưu điện cắt sẵn, chưa chứng minh tách người viết tuyệt đối). Tổng cộng **`64,660` kết nối** nhưng nhờ chia sẻ trọng số chỉ còn **`9,760` tham số tự do** (`H1: 1,068`; `H2: 2,592`; `H3: 5,790`; `Out: 310` — giảm `84.91%`, nhớ rằng mỗi vị trí không gian của H1/H2 có bias riêng). Lưu ý lỗi in ấn trong bản scan gốc: trang 545 và trang 548 bị tráo chú thích hình.
   - *Kết quả & đánh đổi `rejection` (`P03-C1..C3`):* Qua `23` lượt (`167,693` lần trình bày), lỗi train là `10/7,291 ≈ 0.137%` (in `0.14%`), lỗi test là `102/2,007 ≈ 5.082%` (in `5.0%`, dù làm tròn 1 chữ số là `5.1%`) so với `8.1%` của mạng fully connected `40` nút ẩn (không gán toàn bộ chênh `3.1 pp` cho riêng chia sẻ trọng số vì độ sâu và cấu trúc đều đổi). Quan trọng nhất (`P03-C3`, tiền thân trực tiếp của `G6`): để giữ lỗi xấp xỉ **`1%`** trên mẫu được chấp nhận, mạng cục bộ phải **từ chối `12.1%`** (`automatic coverage 87.9%`) so với `19.4%` (`80.6%`) của mạng FC — và ngưỡng từ chối được chọn trực tiếp trên tập test nên bắt buộc đo lại trên dữ liệu mới. Ngoài ra, bộ xử lý DSP chạy `>30` chữ số/s nhưng cả pipeline có camera chỉ đạt `10–12` chữ số/s (tốc độ model $\neq$ tốc độ hệ thống).

- **Tổng hợp đối chiếu toàn Chủ đề 1:** **[topics/01_image_processing_and_recognition/review.md](topics/01_image_processing_and_recognition/review.md)** nối liền 4 cột mốc trên, đặt cạnh `k-NN` (`P05`) và nhấn mạnh nguyên tắc: **tách rời thông tin được lưu, quy tắc gán nhãn và thước đo chọn mô hình** — cải thiện ở một khâu không tự chứng minh cải thiện ở khâu khác.

### 2.2. Chủ đề 2 — Bộ dữ liệu, Cách chia tập & Giới hạn Đánh giá (`P05`–`P08`)
Đọc đầy đủ tại **[topics/02_datasets_and_evaluation/datasets.md](topics/02_datasets_and_evaluation/datasets.md)**:
- **`P05` (Cover & Hart, IEEE TIT 1967):** Định lý tiệm cận `1-NN` (ví dụ 2 lớp: lỗi Bayes `1/4`, lỗi `1-NN` tiệm cận `1/3`). Là cơ sở lý thuyết ở cỡ mẫu vô hạn, không bảo đảm khoảng cách pixel ở cỡ mẫu hữu hạn bắt đúng lớp khi nét bị dịch.
- **`P06` (Csurka et al., ECCV W 2004 — `Bag of Keypoints`):** 7 lớp ảnh tự nhiên (`1,776` ảnh, `10-fold CV`, từ điển `1,000` visual words). Khi đổi Naive Bayes sang linear SVM, **`overall error` giảm mạnh từ `28%` xuống `15%` (`-13 pp`) và mức thấp nhất toàn cột (`worst-class recall`) cũng tăng từ `44%` (`buildings`) lên `55%` (`phones`, `+11 pp`), nhưng riêng `phone recall` lại sụt từ `70%` xuống `55%` (`-15 pp`) và tỷ lệ nhầm `phone -> face` vọt từ `4%` lên `34%`**. Đây là phản ví dụ trung tâm cho toàn bộ kho nghiên cứu: cả chỉ số tổng hợp lẫn cực tiểu toàn cục đều có thể cải thiện trong khi một lớp cụ thể quan trọng bị kéo tụt nặng do đổi danh tính lớp chạm đáy.
- **`P07` (Deng et al., CVPR 2009 — `ImageNet`):** `3.2 triệu` ảnh, `5,247` synsets trên 12 nhánh WordNet, người lao động AMT kiểm tra sự hiện diện vật thể. Giao thức §4.1 (lọc truy hồi trên 16 lớp Caltech256, đo ROC) và §4.2 (hiện diện nhị phân theo cây phân cấp, đo AUC) khác hoàn toàn multiclass accuracy thông thường.
- **`P08` (LeCun et al., Proc. IEEE 1998 — `MNIST`):** `60,000` train / `10,000` test (chia đều `5,000` từ `SD-3` nhân viên điều tra + `5,000` từ `SD-1` học sinh; `SD-1` tách theo người viết). Riêng bước tiền xử lý deskew + framing đã giảm lỗi `k-NN` từ `5%` xuống `2.4%`, chứng minh không được trừ thẳng lỗi `1989` cho `1998` rồi quy công cho kiến trúc.

---

## Phần 3 — So sánh Mô hình Sơ cấp (`Phase D3`) & Chế độ Thất bại 2024–2026

**Câu hỏi dẫn dắt của Phần 3:** *Khi đổi biểu diễn, quy tắc phân loại, kiến trúc, training recipe hay thước đo đánh giá — yếu tố nào thực sự tạo ra mức cải thiện, và các mô hình nền tảng (`VLM`/`SSL`) 2024–2026 thất bại ở đâu?*

### 3.1. Bốn bảng cơ chế sơ cấp `D3.1`–`D3.4` (đã xác thực từ PDF arXiv ở `S27`)
Tổng hợp từ [notes/evidence.csv](notes/evidence.csv) (`P40-C1`–`P43-C1`) và [research-pathways.md §1](topics/03_model_selection_and_research_gaps/research-pathways.md):

| Mốc kiểm | Nguồn sơ cấp đã kiểm toàn văn | Kết quả xác thực (`[Reported]` / `[Recalculated]`) | Bài học thiết kế cho `D4`–`D5` |
| :--- | :--- | :--- | :--- |
| **`D3.1`** Biểu diễn | Bruna & Mallat (`arXiv:1203.1513v2`, Table 4 p. 13, `P40-C1`) | MNIST `60k` + RBF SVM error ($\downarrow$): pixel `1.4%`, Windowed Fourier `0.8%`, scattering bậc 1 `0.62%`, bậc 2 `0.43%` (`-0.97 pp`; ConvNet `0.53%`). **Ngoại lệ ở `300` ảnh:** scattering bậc 1 (`8.0%`) thua Windowed Fourier (`7.4%`). | Lợi thế biểu diễn phụ thuộc cỡ mẫu và bậc bất biến; không ngoại suy từ dữ liệu lớn sang `few-shot`. |
| **`D3.2`** Quy tắc quyết định | Bruna & Mallat (`P40-C2`, Eq. 19 p. 11 & Table 6 p. 12) | Giữ cố định scattering bậc 2: `PCA affine - SVM` âm từ `300` (`-0.90 pp`) đến `10k` (`-0.12 pp`), rồi **đảo dấu** tại `20k` (`+0.21 pp`) đến `60k` (`+0.27 pp`). Chuẩn hóa đặc trưng đổi lỗi USPS PCA `2.6% -> 2.3%`. | Thứ hạng classifier đảo theo $N$ và cách chuẩn hóa $\Rightarrow$ bắt buộc khóa chuẩn hóa theo từng `train fold` ở `G1` & `XG03`. |
| **`D3.3`** Kiến trúc | He et al. (CVPR 2016, `arXiv:1512.03385`, Table 2 & Fig. 4 p. 5, `P41-C1`) | ImageNet 10-crop top-1 error ($\downarrow$, Option A zero-pad = 0 tham số thêm): 18-layer plain `27.94%` vs ResNet `27.88%` (`0.06 pp`); 34-layer plain tụt `28.54%` vs ResNet `25.03%` (**`-3.51 pp`**). | Cô lập khó khăn tối ưu hóa khi tăng độ sâu (chỉ 1 run, chưa có phương sai seed). |
| **`D3.4a`** Training recipe | Liu et al. (CVPR 2022 `ConvNeXt`, `arXiv:2201.03545`, §2.1 p. 3, `P42-C1`) | Giữ nguyên kiến trúc `ResNet-50`, chỉ thay bằng recipe 300 epoch kiểu ViT (`AdamW`, `Mixup`, `CutMix`, `RandAugment`, `Stochastic Depth`, `Label Smoothing`) đẩy top-1 ImageNet **`76.1% -> 78.8%` (`+2.7 pp`)**. | Không so sánh trực tiếp kiến trúc giữa các paper khác recipe; phải dùng `frozen-split controls`. |
| **`D3.4b`** Đảo chiều bộ đánh giá | Oquab et al. (TMLR 01/2024 `DINOv2`, `arXiv:2304.07193`, Table 1 p. 8, `P43-C1`) | ViT-Large trên ImageNet-1k: `+LayerScale & Stochastic Depth (0.4)` đẩy `k-NN` `74.5% -> 75.4%` (`+0.9 pp`) nhưng làm tụt `linear probe` `83.2% -> 82.0%` (`-1.2 pp`); 3 hàng khác trong Table 1 cũng đảo chiều. | Thước đo đại diện (`proxy evaluator`) có thể ngược dấu với mô hình triển khai thực. |

### 3.2. Chế độ thất bại hiện đại 2024–2026 (`P21-C1`–`P26-C1`)
- **Lọc dữ liệu vs tăng quy mô mô hình (`P21-C1`, Sarridis et al., ACM MM 2026, 194 VLM):** Tăng kích thước mô hình tương quan gần bằng 0 với giảm thiên kiến ($\rho = +0.05$), trong khi lọc dữ liệu pretraining (`DFNDR-2B`) cải thiện tới `+24.6 pp` (căn cứ thu hẹp nhánh pretraining của `G4`).
- **Nhiễu thị giác & thiên kiến giả (`P22`–`P24`):** `LAION-C` (ICML 2025, `P22-C1`, 0 đo `ECE`), `SpuriVerse` (NeurIPS 2025 D&B, `P23-C1`), và `MMVP` (CVPR 2024, `P24-C1`) chỉ ra điểm mù thị giác có hệ thống của `CLIP`/`VLM`.
- **Ghép `DINOv2 + CLIP` đã đông đúc (`P25`–`P26`, NeurIPS 2026):** `CDIM` (`P25-C1`) đã ghép `DINOv2 + CLIP` cho ImageNet-C/CIFAR-C + `ECE`, còn `$A^2$` (`P26-C1`) đã ghép SSL nhỏ + OpenCLIP cho 5 benchmark `WGA` $\Rightarrow$ trực tiếp đóng nhánh `G5`.

---

## Phần 4 — Sổ Bằng chứng, Kiểm toán `L1`–`L4` (`PLAN1.md`) & Tái tính `VIBES`

1. **[notes/evidence.csv](notes/evidence.csv)** — **81 dòng xác thực (`P01-C1`–`P70-C1`)**, mỗi dòng gồm 10 cột chuẩn hóa (`id, source, search, location, data, comparison, finding, limit, url, coverage`):
   - `P01-C1`–`P08-C2` (16 dòng): Nền tảng `D1`–`D2`.
   - `P09-C1`–`P15-C2` (9 dòng): Chọn mô hình `G1`/`G2` — đáng chú ý nhất là kiểm toán `SubpopBench` (`P13-C2`: 0 lần nhắc tie trong 40 trang PDF Yang 2023; mã `ValWorstAccAttributeNo` phá hòa ngầm bằng `.argmax('val_acc')` trên tập val lớn), đối chiếu `Shimabucoro` bản TMLR 11/2024 Table 5 (`P14-C1`: `Hold-Out 71.65%`, `5-Fold CV 72.38%`, `LOO-CV 73.29%`, `Bootstrapping 73.44%`, `Oracle 80.11%`, 0 lần nhắc tie), và kiểm toán cây git `VIBES` commit `6e350f0` (`P15-C2`: **lưu `0` `per-image predictions`**, chỉ còn 8 CSV tổng hợp; tái tạo 1.322 model cần `>1 TB`).
   - `P16-C1`–`P26-C1` (11 dòng, `S25`): 5 bài trích dẫn thuận từ `S24` (`LOVM`, `OOD-Chameleon`, `ACE`, `MARLA`, `ITM`) + 6 bài lỗi VLM/OOD/fusion.
   - `P27-C1`–`P39-C1` (13 dòng, `S26`): Biên mở rộng 2025–2026 (`G6`–`G8`).
   - `P40-C1`–`P52-C1` (14 dòng, `S27`): `D3.1`–`D3.4` + phản chứng `SCRC`, `Kandinsky CP`, `CLIPTTA`, `TTABC`, `2503.18258`, `RCAP`, `2610.06846`, hai benchmark TMLR 2025 `2307.08187` & `2507.07780`.
   - `P53-C1`–`P54-C1` (2 dòng, `S28`): PDF chính thức ICLR 2026 **`L-TTA`** (39 tr., gỡ chặn cựu `O1` cho `G7`) + `arXiv:2612.32927` (**đã sửa sau L1/L2**: có thử `C100-C` Contrast sev. 5, `C100-G`, báo `MRec`/`MinR` 30% lớp hiếm & *exposure-rate gating* EMA).
   - `P55-C1`–`P58-C1` (4 dòng, `S29`): **`LipCache`** (**đã sửa sau L1**: nhắc `CIFAR-100` 2 lần ở pp. 10 & 18 như *future work*, `0` thí nghiệm), **`CascadePerturb`**, **`GATEKEEPER`**, **`Revisiting Model Stitching`** cho hướng sơ bộ `G9`.
   - `P59-C1`–`P70-C1` (12 dòng, `S30`, tổng hợp tại [FINAL.md](FINAL.md)): 9 dòng đối chứng mới thu hẹp `G1` (`Zhang Boundary Mass`, `Marchenko & Somov`, `Liu`, `Nikolaou`, `ProME`, `CCDB`, `LaBonte`, `Narasimhan–Menon`, `CAPRA`/`Fisher-Glass`), 2 kho dự đoán công khai (`ImageNet-X@df7fd54` & `DS3Lab@b56c738`), và tách cơ chế 3 bài cache cũ cho `G9` (`DeepCache`, `Semantic Memory`, `RetrievalGuard`). Đồng thời đã vá `P06-C1`, `P13-C1` (balanced accuracy `+0.9/+1.0 pp`), `P22-C1` (`Fanfei Li` / `li25aw`), `P32-C1` (Bảng 18), và `P50-C1` (`v2`, 27 tr.).
2. **[PLAN1.md](PLAN1.md) & [notes/verification-audit.md](notes/verification-audit.md)** — Cơ chế `verified` "chưa ai làm" 4 tầng (`L1` exact-term $\to$ `L2` synonym/viết tắt + ngữ cảnh $\to$ `L3` arXiv/OpenAlex guard có ngày cắt $\to$ `L4` `second reader` người thật), kết quả kiểm 69 dòng gốc (`353` numeric tokens, `0` số bịa đặt), và mục §5 cập nhật sau `S30` (81 dòng, hạ nhãn `G1` về `Narrowed / Held in D4`).
3. **[logs/source-search-history.md](logs/source-search-history.md)** — Lưu vết đầy đủ mọi truy vấn `OR1`–`OR3`, `SD1`–`SD7`, `SC1`–`SC4`, và `S1`–`S30` (gồm 3 vòng truy vết OpenAlex `970 -> 97` ID ngày 28/12). Sổ nguồn chưa mở còn **`O2`** (*Certified Stopping*, ICLR 2027 cho Tầng 3 `XG01`) và **`O3`** (`Bitterwolf et al.` OpenReview `QxIXCVYJ2WP`, chỉ có trích đoạn lập chỉ mục).
4. **[topics/03_model_selection_and_research_gaps/vibes-ties.csv](topics/03_model_selection_and_research_gaps/vibes-ties.csv)** & **[topics/03_model_selection_and_research_gaps/gaps.md](topics/03_model_selection_and_research_gaps/gaps.md)** — Hồ sơ tái tính độc lập 8 file CSV của `VIBES` (24 nhóm dataset/shots $\times$ classifier, mỗi nhóm 1.322 dòng model): **`12/24` nhóm có đồng hạng validation** (tối đa `80` model đồng hạng trên `Flowers102` 10-shot logistic; biên độ `test accuracy` giữa các model đồng hạng lên tới **`5.22 pp`** trên `CIFAR-10` 10-shot nearest centroid và `4.62 pp` trên logistic regression).

---

## Phần 5 — Giải phẫu 16 Ứng viên Research Gap & Năm Hướng Mở (`Phase D4`)

Hai tài liệu lõi của phần này là **[topics/03_model_selection_and_research_gaps/gap-synthesis.md](topics/03_model_selection_and_research_gaps/gap-synthesis.md)** (kiểm toán từng mã + Decision Cards đầy đủ) và **[topics/03_model_selection_and_research_gaps/research-pathways.md](topics/03_model_selection_and_research_gaps/research-pathways.md)** (hợp nhất 3 tầng quản trị, 5 `Pilot-0`, cây quyết định và bản ghi phản biện 3-agent EGM Goldfish).

### 5.1. Kiểm kê tuần tự đầy đủ cả 16 mã (Giải đáp vì sao chỉ có 5 hướng lên danh sách chính)

| Mã (Tầng) | Chủ đề nghiên cứu | Trạng thái sau `S30` | Lý do giữ lại hoặc loại/hoãn (bằng chứng sơ cấp) |
| :--- | :--- | :--- | :--- |
| **`G1`** (T1) | Chọn `frozen backbone` theo `worst-class recall` & `validation ties` ($m_{\text{val}} \in \{2,4,8\}$) | **Mở · Hướng A (Giữ ở `D4` #1 theo `FINAL.md`)** | `S30` ghi nhận tiền lệ từng phần (`P13` balanced acc `+0.9/+1.0 pp`, `P50 v2`, `P59`–`P67`) & `ImageNet-X` `W=0` (`P68-C1`); giữ ở `D4` chờ kiểm `A != B` tại $K \le 100$ & `L4`. |
| **`G2`** (T1) | So sánh `k-NN` vs `linear probe` (`regret`) | **Tạm hoãn (Loại)** | Trùng tiền lệ nặng với `Renggli 2022` (`P11-C1`, 19 tác vụ VTAB) & `VIBES` (`P09-C1`). |
| **`G3`** (T1) | `Calibration` (`ECE`) trên `LAION-C` | **Tạm hoãn (Loại)** | Đã phủ bởi 2 benchmark TMLR 2025 (`P51-C1`, `P52-C1`) & `CDIM` (`P25-C1`); chỉ đổi bộ ảnh vi phạm D4.5. |
| **`G4`** (T1) | `Data curation` vs chọn `backbone` cho `WGA` | **Thu hẹp (Dự phòng T1 #2)** | Pretraining đã giải bởi `Sarridis` (`P21-C1`, 194 VLM); pruning downstream bị thu hẹp bởi `P48`, `RCAP` (`P49`), `P50`. |
| **`G5`** (T1) | Ghép `DINOv2 + CLIP` cho OOD & WGA | **Thu hẹp / Loại** | Đông đúc năm 2026: bị phủ trực tiếp bởi NeurIPS'26 `CDIM` (`P25-C1`) và `$A^2$` (`P26-C1`). |
| **`G6`** (T2) | `Selective abstention` + `class-tail conformal` cho VLM dưới shift ($m_{\text{cal}} \le 5$) | **Mở · Hướng B (Thay thế T2 #1)** | Đã tách sạch khỏi `SCRC` (`P44`), `Kandinsky` (`P45`), `CALCoDe` (`P30`), `PCC` (`P31`); `S28-3` chỉ 2 bài. Cần duyệt §7. |
| **`G7`** (T2) | Cổng không nhãn `Adapt-vs-Keep-vs-Reset` bảo vệ `ECE` & `worst-class` trong VLM-TTA | **Mở · Hướng C (Thu hẹp sau L1/L2)** | `P54-C1` có `C100-C` (Contrast sev.5), `MRec`/`MinR` (30% hiếm) & *rate gating* EMA; `P46`/`P47`/`P53`/`P54` vẫn có `0` `ECE`, single `worst-class`, hay cổng mô hình `Adapt-vs-Keep-vs-Reset` (`L1+L2+L3`, single-reviewer). Cần duyệt §7 & `L4`. |
| **`G8`** (T2) | Méo thứ hạng `single-label` vs `multi-label` | **Thu hẹp / Hoãn** | Đã phủ dày bởi `PatchML` (`P36-C1`, 315 DNN) & `ReGT` (`P37-C1`, nhãn chưa công khai). |
| **`G9`** (T2) | Cache đặc trưng CNN nhỏ có chứng nhận (`LipCache`-style) bảo vệ lớp yếu dưới shift | **Mở · Hướng E (T2 Sơ bộ `S29`/`S30`)** | 10 lớp sạch đã do `LipCache` (`P55-C1`) giải; `S30` (`P70-C1`) đã tách cơ chế `DeepCache`/`Semantic Memory`/`RetrievalGuard`; vẫn cần duyệt §7, rà đối chứng đầy đủ, EGM & `L4`. |
| **`H1`, `H2`** (T1) | Hạt giống lịch sử (`P02` writer spread; `P03` crop rejection) | **Tạm hoãn** | Chưa rà D4 riêng; `H2` đã tiến hóa trực tiếp thành `G6`. |
| **`XG01`** (T3) | Mở rộng lưới nén k-NN `dim -> joint` + xác minh chủ động ($\Delta S = \Delta A - \Delta M$) | **Ngoài sổ · Hướng D (Hoãn)** | Chờ đọc `O2` (`Certified Stopping`), khôi phục `runs.csv`/`X1_X2.html`, đưa vào `evidence.csv` & khóa byte $B$. |
| **`XG02`, `XG03`** (T3) | Bảo toàn hàng xóm vs `vote margin`; thứ tự PCA–prototype | **Chẩn đoán phụ** | Mô-đun giải thích cơ chế bên trong Hướng D (`E11`–`E16`). |
| **`XG04`, `XG05`** (T3) | Phân bổ quota lớp yếu; hòa vốn chi phí vòng đời | **Hoãn / Tiêu chí** | `XG04` chờ lớp yếu lặp lại (`NUCS`/`REDUCR`); `XG05` giữ làm lăng kính chi phí (`E23`–`E25`). |

### 5.2. Bản đồ vị trí chính xác của cả 5 hướng Gap đang mở (`Pathway A`–`E`)

Mỗi hướng mở giải quyết một `Falsifiable Research Question` riêng tại một khâu khác nhau của pipeline phân loại ảnh:

1. **Hướng A (`G1` · Tầng 1 · Khuyến nghị D5 #1) — Chọn mô hình khi thiếu nhãn validation ($m_{\text{val}} \in \{2, 4, 8\}$):**
   - *Vị trí của Gap:* Khi $m_{\text{val}} = 1$, mệnh đề giải tích chứng minh `Rule B` (`worst-class recall` + phá hòa trung bình) đồng nhất 100% với `Rule A` (`mean recall`). Ở $m_{\text{val}} \in \{2, 4, 8\}$, `recall` rời rạc chỉ có $m_{\text{val}}+1$ mức nên tạo rất nhiều đồng hạng trên pool `frozen pretrained backbones`, khiến chưa ai tách được phần lợi ích của mục tiêu lớp yếu (`B - A`) khỏi hiệu ứng phá hòa (`B - C`), hay đối chiếu với **loss liên tục theo lớp yếu nhất (`Rule E`: $\max_c \widehat{\text{CE}}_c$/Brier)** và **`LOO-CV` + retrain đủ nhãn**.
   - *Pilot-0 & Kill-Gate:* 8 frozen backbones (Supervised/DINOv2/CLIP/SigLIP), chuẩn hóa đặc trưng chặt trong từng `train fold` + `L2 logistic regression`, `CIFAR-100` & `FGVC-Aircraft`/`DTD`, 5 splits $\times$ 200 resamples; lưu bảng `per-image predictions` (lấp lỗ hổng `P15-C2` của VIBES). Kiểm khẳng định `Rule B == Rule A` tại $m_{\text{val}}=1$ trước khi mở test; áp dụng quy tắc 3 vùng với ngưỡng thực tiễn $\delta$ khóa trước.

2. **Hướng B (`G6` · Tầng 2 · Thay thế #1) — An toàn chọn lọc & Conformal đuôi lớp trên VLM dưới shift ($m_{\text{cal}} \le 5$):**
   - *Vị trí của Gap:* Trên `ImageNet-Sketch`, `worst-class coverage` rơi về **`0.00`** trên cả 4 phương pháp CP (`P27-C1`), còn trên `Waterbirds`, `softmax margin` gây chênh lệch `abstention` tới **`2.5–5.5x`** (`P28-C1`). Bốn bài gần nhất (`SCRC` `P44`, `Kandinsky` `P45`, `CALCoDe` `P30`, `PCC` `P31`) đều không giải đồng thời cả `worst-class accepted coverage` lẫn sàn chấp nhận từng lớp trên VLM dưới shift khi $m_{\text{cal}} \le 5$.
   - *Pilot-0 & Kill-Gate:* Tách riêng `Waterbirds` (chỉ đo abstention, không đo cỡ tập nhị phân) với `CIFAR-100-C` & `ImageNet-R` (kiểm sàn `>=35` test/lớp của `P31-C1`), chia phân hoạch rời rạc chống rò rỉ calibration. Cổng dừng **`AND` 3 điều kiện**: thu hẹp $\ge 25\%$ khoảng cách tới `Oracle Target-Mondrian` + giữ sàn chấp nhận $\ge 50\%$ ở *mọi* lớp (chặn mẹo từ chối 100% lớp khó) + không phình cỡ tập.

3. **Hướng C (`G7` · Tầng 2 · Đồng #1 — Đã thu hẹp sau L1/L2) — Cổng không nhãn `Adapt-vs-Keep-vs-Reset` trong VLM-TTA:**
   - *Vị trí của Gap:* `TTA-VLM` (NeurIPS'25 D&B, `P32-C1`) chứng minh **12/12** phương pháp TTA làm nổ `CLIP ECE` thêm **`+5.46` đến `+46.88 pp`** và **7/8** làm hại `SigLIP` fine-grained; `TTABC` (NeurIPS'26, `P47-C1`) khẳng định không có phương pháp nào thắng mọi shift (`R-TPT 4.54%`, online TPT không reset sụp `<10% -> 3%`). Lưu ý sau kiểm L1/L2 ([verification-audit.md](notes/verification-audit.md)): `P54-C1` (`2612.32927`) **đã** thử `C100-C` (Contrast sev.5) + `C100-G`, báo `MRec`/`MinR` (30% lớp hiếm) & dùng *exposure-rate gating* EMA; tuy vậy cả 4 bài mới (`CLIPTTA` `P46`, `TTABC` `P47`, ICLR'26 `L-TTA` `P53`, `P54`) vẫn `0` lần nhắc `ECE`, single `worst-class`, `SigLIP` (trừ `L-TTA`), hay cổng mô hình `Adapt-vs-Keep-vs-Reset`.
   - *Pilot-0 & Kill-Gate:* Thử song song luồng nhiễu đầy đủ 19 loại `CIFAR-100-C` (IID + Dirichlet) và fine-grained sạch (`Flowers102`/`FGVC-Aircraft`), tách `source-fitted TS` (hợp lệ) khỏi `target-fitted TS` (oracle), kiểm tra `leave-corruption-family-out`. Dừng ngay nếu `CLIPTTA`/`LMR`/`L-TTA` + source-TS đã giữ `ECE` $<+3\text{ pp}$ và tụt `worst-class / bottom-5%` $<2\text{ pp}$ trên `SigLIP`.

4. **Hướng E (`G9` · Tầng 2 · Sơ bộ `S29`) — Tái sử dụng đặc trưng & Bộ đệm có chứng nhận từ CNN nhỏ (`LipCache`-style):**
   - *Vị trí của Gap (3 điểm đứt gãy chi tiết tại [gap-synthesis.md §6.5](topics/03_model_selection_and_research_gaps/gap-synthesis.md#65-s29-small-cnn-feature-reuse--certified-caching-gap-anatomy-g9-27-december-2026)):* Phần cơ bản trên 10 lớp sạch đã được `LipCache` (`P55-C1`, `1.31–1.65x`), `GATEKEEPER` (`P57-C1`) và `Model Stitching` (`P58-C1`) chứng minh. Khoảng trống nằm ở:
     - *(1) Chênh lệch chứng nhận vs quyết định (`Remark 5.2`):* `LipCache` chỉ chứng nhận nội bộ `GuardNet`, không chứng nhận đồng thuận với `MainNet`/nhãn thật. Vì lượt `miss` gọi thẳng `MainNet` (đồng thuận `100%`), khi `[Recalculated]` theo $1/H$ từ Fig. 4 & Sec. 6.2 trên **CIFAR-10 sạch** ($H=0.342$, `Agree=0.967`, $\Delta\text{Acc}=2.70\text{ pp}$): tỷ lệ **bất đồng với `MainNet` tính riêng trên cache hit** lên tới **`9.65%`** và **mức mất accuracy ròng trên hit là `7.89 pp`** (SVHN: `3.19%` / `2.37 pp`; Tiny-10: `2.33%` / `0.57 pp`).
     - *(2) Mù `worst-class` & sụp đổ theo $K$:* `Tiny-ImageNet` CE tụt hit `47.2% (10) -> 5.6% (20) -> 0.47% (30) -> 0.04% (50)` (`12.4%` ngay cả với enhanced 4-loss; `CIFAR-100` chỉ được nhắc 2 lần ở pp. 10 & 18 như *future work*, `0` thí nghiệm); `0` lần nhắc `worst-class`/`imbalance`/`ECE` trong cả 4 bài (`S29-6`: 0 hits).
     - *(3) Shift & ranh giới Cache vs Cascade:* Crop/scale kéo hit CIFAR-10 xuống `9.3%/15.2%`; GPU batch-128 (`0.207 ms`) nhanh hơn NPU `GuardNet` (`0.81–1.34 ms`); `CascadePerturb` (`P56-C1`) chứng minh `SmallCNN -> ResNet-18` mất `~19 pp` trên `CIFAR-10-C` Noise-1 và bị đè deferral trên `CIFAR-P`.
   - *Pilot-0 & Kill-Gate 3 điều kiện:* So `LipCache` mặc định vs lọc đồng thuận Alg. 1 L10 ($y^G_i = y^M_i$) + siết bán kính theo lớp vs `GATEKEEPER` cascade trên `CIFAR-10/10-C` & `CIFAR-100/100-C` (đo thực batch-1 và batch-32). Dừng ngay nếu (i) `CIFAR-100` hit `<10%` ($S_{\text{time}} \le 1.05\times$), (ii) lọc đơn giản + siết toàn cục đã giữ tụt `worst-class` $<1.0\text{ pp}$, hoặc (iii) `GATEKEEPER` thắng toàn diện không cần cache. **Chờ thêm:** kiểm toán toàn văn `Semantic Memory` (ACM MM'21), `RetrievalGuard` (ICML'22), `DeepCache` (MobiCom'18) + EGM + §7 + `second reader`.

5. **Hướng D (`XG01` + `XG03`/`XG02` · Tầng 3 · Cục bộ / Tạm hoãn) — Nén bank `k-NN` dưới trần byte $B$ & ngân sách nhãn $q$:**
   - *Vị trí của Gap:* Phân rã xác suất chọn mô hình đạt đồng thời trần byte $B$ và mất recall tối đa $D(f) \le \tau$ thành $\Delta S = \Delta A - \Delta M$ (cơ hội tăng trừ bỏ lỡ khi chọn), kết hợp cơ chế đổi tập ID (`XG03`), bất biến `vote margin > 2r` (`XG02`) và phản ví dụ mẫu số ẩn `N_c`.
   - *4 rào cản chặn:* `O2` (*Certified Stopping*, ICLR 2027) chưa đọc toàn văn; thiếu `runs.csv` và `X1_X2.html`; 25+3 dòng cục bộ chưa vào `notes/evidence.csv`; chưa khóa biên tính byte $B$ (chỉ vector index hay gồm cả encoder + PCA + bank).

- **Bản ghi phản biện đối kháng EGM Goldfish (27/12/2026):** Ghi tại [research-pathways.md §6](topics/03_model_selection_and_research_gaps/research-pathways.md) và Chương 7 của `main_vi.pdf`/`main.pdf`. Ba subagent chạy trong ngữ cảnh sạch (`egm-design`, `egm-codebase-details`, `egm-comprehension`) đã bắt và sửa sạch các lỗi: trộn phạm vi/thời điểm chạy GPU, nhị phân `Waterbirds` cho conformal set-size, rò rỉ `target-TS`, thiếu `Rule E`/`LOO-CV` ở `G1`, đếm `25+3` dòng cục bộ, và cây quyết định chưa loại trừ lẫn nhau. *(Lưu ý: phản biện EGM không thay thế `second reader` người thật; `G9` mới bổ sung ở `S29` chưa qua EGM).*

---

## Phần 6 — Hệ thống Báo cáo LaTeX, BibTeX & Luận giải Chốt `D5`

| Tài liệu | Nguồn gốc & Quy mô | Vai trò & Mốc dữ liệu | Khi nào nên đọc? |
| :--- | :--- | :--- | :--- |
| **[FINAL.md](FINAL.md)** | Tệp bàn giao phản biện tại root (`661` dòng, 28–29/12) | **Tài liệu chủ quản cổng `D4.5` hiện hành (mốc `S30`):** đối chiếu `P06`, `P13` balanced acc, `P50 v2`, `Zhang`/`Marchenko`, DP `ImageNet-X` (`P68-C1`), và phán quyết **giữ `G1` ở `D4`**. | Đọc **đầu tiên** trước mọi quyết định qua hay dừng ở `D4.5`. |
| **[latex/main_vi.pdf](latex/main_vi.pdf)** & **[latex/main.pdf](latex/main.pdf)** | [main_vi.tex](latex/main_vi.tex), [main.tex](latex/main.tex) · **25 trang** song song 1-đối-1 | Báo cáo tổng hợp nội bộ toàn diện theo cấu trúc **RQ-first**, đồng bộ mốc **`S30` + `L1`–`L3`** (**81 dòng** `P01`–`P70`, phán quyết giữ `G1` ở `D4` theo `FINAL.md`, 5 hướng mở, Bảng 6.2 đủ 16 mã, đã vá `P06`/`P13`/`P22`/`P50 v2`). | Đọc trọn vẹn khi muốn một bản PDF khép kín cho nhóm và giảng viên. |
| **[D5_reason.md](D5_reason.md)** | Tệp luận giải gốc `S29` tại root (đã đồng bộ `S30`) | Lưu giữ thiết kế `Rule E`, bảng `G1`–`G9` và **ánh xạ trực tiếp 2 câu hỏi gốc trong `TAO.md` thành 1 `Falsifiable RQ`** (chuyển quyền quyết định cổng `D4.5` sang [FINAL.md](FINAL.md)). | Đọc bổ trợ khi cần ánh xạ câu hỏi `TAO.md` hoặc lập `proposal.md`. |
| **[latex/research_gap_report_vi.pdf](latex/research_gap_report_vi.pdf)** & **[latex/research_gap_report_en.pdf](latex/research_gap_report_en.pdf)** | [research_gap_report_vi.tex](latex/research_gap_report_vi.tex), [research_gap_report_en.tex](latex/research_gap_report_en.tex), [references.bib](latex/references.bib) (**14 trang**, **72 BibTeX**) | Báo cáo Research Gap chuẩn bài báo học thuật, đồng bộ mốc **`S30` + `L1`–`L3`** (**81 dòng** `P01`–`P70`: 3 gap chính gồm `G1` giữ ở `D4`, `G6`, `G7` thu hẹp + Gap 4 sơ bộ `G9`, `0` cảnh báo BibTeX). | Dùng khi cần bản trình bày ngắn gọn chuẩn hội nghị/học thuật. |

---

## Phần 7 — Mã nguồn Kiểm chứng & Hồ sơ Làm việc Cục bộ (`tasks/`, `TAO.md`, Nhật ký)

### 7.1. Mã nguồn thực thi duy nhất trong codebase: [tasks/task2612/check.py](tasks/task2612/check.py)
Đây là tệp Python độc lập (`78` dòng, không phụ thuộc thư viện ngoài, chạy bằng `python3 tasks/task2612/check.py`) kiểm chứng bằng `assert` **6 mệnh đề số học và phản ví dụ hữu hạn**:
1. **Kiểm tra `VIBES` (`vibes-ties.csv`):** Xác nhận đủ `24` cặp duy nhất `(dataset_shots, classifier)`, đúng `12` nhóm có `n_top_tied > 1`, kiểm tra chênh lệch `test_max_pct - test_min_pct == test_range_pp` sai số `< 0.00011`, và in biên độ lớn nhất theo từng classifier.
2. **Phản ví dụ mẫu số chưa biết (`XG01`):** Khẳng định `1/20 <= 0.05 < 1/19` (cùng 19 mẫu lớp $c$ đã mở với 1 lần mất, một mẫu chưa biết mà hai model đoán giống nhau làm rẽ kết quả đạt/trượt tại `5 pp`), kiểm chứng cực trị tuyến tính trên toàn bộ `243` tổ hợp (`(-1,0,1)^4 × {2,5,10}`) và khớp bảng cỡ mẫu kiểm toán Bonferroni 10 lớp với [tasks/task2612/review.md](tasks/task2612/review.md).
3. **Phản ví dụ bảo toàn hàng xóm (`XG02`):** Với chuỗi nhãn `'AABBCAB'`, tập gốc `{0,1,2}` và hai tập nén `{0,2,3}`, `{0,1,3}` cùng có overlap `2/3`, nhưng một tập giữ nguyên winner `'A'` còn tập kia đảo sang `'B'`.
4. **Phản ví dụ thứ tự PCA–prototype (`XG03`):** Trên 4 điểm đối xứng trục x `[(0,-2),(0,2),(3,0),(-3,0)]` có trục PCA chính là trục x, chọn `farthest-first` trong không gian gốc chọn ID `1`, còn chọn sau chiếu PCA chọn ID `2`.
5. **Ngược thứ tự metric (`XG04`):** Baseline `[100, 60]` với ứng viên `a=[87, 65]` và `b=[99, 59]`: `min(a) > min(b)` (`65 > 59`) nhưng `max_drop(a) > max_drop(b)` (`13 > 1`).
6. **Điểm hòa vốn năng lượng (`XG05`):** Tái tính bảng 3 của `Li et al.` (`VGG16` vs `APoZ`): `ceil((154.27 - 138.59) / (8.93e-7 - 5.61e-7)) == 47,228,916` lượt suy luận để hòa vốn GPU Wh.

### 7.2. Tự phản tư câu hỏi nghiên cứu (`TAO.md` $\to$ `REVIEW_TAO.md`)
- **[latex/TAO.md](latex/TAO.md):** Ghi chú tự review của `tducn` đặt ra 2 câu hỏi gốc (`Q1-TAO` đơn giản hóa quy trình; `Q2-TAO` cải thiện hiệu năng trên lớp khó) và nhận diện vấn đề phải có `research question` trước khi đi tìm gap.
- **[latex/REVIEW_TAO.md](latex/REVIEW_TAO.md):** Báo cáo đối chiếu `TAO.md` với 6 cụm câu hỏi trong kho, tách rõ 2 tầng `Scoping Question` vs `Falsifiable RQ`, phân biệt biến $n_{\text{test}}$ (`PCC`) khỏi $m_{\text{val}}$ (`G1`), và hệ thống hóa phễu tìm kiếm 5 tầng + `Snowballing` 2 chiều + bảng trích xuất 10 cột.

### 7.3. Chuỗi lưu vết theo ngày (Gitignored `tasks/`, `ytd.md`, `daily.md`)
- **[tasks/README.md](tasks/README.md):** Mục lục chung thư mục `tasks/`.
- **Ngày 25/12 — [tasks/task2512/README.md](tasks/task2512/README.md):** Gồm bản đọc cá nhân **[tasks/task2512/plan_tducn.pdf](tasks/task2512/plan_tducn.pdf)** *(chứa 11 native highlight annotations ở trang 4 — **tuyệt đối không biên dịch đè**)*, mã nguồn [tasks/task2512/plan_tducn_en.tex](tasks/task2512/plan_tducn_en.tex), bản lộ trình đọc [tasks/task2512/roadmap_tducn.md](tasks/task2512/roadmap_tducn.md), và bản đồ HTML tương tác [tasks/task2512/vlm_failure_modes_map.html](tasks/task2512/vlm_failure_modes_map.html) trực quan hóa các chế độ thất bại của VLM/Generative.
- **Ngày 26/12 (Nhánh cục bộ `XG01`–`XG05`, 3 bản nối tiếp):**
  - Phiên 1: [tasks/task2612/README.md](tasks/task2612/README.md) $\to$ [thao-luan.md](tasks/task2612/thao-luan.md) (17 mục thảo luận), [review.md](tasks/task2612/review.md) (review 5 nhánh `XG01`–`XG05`), [evidence.csv](tasks/task2612/evidence.csv) (25 dòng `E01`–`E25`), [search.md](tasks/task2612/search.md) (nhật ký tìm kiếm arXiv/Scholar/OpenReview), và [check.py](tasks/task2612/check.py).
  - Phiên 2: [tasks/task2612_2/README.md](tasks/task2612_2/README.md) $\to$ [cau-hoi-goc.md](tasks/task2612_2/cau-hoi-goc.md) (đối chiếu cách đặt câu hỏi gốc và tiêu chí chứng minh gap).
  - Phiên 3: [tasks/task2612_3/README.md](tasks/task2612_3/README.md) $\to$ [nguon-phuong-phap.md](tasks/task2612_3/nguon-phuong-phap.md) (AHRQ/Robinson & REPRISE) và [research-gap.md](tasks/task2612_3/research-gap.md) (3 dòng bổ sung `N01`–`N03`: `ALT-MAS`, `Xu et al.`, `PPAT`).
- **Ngày 27/12 — [tasks/task2712/README.md](tasks/task2712/README.md):** Tổng kết đầy đủ toàn bộ đợt kiểm toán `S27`–`S29`, phản biện EGM, báo cáo học thuật, tái cấu trúc RQ-first `main_vi.pdf`/`main.pdf`, `D5_reason.md` và bổ sung `G9`.
- **Nhật ký ngày cá nhân:** **[ytd.md](ytd.md)** (ngày 25/12/2026) và **[daily.md](daily.md)** (ngày 26/12 & 27/12/2026, bao gồm cả lưu vết cấu hình VS Code, `Foam`, `gitnexus`, `repomix`).

---

## Phần 8 — Quản trị Thực thi & Checklist Bắt buộc Mở cổng `D4.5 -> D5`

- **[.tmb/ROADMAP.md](.tmb/ROADMAP.md):** Theo dõi toàn bộ tiến độ có gắn bằng chứng. **Lưu ý quan trọng khi đọc:** thanh tiến độ tự sinh (`70% of the 10-phase plan`) tính trung bình cả các hạng mục kỹ thuật tài liệu đã xong (`Feature 1–4`, `Maintenance`), **không phải** tiến độ nghiên cứu khoa học (hiện `D1`–`D2` hoàn tất = `2/5` phase, `D3` mới xong 4 bảng sơ cấp, `D4.5` chưa duyệt, `D5` chưa bắt đầu).
- **[.tmb/DELEGATES.md](.tmb/DELEGATES.md):** Bảng phân công mở cho `tducn`, `Tony` và `Ân` gồm 5 tác vụ bối cảnh (`C1`–`C5`) và 6 tác vụ kiểm định gap (`R1`–`R6`), kèm 3 mẫu sao chép chuẩn (`Paper card`, `Comparison table`, `Decision card`). Hiện toàn bộ 11 hàng vẫn ở trạng thái **`Open`**.

### Checklist 5 bước bắt buộc trước khi chạy bất kỳ thí nghiệm GPU/CPU nào
1. **Hoàn tất gói kiểm `L4` (5 mục, ~30–45 phút) bởi `second reader` người thật** trên [.tmb/DELEGATES.md §3.1](.tmb/DELEGATES.md#31-focused-l4-second-reader-package-for-g1-pre-d45-gate) (`P13`, `P50 v2`, `P59`, `P60`–`P65`, `P68`–`P69` trong [FINAL.md](FINAL.md)).
2. **Kiểm chứng cơ hội `A != B` tại $K \le 100$ & biểu quyết cổng `D4.5`:** giữ `G1` chuyển sang `D5` (kết hợp `Rule D`/`Rule E_S`/`Rule E` và CV khả thi thay cho 35,2 triệu lần fit `LOO-CV` vét cạn), giữ ở `D4`, hay biểu quyết mở rộng phạm vi §7 sang **Hướng B `G6`**, **Hướng C `G7`**, hoặc **Hướng E `G9`**.
3. **Khóa ngưỡng thực tiễn $\delta$ và guardrail $-\varepsilon$** (vd: `1.5 pp` `test worst-class recall`, mức giảm `mean recall` tối đa chấp nhận được) trước khi chạm tập test.
4. **Soạn `topics/03_model_selection_and_research_gaps/proposal.md` (`Phase D5`)** theo đúng cấu trúc đơn tuyến 4 khối ở Mục 6.4 của [latex/main_vi.pdf](latex/main_vi.pdf).
5. **Chỉ sau khi `proposal.md` được duyệt:** chạy `Pilot-0` (với `G1`, khẳng định `Rule B == Rule A` tại $m_{\text{val}}=1$ trước rồi mới đánh giá $m_{\text{val}} \in \{2,4,8\}$ và lưu bảng `per-image predictions` gồm cả `sum_sq_probs` cho Brier).
