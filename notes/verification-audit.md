# Verification Audit: Published Numbers & L1–L4 Novelty Mechanism

**Ngày kiểm toán:** 27/12/2026 *(Cập nhật sau `S30` & [FINAL.md](../FINAL.md) ngày 28–29/12/2026 tại Mục 5; **0 thí nghiệm GPU/CPU**)*.  
**Phạm vi:** Toàn bộ **69 dòng** gốc (`P01-C1`–`P58-C1`, kiểm tự động 27/12) + **12 dòng `S30`** (`P59-C1`–`P70-C1`, tổng **81 dòng** trong [evidence.csv](evidence.csv)).  
**Kế hoạch đối chiếu:** [../PLAN1.md](../PLAN1.md) (chuẩn 4 tầng `L1`–`L4`).

---

## 1. Cơ chế `Verified` "Chưa ai làm" (4 tầng `L1`–`L4`)

Không một lượt tìm kiếm nào chứng minh tuyệt đối *"trên đời chưa ai làm"*. Một tuyên bố khoảng trống chỉ được gắn nhãn theo đúng tầng đã vượt qua:

1. **L1 (`Exact-term absence`):** đếm toàn văn PDF (đã nối gạch đầu dòng `-\n` và chuẩn hóa ligature `fi/fl`) đúng chuỗi từ khóa tuyên bố.
2. **L2 (`Synonym & shorthand + context check`):** mở rộng sang bộ từ đồng nghĩa và tên viết tắt (`C100-C` vs `CIFAR-100-C`, `MinR`/`minority recall`/`tail class`, `reset`, `calibration`, `temperature scaling`, `macro recall`, `balanced accuracy`, `class-wise`, `subpopulation`); đọc trực tiếp ngữ cảnh từng lần khớp `> 0`.
3. **L3 (`External search guard`):** truy vấn arXiv/OpenAlex có ngày cắt (`cutoff`) và ghi cả truy vấn `0 hits` lẫn `> 0 hits` trong [../logs/source-search-history.md](../logs/source-search-history.md).
4. **L4 (`Human second reader`):** thành viên thứ 2 (`tducn`, `Tony`, hoặc `Ân`) kiểm chéo và ký trong [../.tmb/DELEGATES.md](../.tmb/DELEGATES.md).

---

## 2. Kết quả kiểm tra con số đã công bố (`Number Audit`)

| Hạng mục | Số lượng | Chi tiết |
| :--- | ---: | :--- |
| Tổng dòng `notes/evidence.csv` | **69** | `62` dòng kiểm bằng PDF (`42/42` arXiv + `12/12` non-arXiv), `3` dòng kiểm bằng code/CSV GitHub, `4` dòng `NO_PDF` |
| Dòng `NO_PDF` (HTTP 403/404, không vượt rào) | **4** | `P14-C1` (OpenReview TMLR), `P17-C1` (PMLR HTML), `P22-C1` (PMLR HTML), `P24-C1` (CVF HTML) |
| Dòng PDF scan ảnh (`0.0 ch/p`) | **3** | `P03-C1`, `P03-C2`, `P03-C3` (`P03_lecun1989.pdf`, cần đối chiếu ảnh trang gốc thay vì regex) |
| Kiểm tra mã nguồn / CSV GitHub | **3/3 OK** | `P15-C1` (`24` nhóm, `12` tie, max `5.22 pp`); `P13-C2` (`436` dòng, `ValWorstAccAttributeNo` + `argmax`); `P15-C2` (`77` dòng, lưu cột động `score_val_{i+1}`/`score_test_{i+1}`, chỉ trả scalar) |
| Numeric tokens trích từ cột `finding` (62 PDF) | **353** | **`277`** khớp đúng trang `location` (`78.5%`) · **`59`** khớp **khác trang** trong cùng PDF · **`17`** không khớp regex nguyên văn |

**Giải trình toàn bộ 17 token không khớp regex (0 con số bịa đặt được phát hiện):**
- `7` token của **`P03-C1..C3`**: PDF scan dạng ảnh (`0.0 ch/p`), không phải lỗi số.
- `4` token của **`P23-C1`** (`SpuriVerse`, `2506.18322.pdf`): `62.10%` và `84.68%` là phần bù `[Recalculated]` (`100 - 37.90`, `100 - 15.32`, Table 2 p. 6); `81.20` và `67.20%` **có mặt** trên Table 4 p. 8 nhưng dính chữ số mũ độ lệch chuẩn (`81.201.84`, `67.203.65`).
- `3` token của **`P44-C1`** (`SCRC`, `2512.12844.pdf`): `2.57`, `2.45`, `2.46` là làm tròn từ `2.569/2.567/2.566` (p. 16) và `2.460/2.451/2.446` (p. 15).
- `1` token của **`P40-C1`** (`Bruna & Mallat`): `-0.97` là `[Recalculated]` (`0.43 - 1.40`, Table 4 p. 13).
- `1` token của **`P41-C1`** (`ResNet`): `2.85` là `[Recalculated]` (`27.88 - 25.03`, Table 2 p. 5).
- `1` token của **`P04-C1`** (`Neocognitron`): `100` là `[Recalculated]` (`5 patterns × 20 times`, p. 8).

**Ghi nhận lệch trang `location` nhỏ (cùng PDF, khác số trang PDF):** `P01`/`P02` (ghi trang in tạp chí `222–232` vs trang PDF `2–6`); `P27-C1` (bảng chính ở p. 12, CSV ghi p. 10); `P32-C1` (ECE/AUROC ở p. 8, CSV ghi p. 5); `P44-C1` (bảng pp. 15–16, CSV thêm p. 1); `P50-C1` (`42.2%`/`65.6%`/`94%` ở pp. 6–8); `P53-C1` (bảng kết quả p. 9, CSV ghi p. 1); `P54-C1` (`68.94%` pp. 5–6, `C100-C`/`MinR`/`MRec` Table I p. 4); `P55-C1` (p. 15–16); `P57-C1` (ROC-AUC `0.77 -> 0.91` ở p. 22); `P58-C1` (Table 1 ở p. 5).

---

## 3. Kết quả kiểm lại 22 dòng `"0 mentions/matches of"` (Tầng L1 + L2)

- **L1 (kiểm từng từ chính xác, 104 từ trên 22 dòng):** **103/104 khớp đúng = 0** (loại trừ `P36-C1` vì CSV gốc không hề tuyên bố `"0 mentions of CLIP"`). **1 lỗi L1 thực sự:**
  - **`P55-C1` (`LipCache`, `2608.13144.pdf`):** `CIFAR-100` xuất hiện **2 lần** (p. 10 & p. 18) trong ngữ cảnh *ngoài phạm vi / future work* (`0` thí nghiệm trên CIFAR-100). **Đã sửa** câu chữ trong `evidence.csv`.
- **L2 (mở rộng `synonym` + từ viết tắt + đọc ngữ cảnh):** phát hiện **1 lỗi thực chất làm hẹp `G7`** và 3 lưu ý ngữ cảnh quan trọng:
  - **`P54-C1` (`arXiv:2612.32927`, Feng Dec 2026) — ĐÃ SỬA:** dù chuỗi nguyên văn `CIFAR-100-C` = `0`, bài báo **viết tắt là `C100-C`** (Contrast sev. 5) cùng `C100-G` (Gaussian sev. 3, pp. 3–8), **có báo `Macro Recall` (`MRec`) và `Minority Recall` (`MinR`, trung bình 30% lớp hiếm nhất)** trên long-tail (Table I p. 4: `Source CLIP 43.17`, `NEO 50.42`, `RA-LAST 50.69`, `Mean-Only 46.72`), và có `gating` (`8` lần — *exposure-rate gating* cho chuẩn hóa EMA logit từng lớp). Vẫn `0` lần nhắc `ECE`, single `worst-class`, `SigLIP`, `stopping`, hay cổng mô hình `Adapt-vs-Keep-vs-Reset`.
  - **`P47-C1` (`TTABC`, `2606.14299.pdf`):** `ECE`, `worst-class`, `SigLIP`, `gating`, `stopping` đều đúng `= 0`. L2 thấy `reset(12)` (chẩn đoán chu kỳ reset cố định $\tau$ của `TPT`, Fig. 4d / p. 8) và `calibration(2)` (trích dẫn `C-TPT`/`A-TPT`).
  - **`P34-C1` (`LMR`, `2608.02216.pdf`):** `gate(1)` là cổng độ tin cậy từng mẫu *bên trong loss* ($r_i \nu_i$, p. 11), `reset(2)` mô tả baseline, `overconfident(2)` là động cơ định tính.
  - **`P56-C1` (`CascadePerturb`) & `P57-C1` (`GATEKEEPER`):** `ECE = 0`, nhưng L2 thấy `calibration(8/19)` và `temperature scaling(1)` (chỉnh độ tin cậy định tuyến / mô tả hàm mục tiêu, không báo `ECE`).

---

## 4. Xếp hạng độ sạch `L1`–`L4` của 5 hướng mở (Cập nhật sau `S30`, 29/12/2026)

| Hướng (Tầng) | Nhãn kiểm chứng hiện tại | Căn cứ chính & giới hạn trung thực |
| :--- | :--- | :--- |
| **`G1`** (T1 · Ưu tiên #1, **giữ ở `D4`**) | **`Narrowed / Held in D4 (S30, single-reviewer)`** | Sau `S30` ([FINAL.md](../FINAL.md)): có tiền lệ từng phần rất gần (`P13` balanced acc `+0.9/+1.0 pp`, `P50 v2` chọn `L2` 2 bước, `P59` *Boundary Mass*, `P60` Marchenko & Somov, `P61`–`P67`) và phép tính `ImageNet-X` (`P68-C1`: `99.9999%` `W=0` ở `m=4`, 1.000 lớp). Còn thiếu bằng chứng `A != B` tại $K \le 100$, `O3` Bitterwolf bị chặn PDF, và ký duyệt `L4` ([DELEGATES.md §3.1](../.tmb/DELEGATES.md#31-focused-l4-second-reader-package-for-g1-pre-d45-gate)). |
| **`G6`** (T2 · Thay thế #1) | **`Verified absent (L1+L2+L3, single-reviewer)`** | `P27`, `P28`, `P30`, `P31`, `P44`, `P45` đã kiểm PDF; `S28-3` chỉ 2 bài (`P27`, `P30`). Còn thiếu `L4` và duyệt §7. |
| **`G7`** (T2 · Đồng #1, **đã thu hẹp**) | **`Verified absent — Narrowed (L1+L2+L3, single-reviewer)`** | Sau kiểm L2 **`P54-C1`**, bỏ tuyên bố *"chưa ai kiểm `C100-C` / `minority recall` / `gating`"*. Khoảng trống hẹp lại ở: **cổng mô hình `Adapt-vs-Keep-vs-Reset` + `ECE` + single `worst-class`/`bottom-5%` recall + `SigLIP` + đủ 19 loại nhiễu hỗn hợp**. Còn thiếu `L4` và duyệt §7. |
| **`G9`** (T2 · Sơ bộ `S29`/`S30`) | **`Partially verified / Preliminary`** | `P55`–`P58` đã kiểm PDF (`LipCache` nhắc `CIFAR-100` 2 lần như *future work*); `S30` (`P70-C1`) đã tách cơ chế `DeepCache` (MobiCom'18), `Semantic Memory` (`2112.02644`), `RetrievalGuard` (ICML'22). Vẫn cần rà đối chứng đầy đủ, EGM, `L4` và §7. |
| **`XG01`** (T3 · Cục bộ / Hoãn) | **`Partially verified / Blocked`** | Bị chặn bởi `O2` (*Certified Stopping*, ICLR 2027 trên OpenReview) và thiếu `runs.csv`/`X1_X2.html`. |

## 5. Cập nhật kiểm toán ngày 28–29/12/2026 (`S30` & Đính chính nguồn gốc)

1. **Vá đủ 5 lỗi nguồn phát hiện bởi [FINAL.md §6.2](../FINAL.md#62-những-khác-biệt-giữa-sổ-bản-dán-và-nguồn-gốc):** Đã sửa `P06-C1` (min cột tăng `44% -> 55%` trong khi `phones` tụt `-15 pp`), `P13-C1` (thêm `balanced accuracy` `+0.9/+1.0 pp`), `P22-C1` (`Fanfei Li` / PMLR `li25aw` + `latex/references.bib`), `P32-C1` (Bảng 18 tr. 20 cho `7/8` SigLIP), và `P50-C1` (`arXiv:2610.06846v2`, 27 tr., quy tắc 2 bước chọn `L2`).
2. **Bổ sung `S30` (`P59-C1`–`P70-C1`, nâng [evidence.csv](evidence.csv) lên 81 dòng):** Đã ghi đủ 3 vòng OpenAlex (`970 -> 97` ID), 12 dòng đối chứng mới, mã nguồn DP `ImageNet-X`, và rào cản `O3` trong [source-search-history.md](../logs/source-search-history.md). Bốn bài từng là `NO_PDF` ngày 27/12 (`P14`, `P17`, `P22`, `P24`) đã có bản đối chiếu arXiv công khai trong `FINAL.md` §6.3.
3. **Đồng bộ PDF:** Cả 4 tệp PDF (`latex/main_vi.pdf`, `latex/main.pdf`, `latex/research_gap_report_vi.pdf`, `latex/research_gap_report_en.pdf`) đều đã được cập nhật toàn bộ đính chính `P06`/`P13`/`P22`/`P50 v2`/`P54`/`P55` và biên dịch sạch (`0` lỗi lint, `0` lỗi BibTeX). Vẫn chưa chạy bất kỳ thí nghiệm GPU/CPU nào và chưa có ký duyệt `L4`.
