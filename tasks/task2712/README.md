# Tổng hợp đầy đủ ngày 27/12/2026 (`task2712`)

- **Loại bản:** `bản update` (tổng kết toàn bộ công việc ngày 27/12/2026, lưu local trong `tasks/`).
- **Liên kết bản trước:** Tiếp nối [tasks/task2612_3](../task2612_3/README.md), [tasks/task2612_2](../task2612_2/README.md), [tasks/task2612](../task2612/README.md) (26/12/2026) và [tasks/task2512](../task2512/README.md) (25/12/2026). Giữ nguyên toàn bộ các bản cũ (bao gồm [plan_tducn.pdf](../task2512/plan_tducn.pdf) với 11 native highlight annotations ở trang 4).
- **Vấn đề ở bản trước & lý do tạo bản mới:**
  1. Đến cuối ngày 26/12, bốn bảng so sánh sơ cấp `D3.1`–`D3.4` (`PLAN.md` §4) chưa kiểm chứng trực tiếp từ PDF arXiv; các bài phản chứng trọng yếu cho `G6` (`SCRC`, `Kandinsky CP`) và `G7` (`CLIPTTA`, `TTABC`, ICLR 2026 `L-TTA`) chưa được kiểm toán toàn văn; và nhánh cục bộ `XG01`–`XG05` chưa được ghép phân tầng quản trị rõ ràng với `G1`–`G8`.
  2. Khi tự review [latex/TAO.md](../../latex/TAO.md) và `main.pdf` ngày 27/12, phát hiện bố cục cũ của `main.tex`/`main_vi.tex` đổ các bài phản chứng ở Chương 5 trước khi nêu `Research Question` ở Chương 6, đồng thời chỉ hiện 4 hướng mở (`G1`, `G6`, `G7`, `XG01`) khiến người đọc tưởng bị thiếu `G2`–`G5` và `G8`.
  3. Cần chốt một bản luận giải chọn 1 hướng D5 khuyến nghị ở root ([D5_reason.md](../../D5_reason.md)) kèm câu trả lời rõ về phương pháp đề xuất, giá trị nghiên cứu, kiểm toán tiền lệ và khả năng follow theo 2 câu hỏi gốc trong `TAO.md`.

---

## 1. Tổng kết toàn bộ các hạng mục hoàn thành ngày 27/12/2026

### 1.1. Kiểm toán nguồn sơ cấp `S27` & `S28` (nâng `notes/evidence.csv` lên 65 dòng xác thực)
- **Lượt `S27` (`P40-C1`–`P52-C1`, 13 PDF arXiv):**
  - Xác thực toàn bộ 4 bảng `D3.1`–`D3.4`: `Bruna & Mallat` (`1203.1513`, `P40-C1/C2`), `ResNet` (`1512.03385`, `P41-C1`), `ConvNeXt` (`2201.03545`, `P42-C1`), `DINOv2` (`2304.07193`, `P43-C1`).
  - Kiểm toán toàn văn phản chứng `G6` (`SCRC` `P44-C1`, `Kandinsky CP` `P45-C1`), `G7` (`CLIPTTA` `P46-C1`, `TTABC` `P47-C1`), `G4` (`2503.18258` `P48-C1`, `RCAP` `P49-C1`, `Deng 2610.06846` `P50-C1`), và `G3` (hai benchmark TMLR 2025 `2307.08187` `P51-C1` & `2507.07780` `P52-C1`).
  - Chạy truy vấn bảo vệ arXiv `S27-14` cho `G1` (`0 hits`).
- **Lượt `S28` (`P53-C1`–`P54-C1`, OpenAlex + arXiv plugin CLIs):**
  - Tải và kiểm toán toàn văn bản PDF chính thức ICLR 2026 của **`L-TTA`** (`W7236515345`, 39 trang, `P53-C1` — 0 lần nhắc `ECE`, `calibration`, `worst-class`, `gating`, `stopping`), **gỡ chặn hoàn toàn cựu `O1` cho `G7`**.
  - Kiểm toán bài mới tháng 12/2026 `arXiv:2612.32927` (`P54-C1`, `RA-LAST`/`PI-LAST` — 0 `ECE`/`worst-class`/`SigLIP`/`Adapt-vs-Keep`).
  - Chạy truy vấn bảo vệ arXiv `S28-3` (`G6`: tổng 2 hits, đều đã kiểm `P27`/`P30`) và `S28-4` (`G7`: tổng 1 hit, đã kiểm `P32`).
  - Sổ nguồn chưa mở chỉ còn duy nhất **`O2`** (ICLR 2027 *Certified Stopping for Active Model Selection*, chặn OpenReview, chỉ ảnh hưởng Tier 3 `XG01`).

### 1.2. Phản biện đối kháng EGM Goldfish & Báo cáo học thuật song ngữ
- Hoàn tất phản biện độc lập 3-agent EGM Goldfish (`egm-design`, `egm-codebase-details`, `egm-comprehension`) trên [research-pathways.md](../../topics/03_model_selection_and_research_gaps/research-pathways.md), xử lý toàn bộ lỗi phân tầng, baseline, rò rỉ calibration/target-TS, cổng dừng `AND`, ký hiệu toán học và cây quyết định loại trừ lẫn nhau.
- Biên soạn và kiểm tra trực quan bộ **Báo cáo Research Gap chuẩn học thuật** kèm BibTeX 57 mục ([references.bib](../../latex/references.bib)): [research_gap_report_en.pdf](../../latex/research_gap_report_en.pdf) (12 tr.) và [research_gap_report_vi.pdf](../../latex/research_gap_report_vi.pdf) (12 tr.).

### 1.3. Tự review `TAO.md` -> `REVIEW_TAO.md` & Tái cấu trúc `main` theo logic `RQ-first`
- Đối chiếu [latex/TAO.md](../../latex/TAO.md) với toàn bộ 65+25+3 dòng bằng chứng tại [latex/REVIEW_TAO.md](../../latex/REVIEW_TAO.md): phân tách rõ 2 tầng câu hỏi (`Scoping Question` vs `Falsifiable RQ`), tách biến $n_{\text{test}}$ (`PCC` `P31-C1`) khỏi $m_{\text{val}}$ (`G1`), liệt kê 6 cụm RQ đã làm trong repo và chuẩn hóa phễu tìm kiếm 5 tầng + `Snowballing` 2 chiều + bảng trích xuất 10 cột.
- Tái cấu trúc song song 1-đối-1 cả [latex/main_vi.tex](../../latex/main_vi.tex) ([main_vi.pdf](../../latex/main_vi.pdf), **23 trang**) và [latex/main.tex](../../latex/main.tex) ([main.pdf](../../latex/main.pdf), **23 trang**):
  - **Chương 1:** 1 `Scoping Question` rộng + khẳng định vai trò tổng hợp `D1`–`D4` trên nhiều hướng mở, chưa chốt đề tài.
  - **Chương 2–4:** Mỗi chương có `Guiding Question` riêng; **Chủ đề 1 (Chương 3)** viết lại đúng mạch **`P01 -> P02 -> P04b/P04 -> P03`** (mỗi bài trả lời 1 câu hỏi ngắn, tách hẳn khỏi 4 hướng gap).
  - **Chương 5:** 4 hướng ứng viên độc lập (`G1`, `G6`, `G7`, `XG01`), mỗi hướng là 1 khối khép kín **`Falsifiable RQ -> Tiền lệ đã trả lời -> Research Gap còn thiếu -> Pilot-0 & Kill-Gate`**, đồng bộ tới `S28`.
  - **Chương 6:** Bảng 4 cột `PLAN.md` §5, **Bảng 6.2 kiểm kê tuần tự đủ cả 15 mã `G1`–`G8`, `H1`–`H2`, `XG01`–`XG05`** (giải đáp dứt điểm lý do `G2`–`G5`/`G8` không lên Chương 5), cây quyết định sau `S28`, và **Mục 6.4 Khung mẫu chuyển tiếp đơn tuyến sang `D5` (`proposal.md`)**.
  - **Chương 7:** Kiểm toán EGM, chỉ mục 65 dòng (`P01`–`P54`) + 25+3 dòng cục bộ, và tài liệu tham khảo đầy đủ.
  - **Kiểm chứng LaTeX (`latex-authoring` skill):** `lint_tex.py` `0 error / 0 warning`; `build_tex.py --engine xelatex --clean-aux` thành công; log XeLaTeX `0 Missing character`, `0 Overfull \hbox`, `0 Undefined`; Visual QA đã kiểm ảnh trực tiếp và sửa sạch tràn bìa, orphan caption Bảng 3.1, orphan heading 1.3 và chia hộp Mục 6.4.

### 1.4. Luận giải chọn 1 hướng D5 tại root (`D5_reason.md`) & Đồng bộ tài liệu repo
- Tạo [D5_reason.md](../../D5_reason.md) ở root, trả lời trực tiếp cả 5 câu hỏi lớn:
  1. Giải thích đầy đủ toàn bộ chuỗi **`G1`–`G8` (+ `H1`–`H2`, `XG01`–`XG05`)** vì sao `G2`–`G5` và `G8` bị loại/thu hẹp/hoãn.
  2. Khuyến nghị **1 hướng D5 số 1: Hướng A (`G1` · Tier 1 In-Scope #1)** (kèm phương án thay thế Tier 2 là **`G6`** nếu giảng viên yêu cầu trần hội nghị top-tier + duyệt §7 + có 1 GPU xuyên suốt).
  3. Trình bày phương pháp đề xuất chủ lực (**Frozen-Feature Continuous Worst-Class Selection: `Rule E` $\max_c \widehat{\text{CE}}_c$/Brier + `LOO-CV` đối chiếu `Rule A`–`D`** trên 8 frozen backbones, 0 fine-tune) và tính đối xứng khoa học *win-win falsifiable*.
  4. Làm rõ 3 tầng **giá trị nghiên cứu** (khoa học/giải tích, bảng dữ liệu `per-image predictions` lấp lỗ hổng `P15-C2` của VIBES, và `Research Need` thực tiễn) cùng bảng đối chiếu tiền lệ 10 công trình gần nhất (`0` trùng lặp trực tiếp).
  5. Trả lời rõ **CÓ thể follow đồng thời cả 2 câu hỏi gốc trong `TAO.md`** trong hướng `G1` bằng bảng ánh xạ từng cụm từ sang biến kiểm thử định lượng và đề xuất 1 câu `Falsifiable RQ` hợp nhất cho `proposal.md`.
- Đồng bộ toàn bộ tài liệu liên quan: [README.md](../../README.md), [.tmb/PLAN.md](../../.tmb/PLAN.md), [.tmb/ROADMAP.md](../../.tmb/ROADMAP.md) (đã dọn mục `S28` bị lặp và chạy lại `roadmap_progress.py`), [.tmb/LAYOUT.md](../../.tmb/LAYOUT.md), [research-pathways.md](../../topics/03_model_selection_and_research_gaps/research-pathways.md), [gap-synthesis.md](../../topics/03_model_selection_and_research_gaps/gap-synthesis.md), [latex/REVIEW_TAO.md](../../latex/REVIEW_TAO.md), [tasks/README.md](../README.md) và [daily.md](../../daily.md).

### 1.5. Bổ sung hướng ứng viên mới `G9` (`S29` — Tái sử dụng đặc trưng từ CNN nhỏ kiểu `LipCache`)
- **Kiểm toán 4 PDF sơ cấp mới (`P55-C1`–`P58-C1`, nâng `notes/evidence.csv` lên 69 dòng):** `LipCache` (`arXiv:2608.13144v1`, 21 tr., `P55-C1`), `CascadePerturb` (`arXiv:2608.17711v2`, 10 tr., `P56-C1`), `GATEKEEPER` (NeurIPS 2025, `arXiv:2502.19335v3`, 31 tr., `P57-C1`), và `Revisiting Model Stitching` (CVPR 2026, `arXiv:2603.12433v3`, 16 tr., `P58-C1`), kèm 2 truy vấn bảo vệ arXiv `S29-5`/`S29-6` (`0` kết quả ở giao điểm `semantic/feature cache + worst-class/shift/imbalance/calibration`).
- **Kết luận trung thực "có làm được không?":** **CÓ làm được** — cơ chế dùng CNN nhỏ 1-Lipschitz (`GuardNet`) trích đặc trưng để tái sử dụng kết quả cache thay vì chạy lại `MainNet` đã được `LipCache` chứng minh trên 3 bộ 10 lớp sạch (`1.31–1.65x`). Tuy nhiên, `LipCache` lộ 4 giới hạn nặng: Remark 5.2 chỉ chứng nhận nội bộ `GuardNet` (không bảo chứng đúng `MainNet`/nhãn thật), hit rate sụp mạnh khi tăng số lớp (`47.2% -> 0.04%` CE; `12.4%` enhanced tại $K=50$; chưa thử `CIFAR-100`), `0` đo `worst-class`/`ECE`, và sụp dưới crop/scale/corruption (`P55-C1`, `P56-C1`).
- **Tích hợp nhất quán toàn repo:** Thêm **`G9` (`Hướng E` · Tầng 2 Mở rộng §7 — Sơ bộ sau `S29`)** vào [research-pathways.md](../../topics/03_model_selection_and_research_gaps/research-pathways.md), [gap-synthesis.md](../../topics/03_model_selection_and_research_gaps/gap-synthesis.md), [D5_reason.md](../../D5_reason.md) (giữ `G1` là #1 D5), [latex/main_vi.tex](../../latex/main_vi.tex) & [latex/main.tex](../../latex/main.tex) (biên dịch lại & Visual QA), `README.md`, `.tmb/PLAN.md`, `.tmb/ROADMAP.md`, `.tmb/LAYOUT.md` và `daily.md`.

### 1.6. Cẩm nang `READING.md` & Kiểm toán `L1`–`L4` (`PLAN1.md`, `notes/verification-audit.md`)
- Tạo [READING.md](../../READING.md) ở root: cẩm nang đọc hoàn chỉnh toàn bộ codebase kèm hướng dẫn phương pháp đọc (Keshav 3-Pass, Andrew Ng CS230, `QALMRI`, Snowballing/PICOS + 6 tricks/tips) và bảng thứ tự đọc tuần tự **52/52 tệp (`#01`–`#52`)**.
- Lập [PLAN1.md](../../PLAN1.md) chuẩn hóa **thang kiểm chứng "chưa ai làm" 4 tầng (`L1`–`L4`)** và chạy kiểm toán số liệu công bố toàn diện (`run_full_audit.py`, 0 thí nghiệm GPU/CPU) lưu tại [notes/verification-audit.md](../../notes/verification-audit.md):
  - `69` dòng `notes/evidence.csv` (`62` PDF: `42/42` arXiv + `12/12` non-arXiv, `3/3` mã/CSV GitHub OK, `4` `NO_PDF` HTTP 403/404 không vượt rào).
  - `353` numeric tokens trích từ `finding`: `277` đúng trang `location`, `59` khác trang cùng PDF, `17` token giải trình đầy đủ (`0` số liệu bịa đặt).
  - Kiểm `L1` (`103/104` từ đúng `= 0`, sửa **`P55-C1`** nhắc `CIFAR-100` 2 lần như *untested future work*) và **`L2`** (phát hiện **`P54-C1`** có `C100-C`, `MRec`/`MinR` 30% lớp hiếm nhất, *exposure-rate gating* -> **thu hẹp `G7`**; vẫn `0` `ECE`/single `worst-class`/`SigLIP`/`stopping`/cổng `Adapt-vs-Keep-vs-Reset`).
- Đồng bộ và biên dịch lại **toàn bộ 4 PDF LaTeX** sau `S29` + kiểm toán `L1`–`L3`: [main_vi.pdf](../../latex/main_vi.pdf), [main.pdf](../../latex/main.pdf), [research_gap_report_vi.pdf](../../latex/research_gap_report_vi.pdf), [research_gap_report_en.pdf](../../latex/research_gap_report_en.pdf) (mở rộng [references.bib](../../latex/references.bib) lên **61 mục** thêm `P55`–`P58`).

---

## 2. Danh sách thay đổi chính (đợt 27/12/2026)

| File | Hành động | Tóm tắt nội dung |
| :--- | :--- | :--- |
| [D5_reason.md](../../D5_reason.md) | Tạo mới (root) | Luận giải chọn 1 hướng D5 (`G1` #1, `G6` thay thế, `G9` sơ bộ), bảng đủ `G1`–`G9`, phương pháp `Rule E`+`LOO-CV`, giá trị, tiền lệ và ánh xạ 2 câu hỏi `TAO.md` |
| [READING.md](../../READING.md) | Tạo mới & đồng bộ | Cẩm nang đọc toàn bộ codebase (`52/52` tệp tuần tự, phương pháp đọc học thuật + 6 tricks/tips) |
| [PLAN1.md](../../PLAN1.md) & [notes/verification-audit.md](../../notes/verification-audit.md) | Tạo mới & hoàn tất | Thang kiểm chứng `L1`–`L4` và báo cáo kiểm toán 69 dòng (`353` tokens, `0` bịa đặt; sửa `P23-C1`, `P44-C1`, `P54-C1`, `P55-C1`) |
| [latex/main_vi.tex](../../latex/main_vi.tex) & [main_vi.pdf](../../latex/main_vi.pdf) | Tái cấu trúc & rebuild | Cấu trúc RQ-first, Chủ đề 1 `P01->P02->P04b/P04->P03`, 5 hướng mở (`G1`, `G6`, `G7` đã thu hẹp, `G9` sơ bộ, `XG01`), Bảng đủ 16 mã, đồng bộ `S29` + `L1`–`L3` (69 dòng) |
| [latex/main.tex](../../latex/main.tex) & [main.pdf](../../latex/main.pdf) | Tái cấu trúc & rebuild | Bản tiếng Anh song song 1-đối-1 với `main_vi.pdf` |
| [latex/research_gap_report_vi.tex](../../latex/research_gap_report_vi.tex) & [.pdf](../../latex/research_gap_report_vi.pdf) | Cập nhật & rebuild | Nâng từ `S28` (54 bài) lên `S29` + `L1`–`L3` (58 bài, 69 dòng), thêm Gap 4 sơ bộ (`G9`), sửa `P54-C1`/`P23-C1` |
| [latex/research_gap_report_en.tex](../../latex/research_gap_report_en.tex) & [.pdf](../../latex/research_gap_report_en.pdf) | Cập nhật & rebuild | Bản tiếng Anh song song 1-đối-1 với `research_gap_report_vi.pdf`, dùng [references.bib](../../latex/references.bib) (61 mục) |
| [latex/REVIEW_TAO.md](../../latex/REVIEW_TAO.md) | Tạo mới & cập nhật | Đối chiếu `TAO.md` với các cụm RQ đã làm và chuẩn hóa phương thức tìm kiếm 5 tầng |
| [research-pathways.md](../../topics/03_model_selection_and_research_gaps/research-pathways.md) & [gap-synthesis.md](../../topics/03_model_selection_and_research_gaps/gap-synthesis.md) | Cập nhật | Đồng bộ `S29` + `L1`–`L3` (69 dòng, `G7` thu hẹp, `G9` sơ bộ + Decision Card §6.5), bảng tuần tự `G1`–`G9` |
| [README.md](../../README.md), [.tmb/PLAN.md](../../.tmb/PLAN.md), [.tmb/ROADMAP.md](../../.tmb/ROADMAP.md), [.tmb/LAYOUT.md](../../.tmb/LAYOUT.md) | Cập nhật | Đồng bộ mốc `S29` + `L1`–`L3` (69 dòng), chạy `roadmap_progress.py` |
| [tasks/task2712/README.md](README.md), [tasks/README.md](../README.md), [daily.md](../../daily.md) | Tạo mới & cập nhật | Lưu trữ tổng kết đầy đủ ngày 27/12/2026 (local gitignored) |

*Lưu ý `.gitignore`:* `D5_reason.md` (tại root) và `latex/TAO.md`, `latex/REVIEW_TAO.md` hiện không nằm trong `.gitignore`; nếu muốn giữ `TAO.md` / `REVIEW_TAO.md` chỉ ở local khi push GitHub thì thêm vào `.gitignore` hoặc chuyển vào `tasks/task2712/`.

---

## 3. Phần tiếp theo (Cổng phê duyệt `D4.5 -> D5`)

- [ ] Đọc [D5_reason.md](../../D5_reason.md) và [latex/main_vi.pdf](../../latex/main_vi.pdf) (đặc biệt Chương 3 Chủ đề 1, Chương 5 Hướng A `G1`, và Bảng 6.2 đủ `G1`–`G8`).
- [ ] Họp nhóm (`tducn`, `Tony`, `Ân`) + giảng viên để chốt chính thức **Hướng A (`G1`)** (hoặc biểu quyết mở rộng §7 sang **Hướng B `G6`**).
- [ ] Phân công `second reader` người thật trên [.tmb/DELEGATES.md](../../.tmb/DELEGATES.md) kiểm độc lập các dòng `P13`–`P20`, `P50`.
- [ ] Chốt ngưỡng thực tiễn $\delta$ (vd: `1.5 pp` `test worst-class recall`) và tạo `topics/03_model_selection_and_research_gaps/proposal.md` (`D5`) trước khi chạy bất kỳ thí nghiệm GPU/CPU nào.
