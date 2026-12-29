# Roadmap cá nhân của tducn — Cách đọc & Kiểm chứng dự án `nckh`

> File này nằm trong `tasks/task2512/` (đã nằm trong `.gitignore`, ghi chú cá nhân, không push lên repo chung).
> Cập nhật: 2026-12-25 (đã đồng bộ link và trạng thái sau `S25–S26`).

## 0. Kết luận nhanh về tính đính danh & xác thực

Trước khi bỏ thời gian đọc sâu, nắm 3 điểm cốt lõi:

1. **Tài liệu nguồn là thật và đã mở rộng kiểm chứng sơ cấp**: [evidence.csv](../../notes/evidence.csv) hiện có **49 dòng xác thực** (`P01-C1`–`P39-C1`, đủ 10/10 cột, toàn bộ qua kiểm tra full PDF/code hoặc primary proceedings). Các nguồn chính gồm `Guerin 2025 / BMVC`, `Jin 2026 / arXiv:2610.27029` [preprint v1], `Renggli 2022 / arXiv:2010.06402`, `Agostinelli 2022 / arXiv:2204.01403`, `Yang 2023 / ICML PMLR v202 yang23s`, `Shimabucoro TMLR 11/2024 (dKKY2mDEnD)`, `LAION-C 2025 / ICML PMLR v267`, `Sarridis ACM MM 2026`, `CDIM NeurIPS 2026`, `TTA-VLM NeurIPS 2025 D&B`, `UnInfo TMLR`, `LMR ACM MM 2026`, và `Herzog & Müller CVPR 2026`.
2. **Có 3 ứng viên nổi bật, nhưng `D4.5` chưa vượt qua**:
   - **Part A (in-scope):** `G1` (`worst-class recall` & finite-sample validation ties) giữ hạng #1 in-scope sau khi `S25` xác nhận 0 direct overlap trong 5 bài dẫn `S24`. Điểm nghẽn: kho `VIBES` (`6e350f0`) có **0 `per-image predictions`**, chưa có ngưỡng `delta`.
   - **Part B (expanded 2025–2026, vẫn trong image processing & image classification):** `G6` (`abstention` + class-tail conformal safety trên shifted VLMs khi thiếu nhãn) và `G7` (`Adapt-vs-Keep` gating & `ECE`/`worst-class recall` guardrails trong VLM-TTA). Cả hai khả thi trên 1 GPU, cần kiểm 4 PDF phản chứng trước khi chốt.
3. **Phân biệt con số `67%` trên `.tmb/ROADMAP.md`**: con số đó tính trung bình cả các feature tài liệu hóa đã hoàn tất. Tiến độ nghiên cứu lõi hiện là **2/5 phase (`D1–D2`)** ở mức `single-reviewer`; **D3** chờ duyệt, **D4.5** chưa qua, **D5** chưa bắt đầu (0 thí nghiệm).

---

## 1. Bản đồ ưu tiên — Nên đọc theo thứ tự nào?

Đọc theo đúng 4 chặng dưới đây để nắm toàn bộ bức tranh trong 1–2 buổi:

### Chặng 1: Nắm khung & luật chơi (15–20 phút)

1. **[README.md](../../README.md)** — Điểm vào: tổng kết 24/12 và 25/12, quy trình claim task và các điểm cần review sâu.
2. **[.tmb/LAYOUT.md](../../.tmb/LAYOUT.md)** — Cây thư mục và luồng dữ liệu: `.tmb/PLAN.md` -> `topics/` + `notes/` + `logs/` -> `latex/main.pdf`.
3. **[.tmb/ROADMAP.md](../../.tmb/ROADMAP.md)** — Đọc khối `state` và mục **Next actions**.
4. **[notes/review-protocol.md](../../notes/review-protocol.md)** — Nắm định nghĩa `prediction unit` (1 ảnh tĩnh, 1 nhãn), luật nhận/loại bài và giới hạn `single-reviewer`.

### Chặng 2: Đọc xương sống nội dung đã làm (45–60 phút)

Đọc **từ bản tổng hợp ra chi tiết**:

1. **[latex/main.pdf](../../latex/main.pdf)** (nguồn [latex/main.tex](../../latex/main.tex)) — Sách tổng hợp dạng collective reading & progress logbook (14 trang A4, bìa + mục lục + Chương 1–7), đọc liền mạch từ lịch sử đến `S25–S26`.
2. **[topics/01_image_processing_and_recognition/review.md](../../topics/01_image_processing_and_recognition/review.md)** — Bản tóm tắt D1–D2: từ máy quét SEAC -> học có nhãn 1959 -> Neocognitron/LeNet -> Bag of Keypoints & ImageNet -> bài toán chọn mô hình.
3. **[topics/02_datasets_and_evaluation/datasets.md](../../topics/02_datasets_and_evaluation/datasets.md)** — Giao thức đánh giá (USPS, MNIST, BoK, ImageNet). Chú ý ví dụ `phone recall` giảm từ `70%` xuống `55%` dù overall error giảm từ `28%` xuống `15%`.
4. **[topics/01_image_processing_and_recognition/origins.md](../../topics/01_image_processing_and_recognition/origins.md)** và **[topics/01_image_processing_and_recognition/digits.md](../../topics/01_image_processing_and_recognition/digits.md)** — Tra chi tiết `P01–P04` khi cần.

### Chặng 3: Nắm trọng tâm nghiên cứu & tổng hợp gap (40–60 phút)

1. **[topics/03_model_selection_and_research_gaps/gap-synthesis.md](../../topics/03_model_selection_and_research_gaps/gap-synthesis.md)** — Tài liệu D4 trung tâm: tách bạch **Part A (`G1`–`G5`, `H1–H2`)** và **Part B (`G6`–`G8`)**, có đầy đủ `PLAN.md` §5 Decision Tables, 8 Decision Cards và kế hoạch kiểm chứng tối thiểu trước D5.
2. **[topics/03_model_selection_and_research_gaps/gaps.md](../../topics/03_model_selection_and_research_gaps/gaps.md)** và **[vibes-ties.csv](../../topics/03_model_selection_and_research_gaps/vibes-ties.csv)** — Phân tích giải tích ở `m=1`, thống kê 12/24 nhóm có tie (biên độ lớn nhất `5.22 pp` ở `cifar10_10shots/nearest_centroid` và `4.62 pp` ở `logistic`).
3. **[.tmb/PLAN.md](../../.tmb/PLAN.md)** — Mục **4 (`D3`)**, **5 (`D4`)**, **6 (`D5`)**, **7 (change control)** và **Deviations**.
4. **[.tmb/DELEGATES.md](../../.tmb/DELEGATES.md)** — Ma trận ưu tiên, template Decision Card và bảng claim 11 task (`C1–C5`, `R1–R6`, hiện `11 Open / 0 Done`).

### Chặng 4: Tra ngược bằng chứng & lịch sử tìm kiếm

- **[notes/evidence.csv](../../notes/evidence.csv)** — Tra từng mã `P01-C1`–`P39-C1` (vị trí bảng/trang, kết quả, giới hạn, URL, mức độ kiểm tra).
- **[logs/source-search-history.md](../../logs/source-search-history.md)** — Truy vấn `OR`, `SD`, `SC`, `S1–S26` và các giới hạn truy cập (`OpenAlex HTTP 429`, 4 PDF phản chứng `G6`/`G7` còn chờ đọc).

---

## 2. Cách đọc có phản biện

Khi đọc bất kỳ file nào trong repo, tách 3 lớp thông tin:

| Lớp thông tin | Dấu hiệu nhận biết | Cách đối xử |
| :--- | :--- | :--- |
| **Số tác giả báo cáo (`[Reported]`)** | Ghi rõ tên paper + trang/bảng/hình | Mở PDF gốc kiểm lại nếu claim quyết định hướng nghiên cứu |
| **Số người đọc tính lại (`[Recalculated]`)** | Ví dụ: `5.082%` từ `102/2007`, hoặc [vibes-ties.csv](../../topics/03_model_selection_and_research_gaps/vibes-ties.csv) | Kiểm lại công thức/CSV |
| **Diễn giải / đề xuất** | Ví dụ: `G1`/`G6`/`G7`, thiết kế D5 | Coi là giả thuyết cần phản biện trước khi chạy |

**4 câu hỏi còn mở cần giải quyết (các câu cũ về Shimabucoro TMLR và `VIBES` `per-image predictions` đã được xử lý ngày 25/12):**

1. Chọn **1 hướng chính duy nhất** trước D5: ở lại scope hiện tại với `G1` hay mở rộng scope theo `.tmb/PLAN.md` §7 sang `G6` hoặc `G7`?
2. Nếu chọn `G6` hoặc `G7`, 4 PDF phản chứng còn thiếu (`SCRC` `2512.12844v2`, `Kandinsky CP` `2502.17264`, ICLR 2026 Long-Tailed VLM-TTA, NeurIPS 2025 `ClipTTA`) có làm mất `novelty` hoặc `practical value` không?
3. Nếu chọn `G1`, ngưỡng thực tiễn `delta` (theo chi phí ứng dụng) được khóa trước là bao nhiêu và khi nào tạo bảng `per-image predictions` gọn trên `frozen split`?
4. Trong `D3.1–D3.4` ([.tmb/PLAN.md](../../.tmb/PLAN.md)), 4 phép so sánh (`Bruna & Mallat`, `ResNet`, `ConvNeXt`, `DINOv2`) chưa có dòng tương ứng trong `evidence.csv` — ai sẽ mở PDF kiểm?

---

## 3. Lộ trình hành động của tducn (checklist cá nhân)

### Bước 1 — Thiết lập làm việc & kiểm nền tảng
- [ ] Đọc xong Chặng 1 & 2 (đặc biệt [latex/main.pdf](../../latex/main.pdf)).
- [ ] Đối chiếu và đồng bộ thay đổi local với GitHub repo `tducn110/nckh` (`main`, `tducn`, `tony`, `an`) — lưu ý thư mục local hiện chưa có `.git`.
- [ ] Đảm bảo `tasks/` luôn nằm trong `.gitignore` (chỉ chia sẻ `latex/`, `topics/`, `notes/`, `logs/`, `.tmb/`, `README.md`, `AGENTS.md`).

### Bước 2 — Xác thực các điểm còn treo (đã xử lý ngày 25/12/2026)
- [x] Đối chiếu bản **TMLR 11/2024** của Shimabucoro et al. (`dKKY2mDEnD`, Table 5 tr. 10 = arXiv Table 4): số liệu khớp hoàn toàn, thêm tác giả thứ 4 (`R. Chavhan`), 0 nhắc `tie-breaking`.
- [x] Kiểm **Yang et al. (2023)** Table 5 (p. 7) & code `SubpopBench` (`model_selection.py`): xác nhận `-1.8` vs `-15.0`, 0 nhắc `tie-breaking` trong 40 trang PDF, `ValWorstAccAttributeNo` phá tie ngầm bằng `.argmax('val_acc')` + sort.
- [x] Kiểm `jorisguerin/vibes-fsl` (`6e350f0`): xác nhận **0 `per-image predictions`** (chỉ 8 CSV aggregate `n_replicates=1` + 2 HDF5 split index; trích lại toàn bộ pool tốn `>1 TB`).
- [x] Hoàn tất `S24` (OpenAlex), `S25` (dọn sạch 5 dẫn xuất `S24` + 6 bài VLM/OOD/fusion) và `S26` (`G6`–`G8`, bao gồm nâng cấp `P39-C1` lên full PDF 13 trang); tổng hợp tại [gap-synthesis.md](../../topics/03_model_selection_and_research_gaps/gap-synthesis.md).

### Bước 3 — Chọn hướng đóng góp & mở D3/D4 chính thức
- [ ] Claim task đầu tiên trên [.tmb/DELEGATES.md](../../.tmb/DELEGATES.md) và phân công `second reader` (`tducn`, `Tony`, hoặc `Ân`).
- [ ] Chốt 1 trong 3 hướng (`G1`, `G6`, hoặc `G7`), hoàn tất kiểm tra tiền-D5 tương ứng (xem [gap-synthesis.md](../../topics/03_model_selection_and_research_gaps/gap-synthesis.md) mục 6) trước khi lập proposal.
- [ ] Cập nhật `\author{...}` trong [latex/main.tex](../../latex/main.tex) khi chốt danh sách tác giả và biên dịch lại PDF.

---

## 4. Ghi chú nhanh những thứ KHÔNG cần làm ngay

- Chưa chạy GPU hay train model mới (chưa qua cổng `D4.5`/`D5`).
- Chưa chỉnh sửa [plan_tducn.pdf](plan_tducn.pdf) (giữ nguyên để bảo toàn 11 `highlight annotations` ở trang 4).
- Không dùng phần trăm trên `.tmb/ROADMAP.md` làm bằng chứng tiến độ học thuật.
