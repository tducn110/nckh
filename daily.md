# Daily Log — 28–29/12/2026 (kèm lưu vết 27/12 & 26/12/2026 bên dưới)

> File ghi chú cá nhân (đã đưa vào `.gitignore`, không push lên repo chung). Bản ngày `25/12/2026` nằm tại [ytd.md](ytd.md).

## Tổng kết ngày 28–29/12/2026 (`S30` · Kiểm toán [FINAL.md](FINAL.md) & Đồng bộ toàn bộ tài liệu)

1. **Tích hợp bản kiểm toán phản biện [FINAL.md](FINAL.md) (`S30`, 28/12/2026):**
   - Kiểm chứng độc lập toàn bộ toán học, liên kết (`194` link, `0` lỗi) và thuật toán quy hoạch động bitmask 39 dòng trên `ImageNet-X` (§3.7, đối chiếu vét cạn khớp 100%, chạy 1.000 lớp mất `0.21s`).
   - Ghi nhận và vá đủ 5 đính chính quan trọng vào hồ sơ gốc: `P06-C1` (`worst-class recall` toàn cột tăng `44% -> 55%` trong khi `phones` tụt `-15 pp`), `P13-C1` (`balanced accuracy` `-2.7/-3.4 pp` thu hẹp khoảng cách còn `+0.9/+1.0 pp`), `P22-C1` (`Fanfei Li` / PMLR `li25aw` + `latex/references.bib`), `P32-C1` (Bảng 18 tr. 20 cho `7/8` SigLIP), và `P50-C1` (`arXiv:2610.06846v2` 27 tr., quy tắc 2 bước chọn `L2`).
   - Ghi lượt truy vấn **`S30`** vào [logs/source-search-history.md](logs/source-search-history.md) (3 vòng OpenAlex `970 -> 97` ID + rào cản `O3` Bitterwolf) và thêm 12 dòng **`P59-C1`–`P70-C1`** vào [notes/evidence.csv](notes/evidence.csv) (nâng lên **81 dòng xác thực**).
2. **Chốt quyền sở hữu một nguồn chuẩn (`Single Source of Truth`) & Gói `L4`:**
   - Cập nhật đồng bộ toàn bộ tài liệu sống trong kho: [.tmb/LAYOUT.md](.tmb/LAYOUT.md), [.tmb/ROADMAP.md](.tmb/ROADMAP.md), [.tmb/PLAN.md](.tmb/PLAN.md) (`Deviations`), [README.md](README.md), [READING.md](READING.md) (53 tệp), [D5_reason.md](D5_reason.md), [PLAN1.md](PLAN1.md), [notes/verification-audit.md](notes/verification-audit.md), [latex/REVIEW_TAO.md](latex/REVIEW_TAO.md), [research-pathways.md](topics/03_model_selection_and_research_gaps/research-pathways.md), [gap-synthesis.md](topics/03_model_selection_and_research_gaps/gap-synthesis.md), và [gaps.md](topics/03_model_selection_and_research_gaps/gaps.md) — thống nhất [FINAL.md](FINAL.md) là tài liệu chủ quản cổng `D4.5` (*giữ `G1` ở `D4` chờ kiểm `A != B` tại $K \le 100$ và `L4`*).
   - Lập gói kiểm toán `L4` gọn 5 mục (~30–45 phút) tại [.tmb/DELEGATES.md §3.1](.tmb/DELEGATES.md#31-focused-l4-second-reader-package-for-g1-pre-d45-gate) cho `second reader` người thật (`tducn`/`Tony`/`Ân`).
   - Bổ sung các trích dẫn `S30` vào [latex/references.bib](latex/references.bib) (`72` mục), cập nhật đồng bộ và biên dịch lại + Visual QA cả 4 báo cáo PDF ([main_vi.pdf](latex/main_vi.pdf), [main.pdf](latex/main.pdf), [research_gap_report_vi.pdf](latex/research_gap_report_vi.pdf), [research_gap_report_en.pdf](latex/research_gap_report_en.pdf)). Vẫn `0` thí nghiệm GPU/CPU chạy và `D4.5` đang chờ `L4`.

---

## Tổng kết ngày 27/12/2026

Xem bản tổng hợp chi tiết đầy đủ tại [tasks/task2712/README.md](tasks/task2712/README.md). Các mốc hoàn thành chính trong ngày:

1. **Kiểm toán `S27` & `S28` (`notes/evidence.csv` lên 65 dòng xác thực `P01-C1`–`P54-C1`):**
   - Xác thực 4 bảng sơ cấp `D3.1`–`D3.4` (`1203.1513`, `1512.03385`, `2201.03545`, `2304.07193`) và kiểm toàn văn các bài phản chứng `G6`/`G7`/`G4`/`G3` (`SCRC`, `Kandinsky CP`, `CLIPTTA`, `TTABC`, `2503.18258`, `RCAP`, `2610.06846`, TMLR'25 `2307.08187` & `2507.07780`).
   - Dùng plugin `scientific-literature` (`OpenAlex` + `arXiv`) mở và kiểm toán toàn văn PDF chính thức ICLR 2026 **`L-TTA`** (`P53-C1`, 39 tr., gỡ chặn cựu `O1` cho `G7`) + `arXiv:2612.32927` (`P54-C1`), chỉ còn `O2` (*Certified Stopping*, ICLR 2027) bị cổng OpenReview cho Tier 3 `XG01`.
2. **Phản biện EGM Goldfish & Báo cáo học thuật song ngữ:**
   - Hoàn tất phản biện 3-agent EGM Goldfish và sửa toàn bộ lỗi thiết kế/truy vết/đọc hiểu trên [research-pathways.md](topics/03_model_selection_and_research_gaps/research-pathways.md).
   - Biên soạn, compile và Visual QA bộ Báo cáo Research Gap học thuật kèm BibTeX 57 mục: [research_gap_report_en.pdf](latex/research_gap_report_en.pdf) (12 tr.) và [research_gap_report_vi.pdf](latex/research_gap_report_vi.pdf) (12 tr.).
3. **Review `TAO.md` & Tái cấu trúc `main` theo logic `RQ-first`:**
   - Lập [latex/REVIEW_TAO.md](latex/REVIEW_TAO.md) đối chiếu [latex/TAO.md](latex/TAO.md) với 6 cụm RQ trong repo và chuẩn hóa phễu tìm kiếm 5 tầng + `Snowballing` 2 chiều.
   - Tái cấu trúc song song 1-đối-1 [latex/main_vi.tex](latex/main_vi.tex) ([main_vi.pdf](latex/main_vi.pdf), 23 tr.) và [latex/main.tex](latex/main.tex) ([main.pdf](latex/main.pdf), 23 tr.): 1 `Scoping Question` (Ch. 1), câu hỏi dẫn dắt từng chương nền tảng với Chủ đề 1 theo mạch `P01 -> P02 -> P04b/P04 -> P03` (Ch. 3), 4 hướng độc lập theo khối `Falsifiable RQ -> Tiền lệ -> Gap -> Pilot-0` (Ch. 5), Bảng 6.2 kiểm kê tuần tự đủ cả 15 mã `G1`–`G8` / `H1`–`H2` / `XG01`–`XG05` + khung mẫu `D5` (Ch. 6). Đạt `0` lỗi lint/log/glyph/overfull và đã Visual QA sạch.
4. **Luận giải chọn 1 hướng D5, Bổ sung hướng `G9` (`LipCache`, `S29`) & Đồng bộ toàn bộ tài liệu repo:**
   - Tạo [D5_reason.md](D5_reason.md) ở root: giải thích đầy đủ `G1`–`G9`, khuyến nghị **Hướng A (`G1` · Tier 1 In-Scope #1)** (kèm phương án thay thế Tier 2 là `G6`), đề xuất phương pháp `Rule E` (continuous worst-class loss) + `LOO-CV` trên 8 frozen backbones, làm rõ giá trị & tiền lệ (`0` trùng lặp), và ánh xạ trực tiếp 2 câu hỏi gốc trong `TAO.md` thành 1 `Falsifiable RQ` hợp nhất cho `proposal.md`.
   - Chạy lượt kiểm toán **`S29`** trên 4 PDF sơ cấp (`LipCache` `P55-C1`, `CascadePerturb` `P56-C1`, `GATEKEEPER` `P57-C1`, `Model Stitching` `P58-C1`, nâng `notes/evidence.csv` lên **69 dòng**): đánh giá trung thực tính khả thi và 4 giới hạn nặng của `LipCache`, bổ sung **`G9` (`Hướng E` · Tầng 2 Sơ bộ)** vào `research-pathways.md`, `gap-synthesis.md`, `D5_reason.md`, `latex/main_vi.tex`/`main.tex` (biên dịch lại & Visual QA), `README.md`, `.tmb/PLAN.md`, `.tmb/ROADMAP.md`, `.tmb/LAYOUT.md` và `tasks/task2712/README.md`. Chưa qua `D4.5`, chưa có `second reader` người thật, `0` thí nghiệm chạy.

5. **Bổ sung buổi tối 27/12:** Ghi giải phẫu 3 điểm đứt gãy của `G9` vào [topics/03_model_selection_and_research_gaps/gap-synthesis.md](topics/03_model_selection_and_research_gaps/gap-synthesis.md) §6.5, tạo [READING.md](READING.md) (50 tệp, có Keshav 3-pass / Andrew Ng / `QALMRI` & bảng thứ tự `#01`–`#50`), lập [PLAN1.md](PLAN1.md) và chạy xong kiểm toán số liệu công bố + L1/L2 `synonym` cho đủ 69 dòng tại [notes/verification-audit.md](notes/verification-audit.md) (0 số bịa đặt; sửa lỗi `P54-C1` có `C100-C`/`MinR`/`MRec`/`rate gating` và `P55-C1` có nhắc `CIFAR-100` future work, thu hẹp `G7`).

## Đánh giá sơ bộ tình hình hiện tại (cuối ngày 27/12/2026, 23:15)

**Nhãn nguồn:** [A] = đọc trực tiếp từ file/kết quả lệnh trong phiên này; [C] = suy luận; [D] = khuyến nghị.

### 1. Hiện trạng đã xác nhận [A]

| Hạng mục | Trạng thái | Căn cứ |
| :--- | :--- | :--- |
| Phase nghiên cứu | `D1`–`D2` xong lượt 1 (`2/5`); `D3` mới xong 4 bảng sơ cấp `D3.1`–`D3.4`; `D4` đã sàng 16 mã; `D4.5` **chưa qua**; `D5` **chưa bắt đầu** | [.tmb/ROADMAP.md](.tmb/ROADMAP.md) |
| Bằng chứng | **69 dòng** `P01-C1`–`P58-C1` trong [notes/evidence.csv](notes/evidence.csv) (70 dòng gồm header) + 25+3 dòng cục bộ `E01`–`E25`/`N01`–`N03` chưa vào sổ chung | `wc -l` |
| Thí nghiệm đã chạy | **0** (mọi kết quả là đọc tài liệu + tái tính số học từ bảng đã in) | [D5_reason.md](D5_reason.md) |
| Hướng mở | 5: `G1` (T1), `G6`, `G7`, `G9` (T2), `XG01` (T3). Còn 11 mã đã loại/hoãn/chẩn đoán phụ | [topics/03_model_selection_and_research_gaps/research-pathways.md](topics/03_model_selection_and_research_gaps/research-pathways.md) |
| Khuyến nghị D5 hiện hành | `G1` #1; `G6` phương án T2; `G9` giữ sơ bộ | [D5_reason.md](D5_reason.md) |
| Báo cáo PDF | `main_vi.pdf`/`main.pdf` 25 tr. (mốc `S29`); `research_gap_report_*.pdf` 12 tr. (mốc `S28`, **chưa có `G9`**) | `lint_tex.py` 0 lỗi, log XeLaTeX sạch |
| Phân công người thật | Cả 11 hàng `C1`–`C5`/`R1`–`R6` trong [.tmb/DELEGATES.md](.tmb/DELEGATES.md) vẫn **`Open`**, chưa có `second reader` | `grep` bảng claim |
| Git cục bộ | Thư mục hiện **không phải git repo** (`fatal: not a git repository`); thay đổi hôm nay chưa được commit/push từ máy này | `git rev-parse` |

### 2. Đánh giá [C]

**Điểm mạnh**
1. Chuỗi truy vết tương đối chặt: mỗi con số trong báo cáo lần được về một dòng `evidence.csv` kèm cột `limitation`; truy vấn bảo vệ arXiv (`S27-14`, `S28-3/4`, `S29-5/6`) được ghi lại cả khi trả `0` kết quả.
2. Câu hỏi nghiên cứu đã tách tầng rõ (`Scoping Question` rộng $\to$ từng `Falsifiable RQ` hẹp), giải quyết đúng chỗ mơ hồ ban đầu về `TAO.md`.
3. Mỗi hướng mở đều có `Kill-Gate` định lượng viết trước khi chạy, nên dễ bị bác bỏ sớm với chi phí thấp.
4. `G1` có lợi thế khả thi thực tế: trích đặc trưng 1 lần (~2 giờ 1 GPU), phần chọn mô hình chạy CPU, nằm trong phạm vi Tầng 1 nên không cần xin duyệt §7.

**Rủi ro và điểm yếu cần nhìn thẳng**
1. **Tất cả vẫn là single-reviewer.** `0` thí nghiệm, chưa `second reader` người thật; mọi tuyên bố "0 trùng lặp trực tiếp" thực chất là "chưa tìm thấy trong phạm vi `S1`–`S29`". Bộ lọc title/abstract trên OpenAlex có thể bỏ sót phần thảo luận tie nằm trong thân bài.
2. **Quy mô tài liệu đã vượt xa mức cần để ra quyết định.** 16 mã ứng viên, 5 hướng mở, 25 tr. × 2 ngôn ngữ + 12 tr. × 2 + `READING.md` 347 dòng, trong khi chưa có kết quả thực nghiệm nào. Nguy cơ: tiếp tục đào sâu tài liệu thay vì chốt 1 hướng và chạy `Pilot-0`.
3. **`G9` mới qua 1 lượt `S29`**, chưa đọc `Semantic Memory` (ACM MM'21), `RetrievalGuard` (ICML'22), `DeepCache` (MobiCom'18), chưa qua EGM, chưa có §7. Con số `9.65%`/`7.89 pp` là **tái tính từ số trung bình đã làm tròn 3 chữ số** (sai số ước lượng ±0.1–0.2 pp), không phải log từng ảnh của `LipCache`.
4. **Ba hướng T2/T3 (`G6`, `G7`, `G9`, `XG01`) đều bị chặn bởi thủ tục §7 hoặc dữ liệu thiếu** (`runs.csv`, `X1_X2.html`, `O2`), nên thực tế chỉ `G1` có thể bắt đầu ngay khi có người ký.
5. **Lệch đồng bộ nhỏ:** `research_gap_report_vi/en` dừng ở `S28` (không có `G9`); `latex/TAO.md` và `latex/REVIEW_TAO.md` là ghi chú cá nhân nhưng chưa nằm trong `.gitignore`; `tasks/task2712/README.md` chưa ghi mục `READING.md`.
6. **Lưu ý công cụ:** thanh `70%` trong `ROADMAP.md` đo tiến độ checklist tài liệu, không phải tiến độ nghiên cứu khoa học (thực tế `2/5` phase).

### 3. Khuyến nghị thứ tự việc tiếp theo [D]

1. **Quyết định chính (người thật, ~30 phút họp):** xác nhận `G1` làm hướng D5 duy nhất, hay đổi sang `G6`/`G7`/`G9` kèm ký §7. Đây là điểm nghẽn lớn nhất; không có quyết định này, mọi việc đọc thêm đều có giá trị biên thấp.
2. **Nhận `second reader`:** một người trong `tducn`/`Tony`/`Ân` ghi tên vào [.tmb/DELEGATES.md](.tmb/DELEGATES.md) và kiểm độc lập `P13`–`P20`, `P50` (nếu `G1`).
3. **Chốt $\delta$** (ví dụ `1.5 pp` `test worst-class recall`, cần lý do ứng dụng) trước khi mở test.
4. **Viết `topics/03_model_selection_and_research_gaps/proposal.md` (`D5`)** theo khung 4 khối ở Mục 6.4 của `main_vi.pdf`, ngắn và chỉ cho đúng 1 hướng.
5. **Chỉ sau khi `proposal.md` được duyệt:** chạy kiểm chứng giải tích `Rule B == Rule A` tại $m_{\text{val}}=1$, rồi `Pilot-0` ($m_{\text{val}} \in \{2,4,8\}$) và xuất bảng `per-image predictions`.
6. **Dọn đồng bộ (việc nhỏ, làm khi rảnh):** cập nhật `research_gap_report_*` thêm `G9` hoặc ghi rõ mốc `S28`; thêm `latex/TAO.md`/`latex/REVIEW_TAO.md` vào `.gitignore` nếu không muốn push; khởi tạo hoặc đồng bộ lại git với `tducn110/nckh`.

**Kết luận một dòng:** nền tài liệu đã đủ để quyết định; thứ đang thiếu là **quyết định của người thật, `second reader` và dữ liệu thực nghiệm đầu tiên**, không phải thêm tài liệu.

---

# Daily Log — 26/12/2026

> File ghi chú cá nhân (đã đưa vào `.gitignore`, không push lên repo chung). Bản ngày `25/12/2026` đã chuyển sang [ytd.md](ytd.md).

## 1. Cấu hình VS Code (`1.151.0`) cho Markdown, CSV và Knowledge Graph

- Cập nhật `~/.config/Code/User/settings.json` (giữ nguyên `chat.tools.terminal.autoApprove`):
  - `workbench.editorAssociations["*.md"] = "vscode.markdown.preview.editor"` và `markdown.preview.doubleClickToSwitchToEditor = true` để bấm `.md` mở thẳng Markdown Preview, double-click trong preview chuyển sang source editor tại đúng dòng (Explorer của VS Code chỉ dùng double-click để giữ tab, không tách single-click preview / double-click sửa).
  - Cài `grapecity.gc-excelviewer@4.2.67` và thêm `workbench.editorAssociations["*.csv"] = "gc-excelviewer-csv-editor"` để mở [notes/evidence.csv](notes/evidence.csv) (50 dòng gồm header, 10 cột, dấu `,`, UTF-8) dạng bảng có sort/filter. Ghi nhận: extension này đã có thông báo ngừng bảo trì tích cực.
  - Cài `foam.foam-vscode@0.53.0` và bật `foam.graph.navigateToPreview = true` để click node trên `Foam: Show Graph` mở thẳng preview. Đã kiểm log: `searKing.preview-vscode@2.5.1`, `GrapeCity.gc-excelviewer@4.2.67`, `foam.foam-vscode@0.53.0` đều kích hoạt không lỗi; Foam nạp xong workspace `nckh` trong `288 ms` (`18 notes`, `2 attachments`, `Graph loaded in 7ms`, `Tags loaded in 0ms` vì repo chưa gắn `#tag` / YAML `tags:`).

## 2. Cài đặt và xử lý lỗi `gitnexus` + `repomix`

- Cài vào `~/.local` (trực tiếp trong `PATH`, tránh bị `vite-plus` giấu bin global): `/home/pro/.local/bin/repomix` (`1.19.0`) và `/home/pro/.local/bin/gitnexus` (`1.7.0-rc.1`).
- Xác định nguyên nhân gốc lỗi `HTTP 404` của extension `fts` trên `gitnexus@1.6.12`: từ `2026-12-19`, `extension.ladybugdb.com` chỉ còn lưu `v0.20.0`–`v0.24.0` (đã gỡ `v0.18.x`), nên `@ladybugdb/core@0.18.3` gọi URL `v0.18.1` bị `404`.
- Nâng `gitnexus` lên `1.7.0-rc.1` (`@ladybugdb/core@0.22.0`), cài thành công `fts/libfts.lbug_extension` (`2.3 MB`) và `vector/libvector.lbug_extension` (`1.1 MB`) vào `~/.lbdb/extension/0.22.0/linux_amd64/`, xóa thư mục trống cũ `~/.lbdb/extension/0.18.1/`.
- Chạy `gitnexus embeddings install` (CPU mode): cài `@huggingface/transformers@^4.1.0` và `onnxruntime-node@^1.24.0` vào `~/.gitnexus/embedding-runtime` (`43 packages`).
- Xác minh `vendor/leiden` chỉ gồm JS thuần (`index.cjs`, `utils.cjs`); 11 grammar `tree-sitter-*` trong `node_modules` (`tree-sitter-c-sharp` dạng ESM) và 7 grammar trong `vendor/` đều load OK.
- Kiểm chứng thực chạy:
  - `repomix` đóng gói repo tạm 3 file -> `repomix-out.xml` (`529 tokens`, `2,288 bytes`, security check OK).
  - `gitnexus doctor` xanh toàn bộ (`Graph store`, `Full-text search`, `VECTOR extension`, `local embeddings supported`).
  - `gitnexus analyze --embeddings` trên repo tạm: `50.3s` (gồm tải model lần đầu), `12 nodes | 21 edges | 2 clusters | 1 flows`, `embeddings: 5`, `Search indexes ready`, `Indexing completed embeddings`.
  - `gitnexus serve` (`GET /api/repos` HTTP `200`, `POST /api/mcp` Streamable HTTP JSON-RPC hợp lệ) và stdio MCP (`initialize` trả `serverInfo: gitnexus 1.7.0-rc.1`). Đã xóa sạch repo tạm và registry.

## 3. Gắn MCP `gitnexus` cho Codex và Antigravity

- Chạy `gitnexus setup --coding-agent codex,antigravity` (có backup config cũ):
  - **Codex**: thêm `[mcp_servers.gitnexus]` trong `~/.codex/config.toml`, tạo `~/.codex/hooks.json` (`PreToolUse`, `PostToolUse`), cài 12 skill ở `~/.agents/skills/`.
  - **Antigravity**: phát hiện `gitnexus setup` ghi vào đường dẫn cũ `~/.gemini/antigravity/mcp_config.json`; đã thêm `gitnexus` vào đúng đường dẫn global `~/.gemini/config/mcp_config.json` và validate JSON hợp lệ.
  - Giữ nguyên chưa chép 12 skill từ `~/.gemini/antigravity/skills/` sang `~/.gemini/config/skills/`, và chưa chép hook `AfterTool` (format Gemini CLI) từ `~/.gemini/settings.json` sang `~/.gemini/config/hooks.json` (khác schema).

## 4. Kiểm tra trực quan UI

- **GitNexus Web UI**: chụp và xem trực quan bằng headless Chrome `158` + Puppeteer tại `http://127.0.0.1:4747/` (`gitnexus-home.png`, `gitnexus-graph.png`, `gitnexus-canvas.png`). Tự kết nối server, mở đúng canvas đồ thị (`13 nodes | 24 edges`, cây `src/`, `Force Graph` / `Sequential Layout` / `Radial Layout`, `Query`, `Ready`), không có JS `pageerror`, chỉ `404 /favicon.ico`.
- **VS Code desktop**: chưa chụp trực quan được từ CLI (host chạy Ubuntu GNOME Wayland, `grim` báo `compositor doesn't support wlr-screencopy-unstable-v1`, không có `xvfb`).

## 5. Việc cần làm tiếp theo

1. Mở kiểm tra thực tế trên cửa sổ VS Code: `.md` mở thẳng preview + double-click trong preview sang editor, [notes/evidence.csv](notes/evidence.csv) hiển thị dạng bảng, và `Foam: Show Graph`.
2. Gõ `/mcp` trong Antigravity CLI và mở phiên Codex mới để xác nhận runtime nạp MCP `gitnexus`.
3. Khi `npm view gitnexus version` đạt bản stable `>= 1.7.0`, cập nhật bằng `npm install -g --prefix ~/.local gitnexus@latest` (không dùng `sudo`).
4. Quyết định có chép 12 skill `gitnexus-*` sang `~/.gemini/config/skills/` hay đổi `foam.completion.linkFormat` sang `link` (và gắn `#tag` / YAML `tags:` nếu muốn dùng `Tag Explorer`).
5. Tiếp tục các mục nghiên cứu tồn đọng từ [ytd.md](ytd.md): chốt 1 hướng chính trước `D5` (`G1` vs `G6`/`G7`), phân công `second reader` trên [.tmb/DELEGATES.md](.tmb/DELEGATES.md), đọc 4 PDF phản chứng nếu chọn `G6`/`G7`, và đồng bộ local với repo GitHub `tducn110/nckh` (thư mục `.git/` hiện rỗng).

## 6. Đọc tiếp nghiên cứu ngày 26/12/2026

- [Bản bổ sung task2612](tasks/task2612/README.md) nối tiếp [task2512](tasks/task2512/README.md). Giữ nguyên bản đọc hôm qua và các highlight. [Bản ghi 17 mục](tasks/task2612/thao-luan.md) tách khỏi [review năm hướng](tasks/task2612/review.md).
- [Evidence](tasks/task2612/evidence.csv) có 25 dòng từ 24 công trình, kiểm từng phần. [Search log](tasks/task2612/search.md) ghi truy vấn arXiv, truy vết nguồn và giới hạn Scholar/OpenReview.
- [Kiểm tra](tasks/task2612/check.py) xác nhận 12/24 nhóm VIBES có tie, 2/4 nhóm k-NN. Đã kiểm các phản ví dụ nhỏ. Chưa có runs.csv hay X1_X2.html trong repo để kiểm 225 dòng. XG01 giữ ở dạng điều kiện, XG02–03 dùng để giải thích. Chưa qua D4.5, chưa chạy model mới.
