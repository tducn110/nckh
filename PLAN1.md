# PLAN1 — Kế hoạch Rà soát Số liệu Công bố & Cơ chế Kiểm chứng "Chưa ai làm" (Pre-Experiment)

**Ngày lập:** 27/12/2026  
**Quan hệ với [.tmb/PLAN.md](.tmb/PLAN.md):** Đây là kế hoạch tác nghiệp cho đúng bước **rà soát bằng chứng `D4` trước khi chốt `D5`**, tách riêng để dễ duyệt. Không thay thế [.tmb/PLAN.md](.tmb/PLAN.md) và **không chạy bất kỳ thí nghiệm GPU/CPU nào**.  
**Mục tiêu theo yêu cầu mới:** *(1) xác định rõ cơ chế `verified` "chưa ai làm" dựa trên bằng chứng nào; (2) kiểm lại toàn bộ con số đã công bố trong [notes/evidence.csv](notes/evidence.csv) so với PDF gốc; (3) sửa lại các kết luận nói quá mạnh nếu phát hiện sai số, thiếu đồng nghĩa (`synonym`), hoặc giới hạn phạm vi tìm kiếm.*

---

## 1. Hiện trạng kiểm kê thực tế (đã kiểm lúc 23:25, 27/12/2026)

| Hạng mục | Số lượng thực tế | Trạng thái tải hiện tại |
| :--- | ---: | :--- |
| Tổng số dòng trong [notes/evidence.csv](notes/evidence.csv) | **69 dòng** (`P01-C1`–`P58-C1`) | Đủ cấu trúc 10 cột |
| Dòng trỏ URL PDF non-arXiv trực tiếp | **19 dòng** (**12 PDF duy nhất**) | **Đã tải đủ 12/12** vào `scratch/pdfs/` (`P01`–`P09`, `P13`, `P53`) |
| Dòng trỏ URL arXiv | **43 dòng** (**42 arXiv ID duy nhất**) | **Đã có 4/42** ở `scratch/` (`LipCache`, `CascadePerturb`, `GATEKEEPER`, `Model Stitching`); **còn 38 ID chưa tải** (tiến trình nền `dl.sh` đã dừng khi shell trước đóng, `dl.log` rỗng) |
| Dòng trỏ HTML / GitHub / OpenReview | **7 dòng** | `P13-C2`, `P15-C1`, `P15-C2` (GitHub code/CSV); `P14-C1` (OpenReview TMLR); `P17-C1`, `P22-C1` (PMLR HTML); `P24-C1` (CVF HTML) |
| Dòng chứa tuyên bố `"0 mentions/matches of ..."` | **22 dòng** | `P27`, `P28`, `P32`–`P37`, `P44`–`P49`, `P51`–`P58` |

**Lưu ý kỹ thuật đã phát hiện trên bản nháp script `scratch/verify_evidence.py`:**
1. Chưa ánh xạ 4 PDF arXiv đã tải sẵn ở thư mục `scratch/` (đang chỉ tìm trong `scratch/pdfs/`).
2. Đang kiểm số liệu xuất hiện *bất kỳ đâu* trong PDF — cần bổ sung kiểm tra **đúng trang (`location`)** cho các con số quyết định kết luận, và đánh dấu riêng PDF scan/OCR cũ (`P01`, `P02`, `P03`, `P04`, `P05`) để không báo lỗi giả do trích xuất text.
3. Phần kiểm `0 mentions` hiện chỉ tìm đúng chuỗi từ ghi trong CSV, **chưa mở rộng `synonym` / biến thể ngữ nghĩa** (xem Mục 2).
4. Chưa xử lý 7 dòng non-PDF trực tiếp (`P13-C2`, `P14-C1`, `P15-C1/C2`, `P17-C1`, `P22-C1`, `P24-C1`).

---

## 2. Cơ chế `Verified` "Chưa ai làm" — Dựa trên gì & Giới hạn ở đâu?

**Nguyên tắc cốt lõi:** Không một lượt tìm kiếm hay đếm từ khóa nào chứng minh được tuyệt đối *"trên đời chưa ai làm"*. Thứ kiểm chứng được một cách trung thực là: **một phát biểu khoảng trống hẹp đã vượt qua những tầng kiểm tra nào, trên nguồn nào, đến ngày cắt nào, và còn điểm mù nào**.

### Bốn tầng kiểm chứng (`Novelty Verification Ladder`)

| Tầng | Tên kiểm tra | Cơ chế kiểm cụ thể | Bằng chứng bắt buộc phải lưu | Điểm mù còn lại |
| :--- | :--- | :--- | :--- | :--- |
| **L1** | **Kiểm tra từ khóa chính xác (`Exact-term absence`)** | Quét toàn văn PDF (gồm bảng, chú thích, phụ lục) sau khi nối từ ngắt dòng (`-\n`) | `file PDF`, số trang quét, chuỗi tìm, số lần xuất hiện = `0` (hoặc liệt kê ngữ cảnh nếu `>0`) | Bỏ sót nếu tác giả dùng từ đồng nghĩa khác |
| **L2** | **Kiểm tra đồng nghĩa & ngữ nghĩa (`Synonym + context check`)** | Quét theo **bộ `synonym`** cố định cho từng khái niệm (bảng dưới); mọi lần khớp `>0` phải in ngữ cảnh `±120` ký tự để đọc xác nhận có giải đúng bài toán hay chỉ nhắc thoáng | Danh sách từ đồng nghĩa + bảng ngữ cảnh từng lần khớp | Bỏ sót nếu bài báo không nằm trong tập PDF đã tải |
| **L3** | **Kiểm tra độ phủ văn liệu (`External search guard`)** | Truy vấn trên arXiv + OpenAlex (title/abstract + forward/backward citation từ bài gần nhất), ghi ngày cắt (`cutoff`) và **cả kết quả = 0 lẫn kết quả > 0** | Exact query, nền tảng, ngày chạy, tổng số hits, lý do loại từng hit | Độ trễ lập chỉ mục (OpenAlex/arXiv), bài hội nghị kín, OpenReview bị cổng chống bot (`O2`) |
| **L4** | **Kiểm chứng chéo độc lập (`Human second reader`)** | Thành viên thứ 2 (`tducn`, `Tony`, hoặc `Ân`) tự đối chiếu lại các bài gần nhất của hướng được chọn và ký vào [.tmb/DELEGATES.md](.tmb/DELEGATES.md) | Tên reviewer, ngày, danh sách ID đã kiểm, kết luận đồng ý/bác bỏ | Vẫn là rà soát chọn lọc, không phải PRISMA toàn diện |

### Bảng bộ `synonym` chuẩn dùng cho tầng L2 (áp dụng trước khi kết luận "0 nhắc")

- **`worst-class`:** `worst-class`, `worst class`, `min-class`, `minimum recall`, `min recall`, `lowest-class`, `hardest class`, `weakest class`, `worst-group`, `worst group`, `subpopulation`, `class-wise`, `classwise`, `per-class`, `per class`, `minority class`, `long-tail`, `imbalanced`, `tail class`, `macro recall`, `balanced accuracy`.
- **`tie` / `tie-breaking`:** `tie`, `ties`, `tied`, `tie-break`, `tie-breaking`, `equal score`, `identical score`, `draw`, `plateau`, `indistinguishable`.
- **`ECE` / `calibration`:** `ECE`, `expected calibration error`, `calibration`, `miscalibration`, `miscalibrated`, `reliability diagram`, `temperature scaling`, `Brier`, `overconfident`.
- **`gating` / `Adapt-vs-Keep`:** `gating`, `gate`, `adapt-vs-keep`, `keep zero-shot`, `skip adaptation`, `when to adapt`, `reset`, `revert`, `collapse detection`, `stopping`, `abstain`, `abstention`, `reject option`, `deferral`.
- **`shift` / `corruption`:** `shift`, `distribution shift`, `covariate shift`, `corruption`, `perturbation`, `OOD`, `out-of-distribution`, `drift`, `blur`, `noise`.
- **`cache` / `feature reuse`:** `cache`, `caching`, `feature reuse`, `memoization`, `semantic memory`, `proxy`, `certified reuse`.

### Bốn mức gắn nhãn kết luận được phép dùng (thay cho "chưa ai làm")

1. **`Verified absent (L1+L2+L3, single-reviewer)`:** Đã quét toàn văn PDF các bài gần nhất bằng cả `exact-term` và `synonym`, cộng guard query arXiv/OpenAlex đến ngày cắt -> `0` bài giải đúng giao điểm. *Chưa có `second reader`.*
2. **`Verified absent (L1–L4)`:** Đã hoàn tất thêm kiểm chứng của người đọc thứ 2 -> đủ điều kiện để đưa qua cổng `D4.5`.
3. **`Partially verified / Preliminary`:** Mới kiểm một phần PDF hoặc còn thiếu bài ngoài arXiv / thiếu citation pass (ví dụ hiện tại của **`G9`**: chưa đọc `Semantic Memory` MM'21, `RetrievalGuard` ICML'22, `DeepCache` MobiCom'18; hoặc **`XG01`**: còn `O2`).
4. **`Contradicted / Narrowed`:** Tầng L2 phát hiện bài đã có làm trùng hoặc gần trùng câu hỏi -> bắt buộc thu hẹp hoặc hạ cấp hướng đó.

---

## 3. Các bước thực thi tiếp theo (Không chạy thí nghiệm GPU/CPU)

### Bước 1 — Hoàn tất gom PDF về `scratch/` (chỉ đọc, không đụng repo)
- Chép/symlink 4 PDF arXiv sẵn có (`2608.13144`, `2608.17711`, `2502.19335`, `2603.12433`) vào `scratch/pdfs/`.
- Chạy đồng bộ (tôn trọng rate limit `3s/request` của arXiv qua `download_paper.py`) để tải **38 PDF arXiv còn lại** (ước lượng ~2.5–3.5 phút), kiểm header `%PDF-` và kích thước > 5 KB. Ghi danh sách ID lỗi (nếu có) thành `NO_PDF` — **không đoán nội dung**.
- Với 7 dòng HTML/code/forum: ánh xạ link PDF chính thức cho `P14-C1` (OpenReview PDF nếu mở được), `P17-C1` & `P22-C1` (PMLR PDF), `P24-C1` (CVF PDF); với `P13-C2`, `P15-C1`, `P15-C2` giữ kiểm trực tiếp từ code/CSV GitHub đã ghim commit.

### Bước 2 — Nâng cấp và chạy `verify_evidence.py` trên toàn bộ 69 dòng
- **Kiểm tra số liệu đã công bố (`Number Audit`):** trích từng con số trong cột `finding` của 69 dòng, tìm trong PDF gốc và ghi rõ: *(a) khớp đúng trang ghi trong `location`*, *(b) khớp nhưng khác trang (cần sửa `location`)*, *(c) không tìm thấy (phân loại: tính lại `[Recalculated]`, OCR lỗi trên PDF scan cũ, hay sai số thật cần sửa)*, và *(d) `NO_PDF`*.
- **Kiểm tra thủ công bảng nguồn cho mọi dòng gắn `[Recalculated]` hoặc nằm trên PDF scan cũ (`P01`–`P05`):** đối chiếu trực tiếp trang ảnh PDF nếu text trích xuất mờ hoặc mất dấu.
- **Kiểm tra lại 22 dòng tuyên bố `"0 mentions/matches of"` bằng cả L1 và L2 (bộ `synonym` trên):** xuất bảng đầy đủ `id | term | exact_count | synonym_hits | sample_context`. Với mọi `synonym_hits > 0`, đọc ngữ cảnh để phân biệt *nhắc thoáng (không giải bài toán)* với *giải thật (mâu thuẫn tuyên bố cũ)*.

### Bước 3 — Phân loại kết luận & sửa tài liệu (tối thiểu, đúng chỗ sai)
- Lập 1 bảng kiểm toán ngắn ghi rõ **đã kiểm được gì, sửa gì, còn gì chưa kiểm được** (ví dụ lưu tại `notes/verification-audit.md` hoặc cập nhật trực tiếp trong `notes/evidence.csv` và `daily.md` — **không phình thêm tài liệu trùng lặp**).
- Gắn đúng nhãn 4 mức ở Mục 2 cho từng hướng mở: **`G1`**, **`G6`**, **`G7`**, **`G9`**, **`XG01`**.
- Hạ giọng mọi câu khẳng định tuyệt đối (vd: đổi *"0 trùng lặp"* / *"0 mentions"* chưa kiểm synonym thành phát biểu có **điều kiện + ngày cắt + bộ synonym + mức L1–L3**).
- Sửa các lỗi nhỏ nếu script phát hiện (số trang `location`, làm tròn số, hoặc đếm nhầm từ biến thể).
- Nếu một hướng bị tầng L2 phát hiện trùng lặp thật -> cập nhật thẳng trạng thái trong [topics/03_model_selection_and_research_gaps/gap-synthesis.md](topics/03_model_selection_and_research_gaps/gap-synthesis.md), [topics/03_model_selection_and_research_gaps/research-pathways.md](topics/03_model_selection_and_research_gaps/research-pathways.md), và [D5_reason.md](D5_reason.md).

### Bước 4 — Điểm dừng rõ ràng (Scope Boundary)
- **Không làm trong lượt này:** không chạy GPU/CPU model, không sinh `per-image predictions`, không tự ký `second reader` người thật (`L4`), không vượt rào OpenReview (`O2`), không viết `proposal.md` (`D5`).
- **Chốt đầu ra xong bước 1–3:** trả lại báo cáo ngắn gọn gồm:
  1. Tỷ lệ dòng và số liệu khớp chính xác trên PDF gốc (tách rõ lỗi thật / OCR / `[Recalculated]` / `NO_PDF`).
  2. Mọi phát hiện mới từ bước quét `synonym` L2 trên 22 dòng `"0 mentions"`.
  3. Bảng xếp hạng độ sạch `L1–L4` của 5 hướng mở (`G1`, `G6`, `G7`, `G9`, `XG01`) và danh sách kết luận đã sửa.

---

## 4. Tự kiểm lại `PLAN1.md` trước khi chạy (Sanity Checklist)

- [x] Không chạy thí nghiệm mới, đúng yêu cầu *"chỉ check con số ở trong các bài đã được công bố"*.
- [x] Đã nêu rõ cơ chế `verified` "chưa ai làm" dựa trên 4 tầng `L1`–`L4` + giới hạn trung thực (không khẳng định tuyệt đối).
- [x] Đã kiểm kê chính xác số liệu từ `notes/evidence.csv` (`69` dòng = `43` arXiv / `42` ID duy nhất + `19` non-arXiv PDF / `12` file duy nhất + `7` HTML/GitHub/OpenReview; `22` dòng `"0 mentions"`).
- [x] Đã phát hiện và ghi rõ lỗi `dl.sh` dừng sớm + 4 thiếu sót của bản nháp `scratch/verify_evidence.py` trước khi chạy tiếp.
- [x] **Hoàn tất chạy Bước 1–3 ngày 27/12/2026:** kết quả đầy đủ tại [notes/verification-audit.md](notes/verification-audit.md) (`42/42` arXiv + `12/12` non-arXiv PDF + `3/3` GitHub code; `353` numeric tokens, `0` số bịa đặt; sửa 2 lỗi thực chất ở `P54-C1` và `P55-C1`, làm rõ `[Recalculated]`/`rounded` ở `P23-C1`/`P44-C1`, thu hẹp kết luận `G7`).
- [x] **Đồng bộ sau đợt kiểm toán phản biện `S30` (28–29/12/2026, [FINAL.md](FINAL.md)):** đối chiếu công khai 4 bài `NO_PDF` qua arXiv (`P14`, `P17`, `P22`, `P24`), vá `P06`/`P13`/`P22` `li25aw`/`P32`/`P50 v2`/`references.bib`, mở rộng [notes/evidence.csv](notes/evidence.csv) lên **81 dòng** (`P01-C1`–`P70-C1`), hạ nhãn `G1` về `Narrowed / Held in D4`, và mở gói 5 mục `L4` tại [.tmb/DELEGATES.md §3.1](.tmb/DELEGATES.md#31-focused-l4-second-reader-package-for-g1-pre-d45-gate). Còn mở: `O2`/`O3` (OpenReview), rà đối chứng đầy đủ + EGM cho `G9`, và ký duyệt `L4` người thật.
