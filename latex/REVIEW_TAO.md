# Review đối chiếu `TAO.md` với toàn bộ lịch sử nghiên cứu `nckh`

**Ngày lập:** 27/12/2026  
**Nguồn đối chiếu:** [`latex/TAO.md`](TAO.md) so với toàn bộ hồ sơ nghiên cứu trong repo (`README.md`, `.tmb/PLAN.md`, `notes/review-protocol.md`, `notes/evidence.csv` với 65 dòng `P01-C1`–`P54-C1`, `logs/source-search-history.md` `OR1`–`S28`, `topics/03_model_selection_and_research_gaps/research-pathways.md`, `gap-synthesis.md`, `gaps.md`, `latex/main.tex`, `latex/research_gap_report_vi.tex`, và nhánh cục bộ `tasks/task2612*` với 25+3 dòng `E01`–`E25`, `N01`–`N03`).

> **Cập nhật trạng thái sau lần review này (đồng bộ `S30`, 28–29/12/2026):**
> 1. Tài liệu bàn giao phản biện chủ quản tiền-`D4.5` hiện nay là [`../FINAL.md`](../FINAL.md) (mốc **`S30`**, **81 dòng** `P01-C1`–`P70-C1` trong `notes/evidence.csv`): cập nhật `P06`, cột `balanced accuracy` của `P13` (`+0.9/+1.0 pp`), `P50 v2`, 9 dòng tiền lệ từng phần mới (`P59`–`P67`, nổi bật `Zhang Boundary Mass` & `Marchenko–Somov`), và phép tính DP `ImageNet-X` (`P68-C1`), đưa ra phán quyết **giữ `G1` ở `D4` để kiểm thêm cơ hội `A != B` tại $K \le 100$ và hoàn tất gói `L4` tại `.tmb/DELEGATES.md §3.1`**.
> 2. Cả hai bản `latex/main_vi.pdf` và `latex/main.pdf` (25 tr. song song 1-đối-1) cùng bộ báo cáo học thuật `latex/research_gap_report_vi.pdf` / `research_gap_report_en.pdf` (`72` BibTeX) đã được đồng bộ hóa tới mốc `S30` (vá đủ `P06`/`P13`/`P22` `li25aw`/`P50 v2` và phản ánh phán quyết giữ `G1` ở `D4`).
> 3. [`../D5_reason.md`](../D5_reason.md) lưu giữ ánh xạ 1-đối-1 hai câu hỏi gốc trong `TAO.md` và thiết kế `Rule E` (phán quyết cổng `D4.5` theo [`../FINAL.md`](../FINAL.md)). Cả 5 hướng ứng viên (`G1`, `G6`, `G7`, `G9`, `XG01`) vẫn ở trạng thái mở (chưa qua `D4.5`, chưa có `second reader` người thật `L4` và `0` thí nghiệm chạy).

---

## Tóm tắt kết luận nhanh

1. **Nhận định mới trong `TAO.md` đúng về bản chất, nhưng cần tách 2 tầng câu hỏi:** Đúng là muốn tìm `research gap` phải có `research question` làm mốc — điều này khớp trực tiếp định nghĩa của Robinson et al. (AHRQ 2011) rằng gap chỉ tồn tại *for a given question* (`tasks/task2612_3/nguon-phuong-phap.md`). Tuy nhiên, thực tế nghiên cứu vận hành theo vòng lặp 2 tầng: **Scoping Question (câu hỏi định hướng rộng để khoanh vùng đọc)** -> **Literature Mapping & đối chiếu bảng thực nghiệm** -> **Candidate Gap** -> **Falsifiable Research Question (câu hỏi hẹp có thể kiểm chứng/bác bỏ)**. Hai câu hỏi ở phần `TOPIC` của `TAO.md` hiện đang ở tầng **Scoping Question (mức L3–L5)**, chưa đủ hẹp để đi chứng minh `research gap`.
2. **Các nghiên cứu trước đó trong repo thực sự đang đi theo NHIỀU `research question` khác nhau (không phải một câu hỏi duy nhất):** Từ 24/12 đến 27/12, repo đã tích lũy **6 cụm câu hỏi khác nhau** (1 cụm nền tảng lịch sử `D1–D3`, 4 nhánh ứng viên chủ lực nằm trên 3 tầng quản trị `G1`, `G6`, `G7`, `XG01–XG05`, và 1 cụm các nhánh đã loại/hoãn `G2`, `G3`, `G4`, `G5`, `G8`, `H1`, `H2`). Cảm giác mơ hồ khi đọc lại mới phần `main.pdf` xuất phát từ hai nguyên nhân: (a) nhiều `research question` thuộc các stage khác nhau của pipeline cùng nằm chung một tài liệu tổng hợp trước khi chốt 1 hướng duy nhất, và (b) hai câu hỏi trong `TAO.md` đang rộng hơn và đặt ở góc nhìn khác với phần lớn các nhánh đã đi sâu.
3. **Cảnh báo quan trọng khi bám theo 2 câu hỏi của `TAO.md`:**
   - **Câu hỏi 1 (`TAO.md`)** (đơn giản hóa quy trình bằng kết hợp phương pháp hiện có, giữ hiệu năng chấp nhận được) khớp gần nhất với nhánh **Tier 3 `XG01–XG05`** (`X1 × X2`: nén `k-NN` bằng `PCA + prototype selection` dưới trần byte `B` và ngưỡng mất recall `τ`), và một phần với **Tier 1 `G1`** (dùng `frozen backbone` thay vì fine-tune).
   - **Câu hỏi 2 (`TAO.md`)** (kết hợp phương pháp hiện có để cải thiện lớp khó nhận diện) nếu giữ nguyên phát biểu chung sẽ chạm thẳng vào 2 nhánh đã bị kiểm toán là **đã giải quyết / quá đông đúc** trong năm 2025–2026: **`G4`** (lọc dữ liệu / chọn backbone cho `worst-group accuracy`: `P21-C1`, `P48-C1`, `P49-C1`) và **`G5`** (kết hợp `DINOv2 + CLIP` cho `OOD`/lớp khó: `P25-C1` `CDIM`, `P26-C1` $A^2$). Để còn `research gap` thật, câu hỏi 2 phải thu hẹp sang đúng stage còn trống: **Model Selection khi thiếu nhãn val (`G1`)**, **Selective Abstention + Conformal đuôi lớp (`G6`)**, hoặc **Gating VLM-TTA không nhãn (`G7`)**.

> **Lưu ý đồng bộ tài liệu khi tự review:** Bản `latex/main.pdf` (internal progress logbook) phản ánh mốc kiểm toán `S27` (63 dòng trong `notes/evidence.csv`, khi đó bài ICLR 2026 `L-TTA` mã `O1` vẫn đang bị chặn). Bản mới hơn là `latex/research_gap_report_vi.pdf` phản ánh mốc `S28` (65 dòng `P01-C1`–`P54-C1`, đã tải và kiểm toán toàn văn `L-TTA` `P53-C1` + `arXiv:2612.32927` `P54-C1`, qua đó gỡ chặn cho `G7`).

---

## Phần 1. Review chi tiết từng nội dung trong `TAO.md`

### 1.1. Quy trình tư duy ở mục `1. Research gap`

| Mục trong `TAO.md` | Đánh giá | Điểm đã chuẩn | Điểm cần chỉnh / bổ sung |
| :--- | :--- | :--- | :--- |
| **Gạch 1:** Chốt các câu hỏi nghiên cứu cụ thể (hiện tại chưa có) | **Đúng hướng** | Nhìn ra đúng nguyên nhân gây lan man khi đọc paper: thiếu câu hỏi mục tiêu để sàng lọc bằng chứng. | Tách rõ **Scoping Question** (rộng, dùng để bắt đầu search) khỏi **Falsifiable RQ** (hẹp, chỉ chốt được sau khi đã rà sơ bộ cơ chế và tiền lệ theo chuẩn `PLAN.md` §5 D4.1). |
| **Gạch 2:** Đọc paper ghi vào bảng (mỗi class bao nhiêu mẫu test, lỗi liên quan mẫu, kết quả thực nghiệm) | **Đúng hướng, còn thiếu cột** | Tập trung vào dữ liệu định lượng và lỗi thực tế thay vì tóm tắt cảm tính. | Chỉ ghi *số mẫu `test` mỗi class* là chưa đủ. Cần thêm 4 cột bắt buộc theo `review-protocol.md` và `DELEGATES.md`: (1) **số mẫu `train`/`val`/`cal` mỗi class**, (2) **cách chia split & nguy cơ `data leakage`** (`source-aware split`, `writer-disjoint split`), (3) **baseline & ràng buộc ngân sách** (`q`, `B`, `GPU`), (4) **metric & đơn vị** (`overall acc` vs `worst-class recall` vs `ECE`). |
| **Gạch 3:** Đánh giá paper trước có trả lời thỏa đáng không — là thiếu hụt hay giới hạn | **Rất chuẩn** | Khớp trực tiếp khung 4 nguyên nhân thiếu bằng chứng của AHRQ/Robinson (`insufficient/imprecise`, `biased`, `inconsistent`, `not the right information`). | Cần phân biệt 3 tầng thiếu hụt (`tasks/task2612_3/research-gap.md` §2): *thiếu trong 1 paper* (do mục tiêu paper đó khác) != *thiếu trong toàn bộ literature đã rà* (phải search phản chứng mới được kết luận). |
| **Gạch 4:** Mẫu câu viết `research gap` + ví dụ `EX` | **Cấu trúc chuẩn; ví dụ `EX` có lệch biến số quan trọng** | Đủ 4 thành phần cốt lõi: đã biết -> thiếu gì -> bằng chứng thiếu cụ thể -> hệ quả lên kết luận; có ý thức gọi là *gap ứng viên* cần đối chiếu thực tế. | Trong ví dụ `EX`, `TAO.md` viết *"khi số mẫu **test** của từng class nhỏ"*. Đây là một bài toán **khác** với `G1` trong `main.pdf` (`G1` xét số mẫu **validation** `m_val` nhỏ khi chọn model). Đáng chú ý, điểm *số mẫu `test` nhỏ làm `worst-class` mất ổn định* đã được bài **`PCC` (`P31-C1`, Octadion et al. 10/2026, Fig. 2 p. 8)** đo thực nghiệm rõ ràng (ngưỡng tối thiểu `~35` ảnh `test`/class để đo `worst-class coverage` đáng tin cậy). Chỉ lệch 1 từ (`test` vs `val`) sẽ dẫn sang hẳn một tập paper khác. |

### 1.2. Đánh giá 2 câu hỏi nghiên cứu ở phần `TOPIC` của `TAO.md`

Hai câu hỏi hiện ghi trong `TAO.md`:
- **RQ-TAO-1:** *"Có thể đơn giản hoá quy trình nhận diện ảnh có nhãn bằng cách lựa chọn và kết hợp các phương pháp hiện có trong khi vẫn duy trì hiệu năng nhận diện ở mức chấp nhận được hay không?"*
- **RQ-TAO-2:** *"Trong các phương pháp hiện có, phương pháp hoặc cách kết hợp nào cải thiện hiệu năng nhận diện ảnh có nhãn, đặc biệt trên các lớp khó nhận diện?"*

**Chẩn đoán theo thang phân tầng phạm vi (`tasks/task2612_2/cau-hoi-goc.md` Mục III, L0–L8):**

1. **Cả hai câu hỏi đều đang ở mức L3–L5 (`Image Classification` / `Feature & Pipeline`)**, trong khi một `research gap` chứng minh được phải thu hẹp về **mức L7–L8**.
2. **Các biến số đang để mở khiến việc tìm tài liệu trở nên mơ hồ:**
   - Trong **RQ-TAO-1**:
     - *"Đơn giản hoá quy trình"* đo bằng đơn vị nào: giảm dung lượng lưu trữ (`serialized bytes`), giảm độ trễ (`latency`), giảm số nhãn phải gán (`q`), hay bỏ `fine-tuning` để dùng `frozen backbone`?
     - *"Mức chấp nhận được"* là mức nào: mất tối đa `τ` điểm phần trăm (`pp`) `worst-class recall`, hay đạt ngưỡng `overall accuracy`?
     - *"Lựa chọn và kết hợp"* diễn ra ở stage nào: preprocessing, giảm chiều (`PCA`), chọn mẫu (`prototype selection`), chọn `backbone`, hay bộ phân loại?
   - Trong **RQ-TAO-2**:
     - *"Lớp khó nhận diện"* do nguyên nhân nào: lớp có ít mẫu huấn luyện (`long-tailed`), lớp bị nhiễu nền (`spurious correlation` / `worst-group`), lớp bị nhầm ngữ nghĩa chéo (`phone -> face` như `P06-C1`), hay lớp bị sụp dưới `distribution shift` (`ImageNet-Sketch`, `CIFAR-100-C`)?
     - *"Cải thiện hiệu năng"* đo bằng gì: `worst-class recall`, `worst-group accuracy (WGA)`, `worst-class conformal coverage`, hay `ECE`?
     - *"Phương pháp hiện có"* nằm trong phạm vi nào: `classical ML` (`k-NN`/SVM), `CNN`, `SSL` (`DINOv2`), hay `VLM` (`CLIP`/`SigLIP`)?
3. **Tính bác bỏ (`falsifiability`) chưa có:** Cả hai câu hiện có dạng hỏi mở (*"có thể... không?"*, *"phương pháp nào...?"*). Trong thực tế văn liệu 1957–2026, câu trả lời cho dạng hỏi rộng này gần như chắc chắn là *"Có, tùy điều kiện"* — vì đã có hàng trăm paper làm nén mô hình, ensemble, long-tail và hard-class learning. Một câu hỏi nghiên cứu mạnh phải đổi sang dạng: **dưới điều kiện X và ràng buộc Y, thay A bằng B có cải thiện đại lượng Z ít nhất `δ` so với baseline C hay không?**

---

## Phần 2. Toàn bộ các `Research Question` đã nghiên cứu trước đó trong repo và mức độ khác biệt

Trước ngày 27/12, repo không chỉ xoay quanh một câu hỏi nghiên cứu duy nhất. Lịch sử làm việc đi qua 3 mốc rõ rệt:
- **Mốc 24/12 (`D1–D2` + khởi đầu `D4`):** Khảo sát lịch sử cơ chế từ số hóa ảnh 1957 đến ImageNet 2009 (`P01`–`P08`), sau đó rà nhanh `G2` (`k-NN` vs `linear probe`) rồi chuyển sang `G1` (`worst-class recall` & `validation ties`).
- **Mốc 25/12 (`S21`–`S26`):** Kiểm toán sâu `G1`–`G5` (`Tier 1`), đồng thời mở rộng tìm kiếm sang biên 2025–2026 về `VLM` trong phạm vi phân loại ảnh (`Tier 2`: `G6`–`G8`).
- **Mốc 26/12 (`tasks/task2612*`) & 27/12 (`S27`–`S28`):** Rẽ thêm nhánh cục bộ `X1 × X2` về nén `k-NN` + xác minh chủ động (`Tier 3`: `XG01`–`XG05`), sau đó kiểm toán nốt `D3.1`–`D3.4` (`P40`–`P43`) và các bài phản chứng `G3`, `G4`, `G6`, `G7` (`P44`–`P54`).

### 2.1. Danh sách đầy đủ 6 cụm `Research Question` đã làm trước đó

#### Cụm 0 — Câu hỏi nền tảng lịch sử & cơ chế (`D1–D2`, `D3.1–D3.4`)
- **Câu hỏi thực sự đã làm:**
  1. Từ ảnh vật lý -> số hóa -> xử lý cục bộ -> học có nhãn -> CNN/ViT, nhãn (`label`) đi vào ở đâu và thông tin bị mất ở giai đoạn nào (`P01`–`P08`)?
  2. Vì sao thứ hạng mô hình đảo chiều khi thay cỡ mẫu (`D3.1`–`D3.2`, Bruna & Mallat `P40`), thay kiến trúc/độ sâu (`D3.3`, ResNet `P41`), thay `training recipe` (`D3.4a`, ConvNeXt `P42`), hoặc thay bộ đánh giá `k-NN` vs `linear probe` (`D3.4b`, DINOv2 `P43`)?
- **Khác gì với `TAO.md`:** Đây là **câu hỏi bối cảnh (`Context / Motivation`)**, không phải câu hỏi tạo ra `research gap` mới. Nó chỉ cung cấp luận điểm xuyên suốt: *chỉ số tổng hợp (`overall accuracy`) luôn che giấu thất bại cục bộ ở lớp yếu (`P06-C1`), chế độ dữ liệu nhỏ (`P02`, `P40`), hoặc ngưỡng từ chối (`P03-C3`)*.

#### Cụm 1 — `Tier 1 · G1`: Chọn `frozen backbone` theo `worst-class recall` và `validation ties`
- **Nguồn:** `gaps.md`, `gap-synthesis.md`, `research-pathways.md` (Pathway A), `research_gap_report_vi.tex` (Gap 1).
- **Câu hỏi nghiên cứu đã phát biểu:**
  > Trong chế độ khan hiếm ảnh `validation` theo lớp ($m_{\text{val}} \in \{2, 4, 8\}$) trên tập các `frozen pretrained vision backbones` chưa bão hòa, việc chọn mô hình theo `max worst-class recall` kèm phá hòa bằng `mean recall` (`Rule B`) mang lại mức cải thiện `test worst-class recall` (`pp`) bao nhiêu so với chọn theo `mean recall` (`Rule A`), phá hòa đều (`Rule C`), `continuous worst-class loss` (`Rule E`), và `LOO-CV`?
- **So với `TAO.md`:**
  - *Điểm giao:* Dùng chung tinh thần của **RQ-TAO-1** (không train end-to-end, dùng `frozen backbone` + linear head) và **RQ-TAO-2** (bảo vệ lớp yếu nhất `worst-class recall`).
  - *Điểm khác:* `G1` **không** đi tìm thuật toán hay tổ hợp model mới để tăng khả năng phân loại. `G1` đặt câu hỏi ở khâu **Model Selection**: khi dữ liệu `validation` ít, điểm `recall` rời rạc tạo ra rất nhiều mô hình đồng hạng (`12/24` nhóm trong VIBES có `tie`, biên độ `test accuracy` lên tới `5.22 pp`), nên liệu quy tắc chọn theo lớp yếu có thực sự hiệu quả hay chỉ bị chi phối bởi `tie-breaking`?
- **Trạng thái bằng chứng:** Ở mốc `S1`–`S27` (`P13`–`P20`, `P50 v1`, `S27-14`) chưa có trùng lặp trực tiếp; tuy nhiên **đợt phản biện `S30` (28–29/12, [FINAL.md](../FINAL.md)) đã thu hẹp `G1`** sau khi tìm thấy các tiền lệ từng phần (`P50 v2`, `P59`–`P67`) và hiệu ứng sụp $W=0$ (`99.9999%` ở 1.000 lớp `ImageNet-X` `P68-C1`). Hiện `G1` được **giữ ở `D4`** chờ kiểm tần suất $A \ne B$ tại $K \le 100$ và hoàn tất gói `L4` (`.tmb/DELEGATES.md` §3.1); kho `VIBES` (`6e350f0`) không lưu `per-image predictions` (`P15-C2`).

#### Cụm 2 — `Tier 2 · G6`: `Selective Abstention` & `Conformal Prediction` đuôi lớp cho `VLM` dưới `shift`
- **Nguồn:** `gap-synthesis.md` (Part B), `research-pathways.md` (Pathway B), `research_gap_report_vi.tex` (Gap 2).
- **Câu hỏi nghiên cứu đã phát biểu:**
  > Với `VLM` (`CLIP`, `OpenCLIP`, `SigLIP`) đóng băng hoặc thích nghi `few-shot` dưới `distribution shift` khi thiếu nhãn hiệu chuẩn đích ($m_{\text{cal}} \le 5$/class), liệu kết hợp `selective abstention` nhận thức hình học/mật độ với ngưỡng `conformal` đuôi lớp điều chuẩn theo `text embedding` có thể đồng thời nâng `worst-class accepted coverage`, giữ sàn chấp nhận từng lớp ($\ge 50\%$), và giới hạn chênh lệch `abstention` giữa các lớp/nhóm hay không?
- **So với `TAO.md`:**
  - *Điểm giao:* Bám sát tinh thần **RQ-TAO-2** ở khía cạnh bảo vệ lớp yếu/lớp khó (nơi `CLIP APS` đạt `0.00 worst-class coverage` trên ImageNet-Sketch `P27-C1` và chênh lệch `abstention` gấp `2.5–5.5×` trên Waterbirds `P28-C1`).
  - *Điểm khác:* Thay đổi hẳn **stage và dạng đầu ra**: không ép mô hình luôn dự đoán 1 nhãn và đo `accuracy`, mà chuyển sang bài toán **an toàn quyết định (`uncertainty / reject option / prediction set`)** dưới `distribution shift` trên `VLM` hiện đại. Đòi hỏi biểu quyết mở rộng phạm vi (`PLAN.md` §7).
- **Trạng thái bằng chứng:** Đã kiểm toán toàn văn 4 bài gần nhất (`Conf-OT` `P29`, `CALCoDe` `P30`, `PCC` `P31`, `SCRC` `P44`, `Kandinsky CP` `P45`; truy vấn arXiv `S28-3` chỉ có 2 bài). Sẵn sàng nhất ở Tier 2 nhưng cần `PLAN.md` §7 + `second reader`.

#### Cụm 3 — `Tier 2 · G7`: Cổng `Gating` không nhãn `Adapt-vs-Keep-vs-Reset` trong `VLM-TTA`
- **Nguồn:** `gap-synthesis.md` (Part B), `research-pathways.md` (Pathway C), `research_gap_report_vi.tex` (Gap 3).
- **Câu hỏi nghiên cứu đã phát biểu:**
  > Trên luồng ảnh không nhãn hỗn hợp (ảnh fine-grained sạch + nhiễu xử lý ảnh `CIFAR-100-C` + luồng tương quan thời gian Dirichlet) của cả `CLIP` và `SigLIP`, liệu một cổng `gating` không nhãn gọn nhẹ quyết định `Adapt vs Keep Zero-Shot vs Reset` có thể ngăn bùng nổ `ECE` (`+5.46` đến `+46.88 pp`) và sụp đổ `worst-class / bottom-5% recall` hay không?
- **So với `TAO.md`:**
  - *Điểm giao:* Có liên hệ gián tiếp với **RQ-TAO-1** (chỉ bật thích nghi khi cần, giữ `zero-shot` khi đủ tốt) và **RQ-TAO-2** (chống sụp lớp yếu).
  - *Điểm khác:* Đây là bài toán **thích nghi lúc suy luận trên luồng dữ liệu không nhãn (`Online Test-Time Adaptation`)** và tập trung vào rào chắn hiệu chuẩn xác suất (`ECE`) + `SigLIP`, khác hẳn bài toán thiết kế/kết hợp quy trình phân loại ảnh có nhãn tĩnh trong `TAO.md`.
- **Trạng thái bằng chứng:** Sau `S28` đã gỡ chặn hoàn toàn sau khi kiểm toàn văn `CLIPTTA` (`P46`), `TTABC` (`P47`), ICLR 2026 `L-TTA` (`P53`), và `arXiv:2612.32927` (`P54`) — tất cả đều có 0 kiểm tra `ECE` / `worst-class` / `Adapt-vs-Keep-vs-Reset` cho cả `CLIP` & `SigLIP`. Cần `PLAN.md` §7 + `second reader`.

#### Cụm 4 — `Tier 3 · XG01–XG05` (Nhánh `X1 × X2`): Nén `k-NN` (`PCA + Prototype Selection`) & Xác minh chủ động
- **Nguồn:** `tasks/task2612/review.md`, `tasks/task2612_2/cau-hoi-goc.md`, `tasks/task2612_3/research-gap.md`, `research-pathways.md` (Pathway D).
- **5 câu hỏi nghiên cứu đã phát biểu:**
  - **XG01 (Chính):** Giữ cùng ngân sách mở nhãn `q` và trần bộ nhớ `B`, mở rộng không gian tìm cấu hình `k-NN` từ chỉ giảm chiều (`dim`: PCA) sang giảm đồng thời chiều và mẫu (`joint`: PCA + prototype selection) có làm tăng xác suất chọn được mô hình vừa `B` và mất recall tối đa theo lớp $D(f) \le \tau$ trên lô mới không ($\Delta S = \Delta A - \Delta M$)?
  - **XG02:** Mức bảo toàn hàng xóm (`neighbor overlap`) kết hợp `vote margin` có dự báo được ảnh đổi quyết định (`correct -> wrong`) tốt hơn `margin` đơn thuần không?
  - **XG03:** Thứ tự thực hiện `PCA` và `prototype selection` tác động đến kết quả qua đổi tập ID hay qua `refit` cơ sở PCA?
  - **XG04:** Phân bổ quota prototype thích ứng theo lớp ở cùng số byte có cải thiện `worst-class recall` không?
  - **XG05:** Khi tính đủ chi phí chọn + xác minh + vòng cập nhật, cần bao nhiêu lượt inference mới hòa vốn chi phí nén?
- **So với `TAO.md`:**
  - *Điểm giao:* **Khớp gần nhất với toàn bộ tinh thần `TAO.md`**, đặc biệt là **RQ-TAO-1** (đơn giản hóa/nén quy trình nhận diện bằng kết hợp phương pháp hiện có `PCA + prototype selection` trong khi duy trì mức mất recall chấp nhận được $\le \tau$) và **RQ-TAO-2** (ở `XG04` về lớp yếu và ràng buộc $D(f) \le \tau$).
  - *Điểm khác:* `XG01` đã thu hẹp sâu vào một cặp kỹ thuật rất cụ thể (**nén `k-NN` + `active verification` dưới ngân sách nhãn `q`**), không còn là câu hỏi tổng quát cho mọi pipeline ảnh.
- **Trạng thái bằng chứng:** Các ý rộng đã có tiền lệ (`LDPP` `E01`, `ProtoNN` `E02`, `Active Testing` `E05`, `CODA` `E06`, `Pareto Testing` `E07`, `GuideBO` `E08`, `Kuboyama 2026` `E09`). Nhánh hẹp `XG01` đang bị chặn bởi 3 việc: (1) thiếu file dữ liệu `runs.csv` & `X1_X2.html` trong repo, (2) chưa đọc được bài ICLR 2027 `Certified Stopping` (`O2`, bị chặn OpenReview), (3) 25+3 dòng bằng chứng chưa đưa vào `notes/evidence.csv` chung.

#### Cụm 5 — Các nhánh đã khảo sát nhưng bị LOẠI / HOÃN (`G2`, `G3`, `G4`, `G5`, `G8`, `H1`, `H2`)
- **`G4` (Data curation vs backbone selection cho `worst-group accuracy`):** Nhánh ở quy mô pretraining đã được Sarridis et al. (ACM MM 2026, `P21-C1`) giải quyết trực tiếp trên 194 VLM (`+24.6 pp` curation vs `rho=+0.05` scale); nhánh pruning downstream đã có ICLR 2025 (`P48-C1`) và `RCAP` (`P49-C1`). -> *Trùng trực tiếp một cách hiểu của `RQ-TAO-2`.*
- **`G5` (Kết hợp `DINOv2 + CLIP` cho `OOD` và `worst-group`):** Hai bài NeurIPS 2026 là `CDIM` (`P25-C1`) và $A^2$ (`P26-C1`) đã trực tiếp kết hợp `DINOv2 + CLIP`. -> *Cảnh báo trực tiếp nếu hiểu `RQ-TAO-2` là ghép 2 backbone mạnh để cải thiện lớp khó.*
- **`G2` (`k-NN` vs `linear probe` chọn backbone):** Trùng nhiều với Renggli 2022 (`P11-C1`) và VIBES (`P09-C1`).
- **`G3` (`Calibration` trên LAION-C):** Đã được phủ rộng bởi 2 benchmark TMLR 2025 (`P51-C1`, `P52-C1`) và `CDIM` (`P25-C1`).
- **`G8` (Méo thứ hạng `single-label` vs `multi-label`):** Đã có `PatchML` (`P36-C1`) và `ReGT` (`P37-C1`, nhãn chưa công khai).
- **`H1`, `H2` (Hạt giống lịch sử từ `P02`, `P03`):** Chưa rà D4 riêng (`H2` đã tiến hóa thành `G6`).

---

### 2.2. Bảng đối chiếu tổng thể: `TAO.md` vs các cụm `RQ` đã nghiên cứu

| Tiêu chí so sánh | `TAO.md` (RQ-1 & RQ-2 hiện tại) | Cụm 1: `G1` (Tier 1) | Cụm 2: `G6` (Tier 2) | Cụm 3: `G7` (Tier 2) | Cụm 4: `XG01–XG05` (Tier 3) | Cụm 5: `G4` / `G5` (Đã loại/thu hẹp) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Stage của pipeline** | Toàn pipeline (chưa khóa stage) | Chọn `frozen backbone` (`Model Selection`) | Ra quyết định từ chối & `Conformal` (`Post-hoc Safety`) | Thích nghi online không nhãn (`Inference TTA`) | Nén bộ nhớ `k-NN` & xác minh cấu hình (`Compression`) | Data curation / Fusion biểu diễn (`Representation`) |
| **Trọng tâm câu hỏi** | Đơn giản hóa pipeline (RQ-1) hoặc ghép phương pháp cứu lớp khó (RQ-2) | Quy tắc chọn theo `worst-class` có thắng `mean` & `tie-breaking` khi thiếu `m_val`? | Kiểm soát đồng thời `abstention disparity` & `worst-class coverage` khi thiếu `m_cal`? | Cổng `Adapt/Keep/Reset` có chặn bùng nổ `ECE` & sụp lớp yếu trên `CLIP`/`SigLIP`? | Mở rộng `dim -> joint` có tăng tỷ lệ chọn trúng dưới `(B, q, τ)` không? | Lọc dữ liệu vs chọn backbone (`G4`), ghép `DINOv2+CLIP` (`G5`) |
| **Độ khớp với `RQ-TAO-1`** | Gốc | **Trung bình** (dùng `frozen backbone` nhẹ) | Thấp | Thấp–Trung bình (tránh chạy TTA vô ích) | **Cao nhất** (nén quy trình, giữ recall $\ge$ ngưỡng) | Thấp |
| **Độ khớp với `RQ-TAO-2`** | Gốc | **Cao** (bảo vệ lớp yếu nhất lúc chọn model) | **Cao** (bảo vệ lớp đuôi dưới shift) | **Trung bình–Cao** (chặn sụp lớp yếu & `ECE`) | Trung bình (`XG04` + ràng buộc $D(f) \le \tau$) | **Rất cao — nhưng đã bị phủ dày** |
| **Độ hẹp (L0–L8)** | L3–L5 (còn rộng) | L7–L8 (rõ, bác bỏ được) | L7–L8 (rõ, bác bỏ được) | L7–L8 (rõ, bác bỏ được) | L7–L8 (rõ, nhưng thiếu data gốc) | Đã bị thu hẹp/loại bởi 2025–2026 |
| **Rủi ro trùng tiền lệ** | Rất cao nếu giữ nguyên dạng rộng | Thấp (`0` overlap `S1`–`S27`) | Thấp (đã kiểm `SCRC`, `Kandinsky`, `CALCoDe`, `PCC`) | Thấp (đã kiểm `CLIPTTA`, `TTABC`, `L-TTA`, `2612.32927`) | Trung bình–Cao (chờ đọc `O2` Certified Stopping) | **Rất cao** (`P21`, `P25`, `P26`, `P48`, `P49`) |
| **Điểm nghẽn hiện tại** | Chưa chốt biến số & ràng buộc | Cần tạo bảng `per-image predictions` + chốt `δ` | Cần duyệt `PLAN.md` §7 + `second reader` | Cần duyệt `PLAN.md` §7 + `second reader` | Thiếu `runs.csv`, chờ đọc `O2`, chưa vào `evidence.csv` | Không khuyến nghị làm hướng chính |

---

## Phần 3. Phương thức tìm kiếm tài liệu bài bản (khắc phục hoàn toàn tình trạng mơ hồ)

Để không bao giờ rơi lại vào cảnh đọc nhiều paper mà vẫn không biết mình đang tìm gì, hãy áp dụng đúng quy trình **4 bước + 5 tầng truy vấn** được đúc kết từ chính phương pháp luận trong `PLAN.md` §2/§5, `tasks/task2612_3/nguon-phuong-phap.md`, và kinh nghiệm thực chạy `OR1`–`S28` + `task2612/search.md`.

### Bước 0: Khóa khung `PICOS` trước khi mở công cụ tìm kiếm

Không gõ từ khóa khi mới chỉ có câu hỏi mức L3–L5. Trước mỗi đợt search, viết ra đúng 5 dòng sau (áp dụng khung PICOS của Robinson et al. 2011 cho CS):

1. **P (`Population / Task & Data`):** Dữ liệu ảnh gì? (`static single-label image`, `closed-vocabulary`, có `distribution shift` hay `imbalance` không, bao nhiêu lớp $K$?)
2. **I (`Intervention / Method`):** Cơ chế hoặc phép thay đổi cụ thể nằm ở **đúng 1 stage** nào? (ví dụ: `worst-class recall selection`, `PCA + prototype selection`, `conformal + abstention`, `unlabeled TTA gating`).
3. **C (`Comparator / Baseline`):** So với phương án đơn giản hoặc tiền lệ gần nhất nào?
4. **O (`Outcome / Metric + Unit`):** Đo đúng đại lượng nào thay đổi quyết định? (`worst-class recall` tính bằng `pp`, `ECE` tính bằng `pp`, `serialized bytes`, `unique labels q`).
5. **S (`Setting / Constraint`):** Điều kiện ràng buộc nào làm bài toán khó? (`m_val <= 8`, `m_cal <= 5`, `byte cap B`, `unlabeled stream`, `1 consumer GPU`).

**Ví dụ chuyển hóa trực tiếp 2 câu trong `TAO.md` qua khung PICOS:**
- Nếu giữ tinh thần **RQ-TAO-1** (đơn giản hóa quy trình) -> phải chọn rõ 1 trong 2 bản hẹp:
  - *Bản 1A (nối sang `G1`):* Trên bài toán phân loại ảnh đa lớp không bão hòa (`P`), thay vì fine-tune hoặc chỉ chọn bằng `mean recall` (`C`), chọn 1 `frozen backbone` bằng `worst-class recall` + `tie-breaking` (`I`) khi chỉ có $m_{\text{val}} \in \{2,4,8\}$ ảnh/lớp (`S`) có nâng `test worst-class recall` tối thiểu $\delta$ (`O`) không?
  - *Bản 1B (nối sang `XG01`):* Trên `k-NN` nén cho thiết bị giới hạn `B` bytes và ngân sách `q` nhãn (`P`, `S`), mở rộng lưới `dim -> joint` (`I` vs `C`) có tăng xác suất chọn được cấu hình vừa `B` và mất recall từng lớp $\le \tau$ trên lô độc lập (`O`) không?
- Nếu giữ tinh thần **RQ-TAO-2** (cải thiện lớp khó) -> phải chọn rõ 1 trong 2 bản hẹp (tránh vùng đã giải quyết `G4`/`G5`):
  - *Bản 2A (nối sang `G6`):* Trên `VLM` dưới `distribution shift` với $m_{\text{cal}} \le 5$ (`P`, `S`), kết hợp `selective abstention` + `conformal` đuôi lớp (`I`) so với `Split-CP`/`Conf-OT`/`SCRC`/`CALCoDe` (`C`) có nâng `worst-class accepted coverage` đồng thời giữ sàn chấp nhận từng lớp $\ge 50\%$ (`O`) không?
  - *Bản 2B (nối sang `G7`):* Trên luồng ảnh không nhãn hỗn hợp của `CLIP`/`SigLIP` (`P`, `S`), cổng `Adapt-vs-Keep-vs-Reset` (`I`) so với `Zero-Shot`/`CLIPTTA`/`L-TTA`/`LMR` (`C`) có chặn tăng `ECE` và sụp `worst-class / bottom-5% recall` (`O`) không?

### Bước 1: Chạy Phễu Tìm Kiếm 5 Tầng (Layered Search Funnel)

Mỗi tầng trả lời một câu hỏi khác nhau — không nhảy cóc từ Tầng 1 sang tuyên bố gap:

| Tầng | Mục tiêu | Cách tạo chuỗi truy vấn | Đầu ra cần thu |
| :--- | :--- | :--- | :--- |
| **Tầng 1 — Survey & Taxonomy** | Nắm bản đồ và **bộ từ khóa chuẩn + từ đồng nghĩa (`aliases`)** của cộng đồng | `[domain] + [stage] + (survey OR review OR benchmark)` | Danh sách 5–10 thuật ngữ chuẩn để không tìm thiếu do gọi sai tên. |
| **Tầng 2 — Cơ chế (`Mechanism`)** | Hiểu rõ mỗi thành phần tối ưu gì, giả định gì | `[method A] + [metric/property]` | Bảng giả định và điều kiện hoạt động của từng phương pháp. |
| **Tầng 3 — Tương tác / Kết hợp (`Interaction`)** | Tìm xem đã ai kết hợp đúng hai thành phần hay giải đúng ràng buộc đó chưa | `[method A] + [method B] + [constraint]` | Tập bài gần nhất (`closest prior work`). |
| **Tầng 4 — Phân tích thất bại (`Failure & Negative Results`)** | Tìm bằng chứng sự cố lặp lại (*khi nào phương pháp hiện có thất bại?*) | `(failure OR limitation OR "worst-class" OR collapse OR degrade OR "when does") + [method]` | Chứng minh vấn đề có thật và lặp lại (như `P06`, `P27`, `P28`, `P32`, `P47`). |
| **Tầng 5 — Phản chứng (`Falsification / Kill-Search`)** | **Cố tình bác bỏ tính mới của chính mình** bằng từ đồng nghĩa và tên gọi ở lĩnh vực lân cận | Kết hợp `2–4` cụm chính xác (`"..." AND "..."`) với thuật ngữ thay thế (vd: `minimax`, `tail class`, `abstention`, `risk control`, `certified stopping`) | Khẳng định ranh giới thực sự chưa có lời giải, hoặc dừng/thu hẹp sớm. |

### Bước 2: Snowballing 2 chiều (Wohlin 2014) từ 3–5 bài gần nhất

Khi đã có 3–5 bài gần nhất ở Tầng 3–5, dừng việc đoán từ khóa và lần theo mạng trích dẫn:
1. **Backward snowballing:** Mở mục `Related Work` và `References` của bài gần nhất để tìm bài nền tảng và các baseline họ đã so sánh (tránh bỏ sót tiền lệ cũ như `ProtoNN 2017`, `Yang 2023`, `Renggli 2022`).
2. **Forward snowballing:** Tra các bài xuất bản sau (đặc biệt **2025–2026**) trích dẫn bài gốc. Một hạn chế ghi trong paper 2023 có thể đã bị giải quyết hoàn toàn trong năm 2025–2026 (như `S24` lần xuôi từ `Yang 2023` đã tìm ra `MARLA` NeurIPS 2026 và `OOD-Chameleon` ICML 2025).

### Bước 3: Kênh tìm kiếm thực chiến & Bài học tránh lỗi từ `S1`–`S28` và `task2612`

| Kênh | Dùng vào việc gì tốt nhất | Quy tắc thực hành (rút từ lỗi thực tế trong repo) |
| :--- | :--- | :--- |
| **arXiv API** (`literature-search-arxiv`) | Chạy **Tầng 3–5 (Kill-Search)** và tải toàn văn PDF bản mới nhất 2025–2026 | **Không nhồi 8–10 từ khóa vào 1 query** — lịch sử `task2612/search.md` (`ax0`–`ax4`) cho thấy query dài trên arXiv trả `0 hits` giả. Luôn viết ngắn `2–4` cụm chính xác (vd: `all:"worst-class" AND all:"conformal" AND all:"CLIP"` trong `S28-3`). Luôn kiểm tra xem bài đã peer-review chưa. |
| **OpenAlex** (`literature-search-openalex`) | **Forward Snowballing (`cites:<work_id>`)**, lọc theo năm/venue, và tìm bản PDF Open Access hợp lệ | Mạnh nhất khi OpenReview bị chặn anti-bot: ở `S28-1`, OpenAlex tìm ra bản PDF chính thức ICLR 2026 của `L-TTA` (`W7236515345`). Tránh gọi dồn dập quá nhanh để không gặp `HTTP 429` (`S25`). |
| **Kỷ yếu chính thức (`PMLR`, `CVF`, `TMLR`, `ICLR`) & GitHub Code** | Xác minh `Version of Record` và kiểm cơ chế ẩn trong code | Nhiều chi tiết quyết định **không ghi trong PDF**: đọc `SubpopBench` `model_selection.py` (`P13-C2`) mới thấy cơ chế phá hòa ngầm `.argmax`, đọc `vibes-fsl` (`P15-C2`) mới biết kho bỏ toàn bộ `per-image predictions`. |
| **Google Scholar / OpenReview (trình duyệt thủ công)** | Kiểm chéo các bài vừa nộp (vd: ICLR 2027) hoặc bài chưa lập chỉ mục trên OpenAlex | Hay bị anti-bot với công cụ tự động; khi gặp cổng chặn, ghi vào sổ `Inaccessible Prior-Art` (như `O2`) và mở đọc thủ công — **không coi bài chưa đọc là bằng chứng khoảng trống**. |

### Bước 4: Bảng trích xuất chuẩn (nâng cấp từ gạch đầu dòng số 2 của `TAO.md`)

Thay vì ghi rời rạc số mẫu test và cảm nhận, dùng đúng 10 cột sau (đồng bộ với `notes/evidence.csv` và `.tmb/DELEGATES.md`):

| # | Cột cần ghi | Nội dung cụ thể phải điền |
| :-: | :--- | :--- |
| 1 | `ID & Source` | Tác giả, năm, venue (phân biệt `preprint` vs `peer-reviewed`), URL/arXiv ID. |
| 2 | `Location` | Đúng trang, bảng, hình hoặc file code đã đọc (`p. 7 Table 5`, không chỉ ghi tên bài). |
| 3 | `Task & Labels` | Bài toán đơn nhãn hay đa nhãn, số lớp $K$, loại `shift` hoặc `imbalance`. |
| 4 | `Sample Counts & Split` | Số mẫu mỗi class ở **`train` / `val` / `cal` / `test`**; có `source-aware split`, `writer-disjoint split`, `duplicate checks` không. |
| 5 | `Method vs Baseline` | Phương pháp chính và baseline; các yếu tố giữ cố định vs thay đổi (ngân sách nhãn, GPU, byte). |
| 6 | `Metric & Exact Result` | Ghi rõ `[Reported]` vs `[Recalculated]` và đơn vị (`pp`, `ECE`, `bytes`, `ms`). |
| 7 | `Per-Class / Failure Findings` | Lỗi trên lớp yếu nhất (`worst-class recall`, `WGA`, `abstention gap`, `collapse`), có ngược chiều với `overall accuracy` không. |
| 8 | `Whole-Word Audit` | Số lần xuất hiện trong toàn văn PDF của các từ khóa ranh giới (vd: `tie`, `worst-class`, `ECE`, `SigLIP`, `gating`). |
| 9 | `Author Limit vs Reader Critique` | Tách rõ giới hạn tác giả tự nhận và lỗ hổng người đọc phát hiện (rò rỉ `test`, thiếu kiểm định bất định, `n_test` quá nhỏ). |
| 10 | `Gap Verdict` | Đánh dấu với câu hỏi đang xét: `Solved` / `Partly Solved` / `Conflicting` / `Adjacent (0 overlap)` + lý do 1 câu. |

### 3.5. Bộ query mẫu sẵn sàng chạy lại để tự kiểm chứng theo từng hướng

Nếu muốn tự chạy kiểm chứng lại thay vì tin hoàn toàn vào log cũ:

- **Hướng A — Nếu chốt `G1` (`Model Selection`, `m_val` nhỏ, `worst-class`):**
  - arXiv: `all:"worst-class" AND all:"model selection" AND all:"tie"`
  - arXiv: `all:"worst-class" AND all:"backbone selection"`
  - arXiv: `all:"few-shot" AND all:"model selection" AND all:"validation"`
  - OpenAlex forward snowball từ: `Yang et al. 2023` (`W4321855250`), `Shimabucoro TMLR 2024` (`W7115433132`), `VIBES 2025` (`W4403444354`).
- **Hướng B — Nếu chốt `G6` (`VLM`, `Selective Abstention` + `Conformal` lớp đuôi):**
  - arXiv: `all:"worst-class" AND all:"conformal" AND all:"CLIP"`
  - arXiv: `all:"selective" AND all:"conformal" AND all:"distribution shift" AND all:"class-conditional"`
  - arXiv: `all:"abstention" AND all:"disparity" AND (all:"CLIP" OR all:"SigLIP")`
  - OpenAlex forward snowball từ: `Conf-OT` (`2505.24693`), `Sharma & Dutta` (`2608.19376`), `CALCoDe` (`2607.28696`).
- **Hướng C — Nếu chốt `G7` (`VLM-TTA`, `Gating`, `ECE` & `worst-class`):**
  - arXiv: `all:"test-time adaptation" AND all:"SigLIP" AND all:"calibration"`
  - arXiv: `all:"test-time adaptation" AND all:"CLIP" AND all:"gating"`
  - arXiv: `all:"test-time adaptation" AND all:"worst-class" AND all:"vision-language"`
  - OpenAlex forward snowball từ: `TTA-VLM` (`2506.24000`), `CLIPTTA` (`2507.14312`), `L-TTA` (`W7236515345`).
- **Hướng D — Nếu chốt `XG01` (nén `k-NN` `PCA + prototype` + `active verification`):**
  - arXiv: `all:"active model selection" AND all:"recall"`
  - arXiv: `all:"prototype selection" AND all:"dimensionality reduction" AND all:"nearest neighbor"`
  - Thủ công trên OpenReview: tải và kiểm toàn văn `O2` (*Certified Stopping for Active Model Selection*, `openreview.net/forum?id=n7HVyAoPNh`).

---

## Phần 4. Bước hành động khuyến nghị để chốt hướng dứt điểm

Repo hiện đã có sẵn **65 dòng bằng chứng sơ cấp (`P01`–`P54`)** và **25+3 dòng nhánh cục bộ (`E01`–`E25`, `N01`–`N03`)** — không cần bỏ đi làm lại từ con số 0. Việc quan trọng nhất lúc này là **chọn duy nhất 1 `Falsifiable RQ`** bằng 3 câu hỏi lọc sau:

1. **Có muốn đi đúng phạm vi đã duyệt trong `.tmb/PLAN.md` (không cần mở rộng §7), tốn ít GPU nhất (~2 giờ cache đặc trưng rồi chạy CPU) và giữ đúng bài toán chọn phương pháp hiện có bảo vệ lớp yếu?**
   - -> **Chọn `G1`** (viết lại `TAO.md` khóa theo `m_val`, tách rõ với `n_test` của `PCC`).
2. **Có 1 consumer GPU, muốn nhắm trần hội nghị/tạp chí quốc tế cao hơn và sẵn sàng chốt mở rộng §7 sang `VLM`?**
   - -> Ưu tiên **an toàn quyết định / `abstention` + `conformal`** cho lớp khó -> **Chọn `G6`**.
   - -> Ưu tiên **xử lý nhiễu ảnh & luồng không nhãn online** cho `CLIP`/`SigLIP` -> **Chọn `G7`** (đã gỡ chặn `L-TTA` sau `S28`).
3. **Có thực sự muốn theo đúng `RQ-TAO-1` theo nghĩa nén `k-NN` (`PCA + prototype selection`) từ nhánh `X1 × X2` ngày 26/12?**
   - -> **Chọn `XG01` (+ `XG03`/`XG02`)**, nhưng bắt buộc làm 3 việc không-GPU trước: (a) khôi phục `runs.csv` và `X1_X2.html` (hoặc tuyên bố xây mới từ đầu), (b) tự tải và đọc bài `O2` (`Certified Stopping`), (c) chốt biên giới `byte cap B` thực tế và đưa các dòng đã kiểm vào `notes/evidence.csv`.

Sau khi chốt xong **1 hướng duy nhất**, mới quay lại cập nhật lại `TAO.md` thành 1 `Falsifiable RQ` duy nhất, lập bảng trích xuất đúng 10 cột cho nhóm paper của hướng đó, phân công `second reader` trên `.tmb/DELEGATES.md`, rồi mới mở `D5` (`proposal.md`).
