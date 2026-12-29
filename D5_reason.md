# D5 Selection Rationale: Khuyến nghị 1 hướng nghiên cứu cho Phase D5, Kiểm toán đầy đủ `G1`–`G9` (gồm nhánh `LipCache`) và Đối chiếu 2 câu hỏi gốc

> **Cập nhật quyền sở hữu sau lượt phản biện `S30` (28/12/2026):** Tài liệu này lưu giữ luận giải gốc mốc `S29` (27/12/2026), thiết kế `Rule E` và bảng ánh xạ 1-đối-1 hai câu hỏi [latex/TAO.md](latex/TAO.md). Về **phán quyết cổng `D4.5` hiện hành**, **[FINAL.md](FINAL.md)** là tài liệu bàn giao chủ quản (*giữ `G1` làm ưu tiên #1 ở `D4`, chưa chuyển thẳng sang `D5` trước khi kiểm tra cơ hội đổi quyết định `A != B` gần thiết lập $K \le 100$ và hoàn tất `L4` `second reader`* sau khi bổ sung `P50 v2`, cột `balanced accuracy` của `P13`, `Zhang 2611.11525`, `Marchenko 2611.40858` và phép tính `ImageNet-X` `P68-C1`).

**Ngày lập:** 27/12/2026 *(Đồng bộ đính chính `P13-C1` & `P50-C1 v2` ngày 28/12/2026)*  
**Trạng thái quản trị:** Tài liệu khuyến nghị quyết định tiền-`D5` (**chưa vượt cổng `D4.5`, chưa có `second reader` người thật xác nhận, và `0` thí nghiệm GPU/CPU đã chạy**).  
**Nguồn bằng chứng đối chiếu:** [notes/evidence.csv](notes/evidence.csv) (**81 dòng xác thực** `P01-C1`–`P70-C1`), [logs/source-search-history.md](logs/source-search-history.md) (`OR1`–`S30`), [FINAL.md](FINAL.md), [.tmb/PLAN.md](.tmb/PLAN.md), [topics/03_model_selection_and_research_gaps/research-pathways.md](topics/03_model_selection_and_research_gaps/research-pathways.md), [topics/03_model_selection_and_research_gaps/gap-synthesis.md](topics/03_model_selection_and_research_gaps/gap-synthesis.md), [latex/main_vi.pdf](latex/main_vi.pdf), [latex/TAO.md](latex/TAO.md), và nhánh cục bộ `tasks/task2612*` (`E01`–`E25`, `N01`–`N03`).

---

## Tóm tắt quyết định nhanh

1. **Về thắc mắc "`G1` đến `G6` thấy đang bị thiếu":** Không có mã nào bị mất hay quên định nghĩa. Toàn bộ 9 mã **`G1`–`G9`** (cộng `H1`, `H2` và `XG01`–`XG05`, tổng 16 ứng viên) đều đã được sàng lọc. Các mã **`G2`, `G3`, `G4`, `G5` và `G8`** không lên Chương 5 của `main` vì các lượt kiểm toán `S1`–`S27` đã chứng minh chúng **trùng tiền lệ, bị giải quyết hoặc quá đông đúc** trong năm 2025–2026. Mục 1 dưới đây (và Bảng 6.2 trong `main_vi.pdf`/`main.pdf`) liệt kê tuần tự đủ cả 16 mã.
2. **Đánh giá nhanh hướng mới bổ sung (`G9` · Tầng 2 Sơ bộ sau `S29` — Tái sử dụng đặc trưng CNN nhỏ kiểu `LipCache`):** **CÓ LÀM ĐƯỢC về mặt kỹ thuật**, và phần lõi (CNN 1-Lipschitz nhỏ trích đặc trưng để tái sử dụng nhãn cache thay vì chạy lại `MainNet`) đã được `LipCache` (`arXiv:2608.13144v1`, `P55-C1`, 08/2026) chứng minh trên tác vụ 10 lớp sạch (`1.31–1.65x` speedup). Tuy nhiên, `LipCache` lộ 4 giới hạn nặng: chỉ bảo chứng nhất quán nội bộ của `GuardNet` (không bảo chứng đúng với `MainNet`/nhãn thật — Remark 5.2), tụt mạnh hit rate khi tăng số lớp (`47.2% -> 0.04%` ở 50 lớp với CE; `12.4%` với enhanced recipe), `0` đánh giá `worst-class`/`ECE`, và sụp dưới crop/scale/corruption (`P55-C1`, `P56-C1`). Vì vậy `G9` đã được bổ sung làm **Hướng E (Tier 2 Sơ bộ)**, nhắm vào khoảng trống hẹp **bảo vệ `worst-class` + lọc đồng thuận `GuardNet–MainNet` dưới shift & $K=50$–$100$** (xem chi tiết Mục 2.4).
3. **Hướng D5 khuyến nghị số 1 (giữ nguyên):** **Chọn Hướng A (`G1` · Tier 1 In-Scope #1)** — *Lựa chọn `frozen pretrained vision backbone` tối ưu lớp yếu nhất (`worst-class recall`) trong chế độ thiếu nhãn validation ($m_{\text{val}} \in \{2,4,8\}$), đối chiếu quy tắc rời rạc (`Rule B`) với phương pháp loss liên tục theo lớp yếu nhất (`Rule E`) và `LOO-CV`*.
4. **Phương án thay thế có điều kiện:** Nếu giảng viên yêu cầu trần hội nghị quốc tế cao hơn (CVPR/ICCV/NeurIPS/ICLR/TMLR), phê duyệt mở rộng phạm vi theo `.tmb/PLAN.md` §7 và nhóm có 1 consumer GPU xuyên suốt -> chuyển sang **Hướng B (`G6` · Tier 2 #1)** (*Selective Abstention + Conformal Safety đuôi lớp trên VLM dưới shift*), hoặc **Hướng E (`G9` · Tier 2 Sơ bộ)** nếu ưu tiên tăng tốc suy luận edge kiểu `LipCache` sau khi hoàn tất kiểm toán `Semantic Memory` (MM'21) / `RetrievalGuard` (ICML'22).
5. **Trả lời câu hỏi về 2 câu gốc trong `TAO.md`:** **CÓ thể follow đồng thời cả hai câu hỏi gốc đó ngay trong hướng `G1`** (hoặc theo nhánh tăng tốc suy luận ở `G9`), với điều kiện bắt buộc là thu hẹp các cụm từ rộng (`đơn giản hóa`, `mức chấp nhận được`, `lớp khó`, `phương pháp hiện có`) sang đúng biến kiểm thử định lượng ở Mục 6.

---

## 1. Giải đáp chi tiết: Vì sao thấy "thiếu" `G2`–`G5` (và `G8`) giữa `G1` và `G9`?

Trong Chương 5 của [latex/main_vi.pdf](latex/main_vi.pdf) và [latex/main.pdf](latex/main.pdf), chỉ **5 hướng còn mở (`Active Contenders`: `G1`, `G6`, `G7`, `G9`, `XG01`)** được trình bày thành 5 mục lớn. Năm mã còn lại trong chuỗi `G1`–`G9` (`G2`, `G3`, `G4`, `G5`, `G8`) đã bị loại, thu hẹp hoặc tạm hoãn sau kiểm toán tiền lệ `S1`–`S29` (bản gốc chi tiết của từng `Decision Card` nằm tại [gap-synthesis.md](topics/03_model_selection_and_research_gaps/gap-synthesis.md)).

### Bảng kiểm kê tuần tự đầy đủ cả 16 mã ứng viên (`G1`–`G9`, `H1`–`H2`, `XG01`–`XG05`)

| Mã | Tầng quản trị | Chủ đề nghiên cứu của mã | Trạng thái sau `S29` | Vì sao giữ lại hoặc vì sao không lên Chương 5? (Bằng chứng sơ cấp) |
| :--- | :--- | :--- | :--- | :--- |
| **G1** | Tier 1 (Trong phạm vi) | Chọn `frozen backbone` theo `worst-class recall` & `validation ties` ($m_{\text{val}} \in \{2,4,8\}$) | **Mở · Hướng A (Giữ ở D4 #1 theo `FINAL.md`)** | Tiền lệ từng phần đã kiểm toán ở `S30` (`P13` balanced acc `+0.9/+1.0 pp`, `P50 v2`, `P59`–`P67`) + kiểm `ImageNet-X` (`P68-C1`: `99.9999%` `W=0` ở `m=4` trên 1.000 lớp); giữ ở `D4` chờ kiểm `A != B` tại $K \le 100$ & `L4`. |
| **G2** | Tier 1 (Trong phạm vi) | So sánh bộ chọn `k-NN` vs `linear probe` (`regret`) | **Tạm hoãn (Loại)** | Trùng tiền lệ nặng với **Renggli et al. 2022 (`P11-C1`)** (đã đo regret `k-NN` vs `linear` trên 19 tác vụ VTAB) và **VIBES (`P09-C1`)**; động cơ DINOv2 Table 1 (`P43-C1`) đổi nhiều yếu tố cùng lúc. |
| **G3** | Tier 1 (Trong phạm vi) | `Calibration` (`ECE`) dưới nhiễu `OOD` trên `LAION-C` | **Tạm hoãn (Loại)** | Đã bị phủ rộng bởi hai benchmark **TMLR 2025** lớn: **Naganuma et al. (`P51-C1`, >120k GPU giờ, 100 model)** và **Roschewitz et al. (`P52-C1`, 8 shift thực gồm DINOv2/CLIP/SigLIP)** cộng **CDIM (`P25-C1`)**. Chỉ thay bộ ảnh sang `LAION-C` vi phạm quy tắc chống benchmark-swap (`PLAN.md` §5 D4.5). |
| **G4** | Tier 1 (Trong phạm vi) | `Data curation` vs chọn `backbone` cho `worst-group accuracy (WGA)` | **Thu hẹp (Dự phòng T1 #2)** | Nhánh quy mô pretraining đã bị **Sarridis et al. (ACM MM 2026, `P21-C1`, 194 VLM)** giải trực tiếp (`DFNDR-2B` `+24.6 pp` vs tăng tham số `rho=+0.05`). Nhánh pruning downstream bị thu hẹp mạnh bởi **ICLR 2025 (`P48-C1`)**, **RCAP (`P49-C1`)**, và **Deng Oct 2026 (`P50-C1`)**. Ngoài ra rất khó quy đổi công bằng giữa giờ công lọc dữ liệu và chi phí compute. |
| **G5** | Tier 1 (Trong phạm vi) | Kết hợp đặc trưng `DINOv2 + CLIP` cho `OOD corruptions` & `WGA` | **Thu hẹp / Loại (Đông đúc)** | Bị phủ trực tiếp bởi hai bài **NeurIPS 2026**: **CDIM (`P25-C1`)** ghép `DINOv2+CLIP` cho ImageNet-C/CIFAR-C + `ECE`, và **$A^2$ (`P26-C1`)** ghép SSL nhỏ + OpenCLIP/ViT cho 5 benchmark `WGA`. |
| **G6** | Tier 2 (Mở rộng §7) | `Selective abstention` + `class-tail conformal safety` cho `VLM` dưới `shift` ($m_{\text{cal}} \le 5$) | **Mở · Hướng B (Thay thế Tier 2 #1)** | Đã kiểm toàn văn 4 bài gần nhất: `SCRC` (`P44-C1`), `Kandinsky CP` (`P45-C1`), `CALCoDe` (`P30-C1`), `PCC` (`P31-C1`); truy vấn arXiv `S28-3` chỉ có 2 bài. Cần phê duyệt mở rộng §7. |
| **G7** | Tier 2 (Mở rộng §7) | Cổng `gating` không nhãn `Adapt-vs-Keep-vs-Reset` bảo vệ `ECE` & `worst-class` trong `VLM-TTA` | **Mở · Hướng C (Thu hẹp sau L1/L2)** | `P54-C1` (`2612.32927`) **có** thử `C100-C` (Contrast sev.5), báo `MRec`/`MinR` (30% lớp hiếm) & *rate gating* EMA; tuy vậy `P46`, `P47`, `P53`, `P54` vẫn có `0` `ECE`, single `worst-class`, hay cổng mô hình `Adapt-vs-Keep-vs-Reset` (`L1+L2+L3`, single-reviewer; xem [verification-audit.md](notes/verification-audit.md)). Cần duyệt §7 & `L4`. |
| **G8** | Tier 2 (Mở rộng §7) | Méo thứ hạng `single-label` vs `multi-label` trên ImageNet | **Thu hẹp / Tạm hoãn** | Câu chuyện chính đã bị phủ dày bởi **PatchML (`P36-C1`, 315 DNNs, dịch hạng tới `+71`)** và **ReGT (`P37-C1`, 31.250 ảnh gán lại, nhãn chưa công khai)**; trần tính mới phương pháp thấp hơn `G6`/`G7`. |
| **G9** | Tier 2 (Mở rộng §7 · Sơ bộ `S29`) | Tái sử dụng đặc trưng & bộ đệm có chứng nhận từ `CNN` nhỏ (`LipCache`-style) bảo vệ lớp yếu dưới shift | **Mở · Hướng E (Tier 2 Sơ bộ)** | Phần cơ bản 10 lớp sạch đã bị **`LipCache` (`P55-C1`, 08/2026)** làm xong; nhưng Remark 5.2 chỉ chứng nhận nội bộ `GuardNet`, tụt hit mạnh tại 50 lớp (`12.4%`), `0` `worst-class`/`ECE`, và sụp dưới shift (`P55`–`P58`, `S29-6`: 0 hits). Cần duyệt §7 + kiểm `Semantic Memory`/`RetrievalGuard` + 2nd reader. |
| **H1, H2** | Tier 1 (Lịch sử D2) | Hạt giống lịch sử từ `P02` (writer spread) và `P03` (crop rejection) | **Tạm hoãn** | Chưa chạy lượt rà D4 riêng; riêng `H2` đã tiến hóa trực tiếp thành bài toán hiện đại `G6`. |
| **XG01** | Tier 3 (Cục bộ 26/12) | Mở rộng lưới nén `k-NN` `dim -> joint` dưới trần byte $B$ & ngân sách nhãn $q$ ($\Delta S = \Delta A - \Delta M$) | **Ngoài sổ · Hướng D (Tạm hoãn)** | Bị chặn bởi 4 rào cản: (1) bài ICLR 2027 *Certified Stopping* (`O2`) chưa đọc được do cổng OpenReview, (2) thiếu `runs.csv`/`X1_X2.html` trong repo, (3) 25+3 dòng `E01`–`E25`/`N01`–`N03` chưa vào `notes/evidence.csv`, (4) chưa khóa biên giới byte $B$ thực tế. |
| **XG02, XG03** | Tier 3 (Cục bộ 26/12) | Bảo toàn hàng xóm vs `vote margin` (`XG02`); thứ tự `PCA` vs `prototype` (`XG03`) | **Chẩn đoán phụ trợ** | Chỉ giữ làm mô-đun giải thích cơ chế bên trong Hướng D (`E11`–`E16`). |
| **XG04, XG05** | Tier 3 (Cục bộ 26/12) | Phân bổ quota lớp yếu (`XG04`); hòa vốn chi phí vòng đời (`XG05`) | **Hoãn / Tiêu chí đánh giá** | `XG04` cần lớp yếu lặp lại (`NUCS`/`REDUCR`); `XG05` giữ làm lăng kính đánh giá triển khai (`E23`–`E25`). |

---

## 2. Khuyến nghị chọn 1 hướng cho Phase D5 và Lý do lựa chọn

### 2.1. Quyết định khuyến nghị: **Chọn Hướng A (`G1` · Tier 1 In-Scope #1)**

**Lựa chọn số 1 cho D5:** **Hướng A (`G1`)** — Nghiên cứu quy trình **chọn `frozen pretrained vision backbone` không cần fine-tune dưới chế độ thiếu nhãn validation ($m_{\text{val}} \in \{2,4,8\}$)**, đối chiếu phương pháp chọn theo `worst-class recall` rời rạc (`Rule B`), tách nhiễu phá hòa (`Rule C`), và đề xuất kiểm chứng **loss liên tục theo lớp yếu nhất (`Rule E`: $\max_c \widehat{\text{CE}}_c$ / Brier) cùng `LOO-CV`**.

### 2.2. Bảng đối chiếu trực diện 5 hướng mở (`G1` vs `G6` vs `G7` vs `G9` vs `XG01`)

| Tiêu chí quyết định D5 | Hướng A · **G1 (Khuyến nghị #1)** | Hướng B · **G6 (Thay thế Tier 2)** | Hướng C · **G7 (Tier 2)** | Hướng E · **G9 (Tier 2 Sơ bộ `S29`)** | Hướng D · **XG01 (Tier 3)** |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Phạm vi đã duyệt (`PLAN.md`)** | **Trong phạm vi (Tier 1)** — đi thẳng sang D5 không cần đổi §7 | Cần duyệt mở rộng §7 sang `conformal` & `reject option` trên VLM | Cần duyệt mở rộng §7 sang `online TTA` trên VLM | Cần duyệt mở rộng §7 sang `certified feature caching` / proxy cascade | Ngoài sổ bằng chứng chung (Tier 3) |
| **Độ sạch tiền lệ (sau `S30`)** | **Thu hẹp sau `S30`:** có tiền lệ từng phần (`P50 v2`, `P59`–`P67`) + nguy cơ `W=0` (`P68-C1`); chưa bài nào giải trọn giao điểm đa lớp $K \le 100$ | Sạch sau kiểm `SCRC`, `Kandinsky`, `CALCoDe`, `PCC` (`S28-3`: 2 hits) | Thu hẹp sau L2 (`P54` có `C100-C`/`MinR`/rate gating); trống cổng mô hình + `ECE` | Sạch trên arXiv (`S29-6`: 0 hits) + đã tách cơ chế `P70-C1`; vẫn cần rà đầy đủ & EGM | **Còn bị chặn** bởi `O2` (*Certified Stopping*, ICLR 2027) |
| **Sẵn sàng dữ liệu & tài nguyên** | **Cao nhất:** `CIFAR-100`, `FGVC-Aircraft`/`DTD`, ~2 giờ 1-GPU cache $\to$ chạy **CPU** vài phút | Tốt: 1 GPU, lưu logits `CLIP`/`OpenCLIP`/`SigLIP` trên `CIFAR-100-C`, `IN-R`, `Waterbirds` | Tốt: 1 GPU, luồng online `CIFAR-100-C` + `Flowers102`/`FGVC-Aircraft` | Trung bình: 1 GPU, phải tự train 1-Lipschitz `GuardNet` (FFT conv + 4-term loss) & đo latency thực trên `CIFAR-10/100-C` | **Thiếu dữ liệu gốc** (`runs.csv`, `X1_X2.html`) & trần byte $B$ |
| **Độ khớp với 2 câu hỏi `TAO.md`** | **Khớp đồng thời CẢ HAI:** Câu 1 (`frozen backbone`, 0 fine-tune) + Câu 2 (`worst-class recall`) | Khớp tốt Câu 2 (cứu lớp đuôi), nhưng đổi đầu ra sang `abstention`/`prediction set` | Khớp một phần Câu 2 & Câu 1 (tránh TTA vô ích), lệch sang `online shift stream` | **Khớp rất sát Câu 1** (bỏ qua chạy lại model lớn) + **Câu 2** nếu khoan sâu vào `worst-class` silent errors | Khớp sát Câu 1 (nén `k-NN`), ít khớp Câu 2 nếu chưa có lớp yếu lặp lại |
| **Rủi ro bị bác bỏ (`Kill-Gate`)** | **Thấp nhất nhờ Win-Win:** dù `Rule B` hay `Rule E`/`LOO-CV` thắng vẫn có đóng góp rõ | Cao hơn: cổng dừng `AND` 3 điều kiện rất chặt | Trung bình–Cao: `CLIPTTA`/`L-TTA` + source-TS có thể đã giữ ECE $<+3$~pp | **Cao:** hit rate ở $K=100$ có thể sụp $<10\%$, hoặc `Gatekeeper` cascade (không cần cache) thắng toàn diện | Cao: `O2` có thể đã giải bài toán dừng |
| **Trần công bố / đầu ra** | Rất chắc cho NCKH / workshop / TMLR (kèm bảng `per-image predictions`) | **Trần hội nghị top-tier cao nhất** nếu vượt cổng `AND` | Đồng trần top-tier nếu cổng gating vượt `Kill-Gate` | Khá tốt ở nhánh Edge AI / Efficient Vision nếu giải được $K=50$–$100$ & `worst-class` mà thắng `Gatekeeper` | Hẹp trong nhánh nén `k-NN` biên |

### 2.3. Năm lý do cụ thể vì sao nên chọn `G1` cho D5 lúc này

1. **Không phá vỡ phạm vi đã duyệt (`.tmb/PLAN.md`):** `G1` là ứng viên duy nhất vừa đạt 0 trùng lặp tiền lệ vừa nằm gọn trong Tier 1 (`In-Scope`), cho phép nhóm tiến sang `D5` ngay sau khi hoàn tất `second reader` mà không phải xin duyệt lại phạm vi §7.
2. **Khớp tự nhiên nhất với đồng thời cả 2 câu hỏi gốc của bạn trong `TAO.md`:** vừa giải quyết bài toán *đơn giản hóa quy trình nhận diện ảnh có nhãn* (dùng `frozen pretrained backbone` + đầu tuyến tính nhẹ thay vì fine-tune toàn mạng), vừa giải quyết bài toán *cải thiện hiệu năng trên các lớp khó nhận diện* (`worst-class recall`).
3. **Chi phí tính toán thấp nhất và khả năng kiểm soát sai số cao nhất:** chỉ cần trích xuất đặc trưng 1 lần cho 8 backbone công khai ($\sim$2 giờ trên 1 GPU), sau đó toàn bộ 5 splits $\times$ 200 resamples $\times$ 6 quy tắc chọn mô hình chạy hoàn toàn trên CPU trong vài phút, dễ tái lập 100% và dễ kiểm tra `data leakage`.
4. **Cấu trúc khoa học đối xứng (`Win-Win Falsifiability`):** Thay vì đánh cược vào 1 thuật toán duy nhất dễ bị `Kill-Gate` loại bỏ, `G1` kiểm định trực tiếp giả thuyết cơ chế:
   - Nếu `Rule B` (`worst-class recall` rời rạc + mean tie-break) vượt `Rule A` và `Rule E` $\ge \delta$: ta chứng minh được giá trị thực tế của `worst-class recall` rời rạc và đo chính xác phần đóng góp của `tie-breaking` (`B - C`).
   - Nếu `Rule E` (loss liên tục theo lớp yếu nhất) hoặc `LOO-CV` thắng `Rule B` $\ge \delta$ bằng cách triệt tiêu nhiễu đồng hạng rời rạc: ta chứng minh được **vì sao chọn theo `worst-class recall` rời rạc thất bại ở cỡ mẫu nhỏ** và cung cấp ngay **phương pháp thay thế tối ưu hơn không tốn thêm nhãn (`Rule E` / `LOO-CV`)**!
5. **Khi nào nên đổi sang phương án thay thế (`G6` hoặc `G9`)?** Chỉ chọn **`G6`** nếu giảng viên đặt mục tiêu hội nghị top-tier về `VLM safety / conformal prediction`, hoặc chọn **`G9`** nếu ưu tiên bài toán tăng tốc suy luận edge bằng CNN nhỏ tái sử dụng đặc trưng kiểu `LipCache` — cả hai đều đòi hỏi ký mở rộng phạm vi §7 và gánh rủi ro `Kill-Gate` cao hơn `G1`.

### 2.4. Đánh giá riêng hướng mới `G9` (Tái sử dụng đặc trưng từ CNN nhỏ kiểu `LipCache`): Có làm được không & Vì sao chưa thay thế `G1` làm #1?

Kiểm toán toàn văn 4 bài sơ cấp trong `S29` (`LipCache` `P55-C1`, `CascadePerturb` `P56-C1`, `GATEKEEPER` `P57-C1`, `Model Stitching` `P58-C1`) cho thấy câu trả lời trung thực gồm hai nửa:

1. **Có làm được không? — CÓ, phần nền tảng đã chạy được thực tế:**
   - `LipCache` (`arXiv:2608.13144v1`, 08/2026) chứng minh dùng một CNN nhỏ 1-Lipschitz (`GuardNet`, `0.282M` tham số / `1.08 MiB`) trích vector 64 chiều để tái sử dụng nhãn cache bên trong bán kính chứng nhận $r^*_i$ đạt hit rate `34.2%–50.2%` và tăng tốc `1.31x–1.65x` trên 3 bộ 10 lớp (`CIFAR-10`, `Tiny-10`, `SVHN`).
   - Hai hướng gần kề khác cũng hoạt động tốt: `GATEKEEPER` (NeurIPS 2025, `P57-C1`) dùng trực tiếp `SmallCNN -> ResNet-18` (cascade theo độ tự tin, không cần cache vector) và `Model Stitching` (CVPR 2026, `P58-C1`) tái sử dụng trực tiếp các tầng đầu qua một lớp `stitch` nhẹ.
2. **Vì sao không thể làm lại y nguyên `LipCache` — và đâu là `Research Gap` thực sự (`G9`)?**
   - **Lỗ hổng 1 — Chứng nhận sai đối tượng (Remark 5.2, tr. 9):** Lemma 5.1 chỉ bảo chứng $y^G(x_{\text{new}}) = y^G_i$ (nhất quán nội bộ của `GuardNet`), **không bảo chứng đồng thuận với `MainNet` hay nhãn thật**. Các hit sai tập trung sát biên ($\|z_q-z_i\|_2/r_i \approx 0.89$–$0.91$, margin nhỏ `1.49–1.97`).
   - **Lỗ hổng 2 — Sụp đổ hit rate khi số lớp $K$ tăng (Sec. 6.7, Fig. 10, tr. 15–16):** Trên `Tiny-ImageNet`, cross-entropy chuẩn tụt hit rate từ `47.2%` ($K=10$) xuống `5.6%` ($K=20$), `0.47%` ($K=30$) và **`0.04%` ($K=50$)**; kể cả khi thêm 4 thành phần loss (enhanced recipe), hit rate vẫn tụt về **`12.4%` ở $K=50$**, còn `CIFAR-100` ($K=100$) chưa hề được kiểm nghiệm.
   - **Lỗ hổng 3 — Bỏ trống hoàn toàn `worst-class`, mất cân bằng lớp và `ECE` (`0` lần nhắc trong cả 4 bài `P55`–`P58`, `S29-6` arXiv trả về `0` kết quả):** Bán kính tái sử dụng tỷ lệ với margin của `GuardNet` yếu, nên lỗi im lặng rất dễ dồn vào các lớp khó / lớp đuôi.
   - **Lỗ hổng 4 — Sụp đổ dưới biến đổi hình học & nhiễu phân phối (`P55-C1` Fig. 11 & `P56-C1`):** Crop/scale mạnh kéo hit rate CIFAR-10 từ `34.3% -> 9.3%/15.2%`; còn `CascadePerturb` (`P56-C1`) chứng minh `SmallCNN -> ResNet-18` mất `~19 pp` accuracy đáng lẽ `ResNet-18` cứu được dưới `CIFAR-10-C` Noise-1 và bị suy giảm deferral dưới `CIFAR-10/100-P`.
   - **Biên phần cứng (`P55-C1` Fig. 13):** Trên cloud GPU chạy `batch=128` (`0.207 ms/ảnh`), chạy thẳng `MainNet` còn nhanh hơn `GuardNet` trên NPU (`0.81–1.34 ms/ảnh`); cache chỉ có lợi rõ ở **batch-1** hoặc khi có độ trễ mạng `RTT` edge->cloud.
3. **Vì sao hiện vẫn giữ `G1` là #1 trước `G9`?** `G9` thuộc Tier 2 (cần duyệt §7), phải huấn luyện 1-Lipschitz `GuardNet` phức tạp hơn nhiều so với `frozen feature cache` 1 lần của `G1`, đối mặt rủi ro sụp hit ở $K=100$ và cạnh tranh trực tiếp với `Gatekeeper` cascade (không cần tìm láng giềng $O(Nd)$), đồng thời mới qua 1 lượt rà `S29` (cần kiểm toán thêm toàn văn `Semantic Memory` ACM MM'21 & `RetrievalGuard` ICML'22 trước khi mở D5).

---

## 3. Phương pháp cụ thể đề xuất trong hướng D5 (`G1`) và Vì sao nó là tốt nhất để theo

### 3.1. Mô tả đầy đủ phương pháp đề xuất: **Frozen-Feature Continuous Worst-Class Selection (`Rule E` + `LOO-CV` đối chiếu `Rule A`–`D`)**

Thay vì huấn luyện lại mạng sâu từ đầu hoặc fine-tune nặng từng ứng viên, phương pháp đề xuất vận hành hoàn toàn trên **quy trình 2 bước gọn nhẹ kết hợp các phương pháp hiện có**:

1. **Bước 1 — Đơn giản hóa quy trình bằng pool `frozen pretrained backbones` + chuẩn hóa sạch (`Zero-Leakage Frozen Pool`):**
   - Khóa trước một pool gồm **8 `frozen pretrained vision backbones` công khai** đại diện đủ 3 họ biểu diễn hiện đại: Supervised CNN/ViT (`ResNet-50`, `ConvNeXt-B`, `ViT-B/16`), Self-Supervised (`DINOv2 ViT-B/14`, `DINOv2 ViT-L/14`), và Vision-Language (`CLIP ViT-B/16`, `CLIP ViT-L/14`, `SigLIP ViT-B/16`).
   - Kiểm tra trùng lặp ảnh chính xác + `phash` trước khi chia tập (`duplicate checks`, `source-aware split`).
   - Trong **từng `training fold`** (10 shots/class), áp dụng chuẩn hóa đặc trưng ($L_2$-norm + `StandardScaler` fit chỉ trên train fold để không thiên vị chuẩn vector khác nhau giữa các họ backbone), rồi khớp một đầu phân loại tuyến tính nhẹ cố định (`L2-regularized logistic regression`).
   - Đánh giá trên các benchmark đa lớp **chưa bão hòa**: chính là **`CIFAR-100`** ($K=100$, 100 ảnh test/lớp; tránh trần 95\%+ của `CIFAR-10`), phụ tách riêng là **`FGVC-Aircraft`** hoặc **`DTD`** (có độ khó chênh lệch mạnh giữa các lớp).

2. **Bước 2 — So sánh có kiểm soát 6 quy tắc lựa chọn mô hình bảo vệ lớp khó trên cùng tập nhãn validation ($m_{\text{val}} \in \{1, 2, 4, 8\}$ ảnh/lớp):**
   Trên cùng 5 phân hoạch huấn luyện $\times$ $N_{\text{resamp}} = 200$ lượt lấy mẫu validation phân tầng lồng nhau, cả 6 quy tắc nhìn thấy chính xác cùng tập ảnh validation và không bao giờ chạm tập test:
   - **`Rule A` (Baseline chuẩn hiện hành):** Chọn backbone tối đa hóa `mean recall` trên validation.
   - **`Rule B` (Chọn lớp yếu rời rạc + phá hòa bằng trung bình):** Chọn backbone tối đa hóa $\min_c \widehat{R}_c(f)$ trên validation; nếu đồng hạng, phá hòa bằng `mean recall`.
   - **`Rule C` (Tách hiệu ứng phá hòa):** Tối đa hóa $\min_c \widehat{R}_c(f)$ rồi tính **kỳ vọng đều chính xác** của `test worst-class recall` trên toàn bộ tập các backbone đồng hạng (không ensembling, không nhiễu Monte Carlo).
   - **`Rule D` (Làm mượt đuôi lớp):** Tối đa hóa trung bình recall của **20\% lớp thấp nhất** (`bottom-20% class recall`).
   - **`Rule E` (Phương pháp đề xuất chủ lực — Continuous Worst-Class Loss):** Chọn backbone **tối thiểu hóa hàm mất mát liên tục trên lớp yếu nhất** trên validation:
     $$f^*_{\text{E}} = \arg\min_{f \in \mathcal{F}} \max_{c \in \{1,\dots,C\}} \widehat{\mathcal{L}}_c(f),$$
     trong đó $\widehat{\mathcal{L}}_c(f)$ là `cross-entropy` (và kiểm đối chứng bằng `Brier score`) trung bình trên $m_{\text{val}}$ ảnh validation của lớp $c$.
   - **Đối chứng tái sử dụng nhãn (`LOO-CV` & Full-Label Retrain):** (a) Giữ nguyên `backbone` đã chọn và retrain đầu tuyến tính trên toàn bộ $10 + m_{\text{val}}$ nhãn (bắt buộc theo `.tmb/PLAN.md` §6); (b) đối chiếu trực tiếp với chọn mô hình bằng `LOO-CV` trên gộp $10 + m_{\text{val}}$ nhãn (theo `Shimabucoro TMLR 2024`, `P14-C1`).

### 3.2. Vì sao phương pháp này tốt nhất về mặt cơ chế và nên theo?

1. **Giải quyết đúng nút thắt toán học ở cỡ mẫu nhỏ:**
   - **Mệnh đề giải tích tại $m_{\text{val}} = 1$:** Khi mỗi lớp có 1 ảnh validation, $\widehat{R}_c(f) \in \{0, 1\}$, nên $\min_c \widehat{R}_c(f) = 1 \iff \text{mean recall} = 1$, và bằng $0$ trong mọi trường hợp còn lại. Dưới cùng quy tắc phá hòa theo `mean recall`, **`Rule B` đồng nhất 100\% với `Rule A`**. Bài toán chỉ không tầm thường từ $m_{\text{val}} \ge 2$ (và mệnh đề này đóng vai trò phép kiểm khẳng định bug code trước khi mở tập test!).
   - **Cơ chế nhiễu đồng hạng tại $m_{\text{val}} \in \{2, 4, 8\}$:** `Recall` rời rạc trên $m_{\text{val}}$ mẫu chỉ nhận đúng $m_{\text{val}}+1$ giá trị (vd: $0, 0.5, 1.0$ khi $m_{\text{val}}=2$). Trong một pool nhiều backbone hiện đại trên 100 lớp, rất nhiều model sẽ đồng hạng ở cùng mức $\min_c \widehat{R}_c(f) = 0$ hoặc $0.5$. Khi đó `Rule B` thực chất rơi ngược về `tie-breaking` bằng `mean recall` — làm mất ý nghĩa ưu tiên lớp yếu.
   - **Cách `Rule E` khắc phục triệt để:** `Cross-entropy` hoặc `Brier score` theo lớp nhận giá trị thực liên tục, phân biệt được ngay cả khi hai backbone cùng đoán sai (hoặc cùng đoán đúng) trên 2 mẫu validation của lớp khó (model gán xác suất $0.45$ cho nhãn đúng ổn định hơn model gán $0.01$), **triệt tiêu gần như 100\% `discrete ties` mà không cần gán thêm bất kỳ nhãn mới nào**.
2. **Đo được nhân quả rõ ràng bằng phép phân rã ghép cặp:**
   - `Rule B - Rule A`: tổng lợi ích của mục tiêu `worst-class` rời rạc so với `mean`.
   - `Rule B - Rule C`: phần lợi ích thuần túy do `tie-breaking` tạo ra (nếu `B > C` nhưng `B <= A`, kết luận đó chỉ là hiệu ứng phá hòa).
   - `Rule E - Rule B` và `LOO-CV - Rule B`: kiểm định trực tiếp liệu loại bỏ tính rời rạc (`Rule E`) hay tái sử dụng nhãn (`LOO-CV`) có vượt quy tắc rời rạc ít nhất $\delta$ điểm phần trăm (vd: $\delta = 1.5$~pp chốt trước khi mở test) hay không.
3. **Đảm bảo tính nghiêm ngặt thống kê (3 vùng quyết định):** Ước lượng khoảng tin cậy 95\% lồng cả biến thiên train/val/test: cận dưới $>\delta$ $\Rightarrow$ cải thiện có ý nghĩa thực tiễn; cận trên $<\delta$ $\Rightarrow$ không đáng đổi quy tắc; khoảng cắt qua $\delta$ $\Rightarrow$ chưa đủ lực phân định (không chỉnh hậu nghiệm $\delta$).

---

## 4. Giá trị nghiên cứu (`Research Value`) của hướng này là gì?

Theo khung của Robinson et al. (AHRQ 2011), một đề tài mạnh phải chứng minh được cả **`Research Gap`** (giá trị tri thức khoa học) lẫn **`Research Need`** (giá trị quyết định cho người dùng). Hướng `G1` tạo ra **3 tầng giá trị cụ thể**:

1. **Giá trị khoa học & lý thuyết–thực nghiệm (`Scientific Contribution`):**
   - Nối liền mạch nghịch lý 70 năm trong phân loại ảnh (`P01` 1957 nén vô hướng mất hình dạng -> `P06` 2004 lỗi chung giảm 13~pp nhưng `phone recall` tụt 15~pp -> `P15` 2025 VIBES có tới 80 model đồng hạng validation với biên độ test accuracy `5.22 pp`) thành một bài toán định lượng có thể kiểm chứng và bác bỏ.
   - Thiết lập biên giải tích $m_{\text{val}} = 1$, phân rã nhân quả lần đầu giữa tác động mục tiêu (`B - A`) và tác động phá hòa rời rạc (`B - C`), đồng thời kiểm chứng hiệu quả của tiêu chí liên tục (`Rule E`) và `LOO-CV` trên tập frozen backbones đa họ.
2. **Giá trị tài nguyên dữ liệu mở (`Reusable Benchmark Artifact`):**
   - Kiểm toán trực tiếp mã nguồn `vibes-fsl` tại commit `6e350f0` (`P15-C2`) xác nhận benchmark `VIBES` (BMVC 2025) đã **vứt bỏ toàn bộ `per-image predictions`** (chỉ lưu 8 CSV tổng hợp; muốn trích lại toàn bộ 1.322 model cần `>1 TB`).
   - Đề tài tạo ra một bảng `per-image predictions` chuẩn hóa, gọn (cỡ MB, lưu đủ `dataset, split_id, replicate_id, m_val, model_id, image_id, true_label, pred_label, max_prob, true_class_prob`) cho 8 backbone hiện đại across 5 splits $\times$ 200 resamples — cho phép mọi nghiên cứu sau tái tính `worst-class recall`, `calibration`, `tie sets` mà không cần chạy lại GPU.
3. **Giá trị quyết định thực tiễn (`Research Need`):**
   - Trực tiếp giúp kỹ sư ML trong các bài toán kiểm lỗi công nghiệp, y tế, phân loại loài hiếm (nơi chi phí gán nhãn cao và lỗi trên lớp yếu nhất gây hậu quả lớn) trả lời câu hỏi thực tế: *khi chỉ có 2–8 ảnh validation mỗi lớp và không đủ tài nguyên để fine-tune tất cả backbone, nên dùng quy tắc chọn nào để không bị đánh lừa bởi `overall accuracy` hay nhiễu đồng hạng rời rạc?*

---

## 5. Đã có ai nghiên cứu chưa? (Kiểm toán tiền lệ sơ cấp `S1`–`S30`)

**Câu trả lời ngắn gọn, trung thực sau đợt rà `S30` (28/12/2026, chi tiết tại [FINAL.md](FINAL.md) §3.2–3.7):**
- **Nhiều mảnh ghép rất gần ĐÃ có tiền lệ:** `P50 v2` (`arXiv:2610.06846v2`) đã dùng quy tắc hai bước gần `Rule B` (`val worst-class acc` phá hòa bằng `overall acc`) để chọn $L_2$ cho từng backbone; `Zhang et al. Boundary Mass` (`P59-C1`, `arXiv:2611.11525v1`) đã xét chọn 2 bước `near ties` trên 4 frozen backbones (40 cặp nhị phân CIFAR-100); `Marchenko & Somov` (`P60-C1`, `arXiv:2611.40858v1`) đã tách phương sai 3 cách phá hòa trên pool prompt; `P13-C1` khi so đúng với `balanced accuracy` chỉ hơn `+0.9/+1.0 pp`.
- **Phần giao điểm hẹp còn lại (giữ ở `D4`, chưa chốt `D5`):** Chưa tìm thấy công trình trả lời đồng thời trên bài toán phân loại ảnh đa lớp ($K \le 100$, $m_{\text{val}} \in \{2,4,8\}$) với pool `frozen backbones` đa họ: *(1) khi nào lọc `min recall` thực sự đổi lựa chọn (`A != B`) sau khi refit head so với `mean recall` (tránh sụp `W = 0` kiểu `ImageNet-X` `P68-C1`), (2) tách lợi ích phá hòa `B - C` trên đúng tập hòa `S`, và (3) liệu `Rule D` / `Rule E` (`E_S` trong `S` vs `E` toàn pool) có khôi phục lựa chọn khi `min` rời rạc mất tác dụng hay không.*

### Bảng đối chiếu trực tiếp các công trình gần nhất đã kiểm toán (`S1`–`S30`)

| Công trình & Mã bằng chứng | Vị trí đã kiểm | Phần họ ĐÃ giải quyết | Phần CÒN TRỐNG so với `G1` (đã xác minh trực tiếp) |
| :--- | :--- | :--- | :--- |
| **Yang et al. (ICML 2023) & `SubpopBench`** (`P13-C1`, `P13-C2`) | PMLR v202 Table 5 tr. 7, Table 12 tr. 21 + 40-p PDF + `model_selection.py` L31, L247–262 | Chọn theo `worst-class accuracy` không cần nhãn nhóm đạt `-1.8 pp` so với oracle trên 6 bộ (so với **`-2.7 pp` của `balanced accuracy` tức chỉ hơn `+0.9 pp`**, và `-15.0 pp` của `overall accuracy`; Table 12 trên 12 bộ: `-2.4` vs `-3.4` tức **`+1.0 pp`**). | **0 lần nhắc `tie`/`tie-breaking`** trong cả 40 trang PDF; mã nguồn `ValWorstAccAttributeNo` phá hòa ngầm bằng `.argmax('val_acc')` + sort ngược trên **tập validation lớn** để chọn checkpoint/siêu tham số, không xét pool `frozen backbones` ở $m_{\text{val}} \in \{2,4,8\}$. |
| **Shimabucoro et al. (TMLR 11/2024)** (`P14-C1`) | TMLR Version of Record Table 5 tr. 10 (13 tr.) | So sánh `Hold-Out` (`71.65%`), `5-Fold CV` (`72.38%`), `LOO-CV` (`73.29%`), `Bootstrapping` (`73.44%`), `Oracle` (`80.11%`) ở few-shot. | **0 lần nhắc `tie`/`tie-breaking`** suốt 13 trang; không đánh giá mục tiêu `worst-class recall` hay đối chiếu với loss liên tục theo lớp yếu nhất. |
| **Guerin et al. (BMVC 2025, `VIBES`)** (`P09-C1`, `P15-C1`, `P15-C2`) | §§5–7 Fig. 2 + 8 CSV + `extract_all_backbone_performance.py` (`6e350f0`) | Benchmark chọn nhanh 1.322 pretrained vision backbones trong chế độ ít dữ liệu (10-shot/5-shot). | Chỉ báo `overall accuracy`, bỏ toàn bộ `per-image predictions` (**0 per-image predictions** được lưu), không đo `worst-class recall` và không phân tích 12/24 nhóm bị đồng hạng validation. |
| **MARLA (NeurIPS 2026)** (`P19-C1`) | `arXiv:2602.06924` v3, Table 1 tr. 6 & App. G.2 (38 tr.) | Dùng `val worst-class accuracy` để chọn siêu tham số / dừng sớm không cần nhãn nhóm cho một backbone ERM cố định (Waterbirds `90.1%`, CelebA `82.8%`). | Chạy trên **tập validation đầy đủ** cho **1 backbone đơn**, **0** phân tích đồng hạng (`ties`) hay chọn giữa nhiều frozen backbones ở $m_{\text{val}} \le 8$. |
| **ITM (NeurIPS 2025)** (`P20-C1`) | `arXiv:2510.23145`, Table 1 tr. 8 & Tables 7–8 (28 tr.) | Trích dẫn `VIBES`, cải thiện ước lượng transferability (`tau_w = 0.61` vs LogME `0.45`). | Chỉ đánh giá tương quan thứ hạng `mean acc/mCA` cho `full fine-tuning`; **0** `worst-class`, **0** $m_{\text{val}} \in \{2,4,8\}$, **0** `ties`. |
| **Deng, Lin & Yang (12/2026 v2)** (`P50-C1`) | `arXiv:2610.06846v2`, §3.2 tr. 5, Table 1 tr. 8, App. A–B tr. 16–18 (27 tr.) | Đã dùng quy tắc hai bước gần `Rule B` (`val worst-class accuracy` phá hòa bằng `overall accuracy`) để chọn $L_2$ cho từng head và ghi nhận nhiễu trên tập val lệch (94% blond female). | Chọn $L_2$ trong cùng 1 biểu diễn cố định để đo `test WGA` (chưa đo tác động đổi cách phá hòa trên pool nhiều `frozen backbones` ở $m_{\text{val}} \in \{2,4,8\}$; xem thêm `P59`–`P69` tại [FINAL.md](FINAL.md)). |
| **Kwon et al. (`LOVM`, 10/2026)** (`P16-C1`), **OOD-Chameleon (ICML 2025)** (`P17-C1`), **ACE (09/2025)** (`P18-C1`) | Full PDF checked trong `S25` | Chọn zero-shot VLM chỉ bằng ngôn ngữ (`LOVM`); meta-chọn thuật toán trên backbone cố định (`OOD-Chameleon`); dừng sớm bằng unsupervised val loss (`ACE`). | Cả 3 đều có **0** thí nghiệm về chọn `frozen backbone` theo `worst-class recall` khi thiếu nhãn và **0** phân tích `tie-breaking`. |
| **Renggli et al. (2022)** (`P11-C1`), **Marx et al. (2020)**, **PCC (10/2026)** (`P31-C1`) | `arXiv:2010.06402`, ICML 2020, `arXiv:2610.25349` Fig. 2 | `Renggli`: regret trung bình `k-NN`/`linear`; `Marx`: predictive multiplicity giữa các model ngang điểm tổng thể; `PCC`: ngưỡng $\sim$35 ảnh **`test`/lớp** để đo `worst-class coverage`. | Không công trình nào giải bài toán $m_{\text{val}} \in \{2,4,8\}$ chọn frozen backbone theo lớp yếu; lưu ý tách bạch $n_{\text{test}}$ (`PCC`) với $m_{\text{val}}$ (`G1`). |
| **Truy vấn bảo vệ & truy vết `S27-14` + `S30` (`P59`–`P69`)** | arXiv `S27-14` + 3 vòng OpenAlex (`970 -> 97` ID) + `ImageNet-X`/`DS3Lab` ([FINAL.md](FINAL.md) §3.6–3.7, §6.4) | Phát hiện các tiền lệ từng phần gần nhất (`Zhang Boundary Mass` `P59-C1`, `Marchenko & Somov` `P60-C1`, `Liu` `P61-C1`, `Nikolaou` `P62-C1`, `ProME` `P63-C1`, `CCDB` `P64-C1`, `LaBonte` `P65-C1`, `CAPRA`/`Fisher-Glass` `P67-C1`) và phép tính DP `ImageNet-X` (`P68-C1`: `99.9999%` `W=0` ở `m=4`, 1.000 lớp). | **Không còn tuyên bố "0 trùng lặp" tuyệt đối;** đóng góp thu hẹp về điều kiện `A != B` tại $K \le 100$, phân rã `B-A`/`B-C` sau refit và đối chứng `Rule D`/`Rule E_S`/`Rule E`. Chi tiết gói kiểm `L4` nằm tại [.tmb/DELEGATES.md §3.1](.tmb/DELEGATES.md#31-focused-l4-second-reader-package-for-g1-pre-d45-gate). |

**Giới hạn trung thực về kiểm chứng tính mới (`[Open/Unverified]`):** Toàn bộ `S1`–`S30` hiện vẫn ở mức **single-reviewer + EGM Goldfish** (và `O3` Bitterwolf bị chặn PDF trên OpenReview). Vì vậy, **bắt buộc hoàn tất gói 5 mục `L4` bởi `second reader` người thật (`tducn`, `Tony`, hoặc `Ân`) trên [.tmb/DELEGATES.md §3.1](.tmb/DELEGATES.md#31-focused-l4-second-reader-package-for-g1-pre-d45-gate)** và kiểm cơ hội `A != B` tại $K \le 100$ trước khi đưa `G1` qua cổng `D4.5` (theo [FINAL.md](FINAL.md)).

---

## 6. Trả lời trực diện: Có thể follow theo 2 câu hỏi gốc trong `TAO.md` không?

Hai câu hỏi bạn nêu lại từ [latex/TAO.md](latex/TAO.md):
- **Câu hỏi 1 (`Q1-TAO`):** *"Có thể đơn giản hoá quy trình nhận diện ảnh có nhãn bằng cách lựa chọn và kết hợp các phương pháp hiện có trong khi vẫn duy trì hiệu năng nhận diện ở mức chấp nhận được hay không?"*
- **Câu hỏi 2 (`Q2-TAO`):** *"Trong các phương pháp hiện có, phương pháp hoặc cách kết hợp nào cải thiện hiệu năng nhận diện ảnh có nhãn, đặc biệt trên các lớp khó nhận diện?"*

### 6.1. Câu trả lời trực tiếp: **CÓ — nhưng BẮT BUỘC phải thu hẹp thành bản kiểm chứng được (`Falsifiable RQ`) của `G1`**

1. **Vì sao KHÔNG thể giữ nguyên nguyên văn 2 câu rộng đó để làm đề cương D5?**
   - Ở dạng rộng (mức L3–L5), câu trả lời trong văn liệu 1957–2026 chắc chắn là *"Có, tùy điều kiện"* — không thể bác bỏ và dễ dẫn tới tìm tài liệu lan man.
   - Đặc biệt với **Câu hỏi 2**, nếu hiểu theo nghĩa *"ghép 2 backbone hiện có (`DINOv2 + CLIP`) cho lớp khó"* hoặc *"lọc dữ liệu cho lớp khó"*, bạn sẽ đâm thẳng vào **`G5`** (`CDIM` & $A^2$ NeurIPS 2026) và **`G4`** (`Sarridis` ACM MM 2026, `RCAP`) — đều đã bị phủ dày.
2. **Vì sao hướng `G1` lại cho phép follow ĐỒNG THỜI trọn vẹn tinh thần của CẢ HAI câu hỏi trong `TAO.md`?**
   Xem bảng ánh xạ trực tiếp 1-đối-1 dưới đây:

| Cụm từ gốc trong `TAO.md` | Nghĩa hẹp, đo được trong hướng D5 (`G1`) | Đơn vị / Biến kiểm thử cụ thể |
| :--- | :--- | :--- |
| **"đơn giản hoá quy trình nhận diện ảnh có nhãn"** (`Q1-TAO`) | Không train lại hay fine-tune mạng sâu; chỉ dùng **`frozen pretrained vision backbone` + chuẩn hóa train-fold + `L2 logistic regression` cố định** (chạy chọn mô hình trên CPU trong vài phút). | Thời gian chọn, chi phí GPU cố định ($\sim$2 giờ cache 1 lần), không fine-tune trọng số backbone. |
| **"bằng cách lựa chọn và kết hợp các phương pháp hiện có"** (`Q1-TAO`, `Q2-TAO`) | Lựa chọn trong pool 8 backbone hiện có (`ConvNeXt`, `ViT`, `DINOv2`, `CLIP`, `SigLIP`, `ResNet-50`) kết hợp các quy tắc chọn mô hình & phá hòa hiện có (`Rule A`, `Rule B`, `Rule C`, `Rule D`, **`Rule E` loss liên tục**, **`LOO-CV` + retrain**). | 8 frozen backbones $\times$ 6 quy tắc lựa chọn trên cùng 5 splits $\times$ 200 resamples. |
| **"duy trì hiệu năng nhận diện ở mức chấp nhận được"** (`Q1-TAO`) | Không làm sụp `mean recall` tổng thể (guardrail) trong khi kiểm định xem mức cải thiện lớp yếu có vượt ngưỡng thực tiễn chốt trước $\delta$ hay không. | `test mean recall` (pp) làm guardrail; ngưỡng thực tiễn $\delta$ (vd: `1.5 pp`) chốt trước khi mở test. |
| **"đặc biệt trên các lớp khó nhận diện"** (`Q2-TAO`) | Đo trực diện **`test worst-class recall`** (lớp yếu nhất) và **`bottom-20% class recall`** trên các bộ ảnh chưa bão hòa có độ khó lớp bất đối xứng (`CIFAR-100`, `FGVC-Aircraft`/`DTD`), ở chế độ thiếu nhãn validation $m_{\text{val}} \in \{2, 4, 8\}$. | Hiệu ghép cặp `test worst-class recall` (`pp`): `B - A`, `B - C`, `E - B`, `LOO - B`. |

### 6.2. Câu `Falsifiable Research Question` hợp nhất đề xuất đưa thẳng lên đầu `proposal.md` (Phase D5)

> **RQ chính thức cho Phase D5 (hợp nhất tinh thần cả `Q1-TAO` và `Q2-TAO` trên hướng `G1`):**  
> *Khi đơn giản hóa quy trình phân loại ảnh có nhãn đa lớp bằng cách chỉ lựa chọn một `frozen pretrained vision backbone` kết hợp đầu tuyến tính nhẹ (không fine-tune) trong điều kiện khan hiếm nhãn validation ($m_{\text{val}} \in \{2, 4, 8\}$ ảnh/lớp), giữa các quy tắc chọn hiện có gồm `mean recall` (`Rule A`), `worst-class recall` rời rạc kèm phá hòa (`Rule B`/`C`), `bottom-20% recall` (`Rule D`), `continuous worst-class loss` (`Rule E`), và `LOO-CV` / retrain đủ nhãn, phương pháp nào cải thiện `test worst-class recall` (pp) vượt ngưỡng thực tiễn $\delta$ mà vẫn duy trì `mean recall` tổng thể chấp nhận được trên các bộ dữ liệu chưa bão hòa (`CIFAR-100`, `FGVC-Aircraft`/`DTD`)?*

---

## 7. Checklist mở cổng `D4.5 -> D5` trước khi chạy thí nghiệm

Theo `.tmb/PLAN.md` §5–§6, **không chạy bất kỳ mô hình GPU/CPU nào** trước khi hoàn tất 5 mục sau:

- [ ] **Bước 1 (Chốt hướng với nhóm & giảng viên):** Xác nhận chọn **Hướng A (`G1`)** (hoặc biểu quyết mở rộng §7 sang **Hướng B `G6`** nếu đổi ưu tiên sang VLM safety/conformal).
- [ ] **Bước 2 (Phân công `second reader` người thật):** Ghi tên người đọc thứ hai (`tducn`, `Tony`, hoặc `Ân`) trên [.tmb/DELEGATES.md](.tmb/DELEGATES.md) kiểm độc lập các dòng bằng chứng lõi của `G1` (`P13`–`P20`, `P50`, `vibes-ties.csv`).
- [ ] **Bước 3 (Khóa ngưỡng thực tiễn $\delta$):** Thống nhất với giảng viên ngưỡng $\delta$ (vd: `1.5 pp` `test worst-class recall`) trước khi xem bất kỳ kết quả test nào.
- [ ] **Bước 4 (Soạn `proposal.md` cho Phase D5):** Tạo `topics/03_model_selection_and_research_gaps/proposal.md` theo đúng khung 4 khối ở Mục 6.4 của [latex/main_vi.pdf](latex/main_vi.pdf) (`1 Falsifiable RQ duy nhất -> Related Work trực tiếp cho G1 -> Research Gap cụ thể -> Giao thức thực nghiệm Pilot-0 & Kill-Gate`).
- [ ] **Bước 5 (Chạy `Pilot-0` sau khi `proposal.md` được duyệt):** Chạy khẳng định giải tích `Rule B == Rule A` tại $m_{\text{val}} = 1$ trước, sau đó mới đánh giá $m_{\text{val}} \in \{2, 4, 8\}$ và lưu bảng `per-image predictions`.
