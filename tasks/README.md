# Quy tắc quản lý phiên bản trong `tasks/`

Toàn bộ thư mục `tasks/` nằm trong `.gitignore` (chỉ lưu local, không push lên repo chung).

## 1. Quy ước đặt tên folder

- Mỗi đợt làm việc / bản `update` mới tạo một thư mục riêng theo ngày tháng: `tasks/taskDDMM/` (ví dụ: `tasks/task2512/`).
- Nếu phát sinh từ 2 đợt trong cùng một ngày, thêm hậu tố thứ tự: `tasks/taskDDMM_2/`, `tasks/taskDDMM_3/`, ...
- **Không ghi đè lên folder cũ** để giữ nguyên lịch sử đối chiếu (đặc biệt các file PDF đã highlight và note thủ công).

## 2. Cấu trúc bắt buộc khi tạo `taskDDMM` mới

Mỗi folder `tasks/taskDDMM/` mới phải có một file `README.md` ngắn ghi rõ 5 mục:

1. **Loại bản:** chọn rõ một trong các loại: `bản khởi tạo` / `bản bổ sung` / `bản chỉnh sửa` / `bản update` / `bản chốt chính thức`.
2. **Liên kết bản trước:** ghi rõ tiếp nối từ folder nào (ví dụ `tasks/task2512/`).
3. **Vấn đề ở bản trước & lý do tạo bản mới:** bản cũ thiếu gì, sai gì, hoặc có yêu cầu mới nào dẫn tới việc tách folder mới.
4. **Thay đổi chính:** danh sách file tạo mới / sửa / xóa / giữ nguyên (ghi chú rõ nếu PDF đã có native highlight annotation).
5. **Phần tiếp theo:** bước kế tiếp cần đọc, kiểm chứng hoặc thực hiện.

## 3. Lưu ý khi build LaTeX

- Nếu muốn sửa file `.tex` và compile lại mà giữ bản PDF đã highlight ở đợt trước: copy `.tex` sang `taskDDMM` mới rồi mới compile, tránh ghi đè file PDF cũ đã có annotation.
- Sau khi compile, xóa các file tạm (`.aux`, `.log`, `.out`, `.toc`, `.fls`, `.fdb_latexmk`, `.synctex.gz`, `.xdv`).

## 4. Danh sách task hiện có

- `tasks/task2512/` — `bản khởi tạo` (25/12/2026): bản đọc cá nhân đầu tiên (`plan_tducn.pdf` EN có 11 highlight ở trang 4), nguồn `plan_tducn_en.tex`, bản đồ tương tác `vlm_failure_modes_map.html`, và `roadmap_tducn.md`.
- [tasks/task2612](task2612/README.md) — bản bổ sung (26/12/2026). Bản ghi 17 mục, review XG01–XG05 theo paper gốc, evidence, search log và kiểm tra số học. Đọc tiếp từ task2512.
- [tasks/task2612_2](task2612_2/README.md) — bản bổ sung cùng ngày 26/12/2026. Nguyên văn 5 tin nhắn, bối cảnh và danh sách 90 lượt hỏi kèm số dòng.
- [tasks/task2612_3](task2612_3/README.md) — bản bổ sung ngày 26/12/2026. Định nghĩa research gap, ví dụ X1 × X2, phân tích năm hướng và đoạn mẫu cho đề cương.
- [tasks/task2712](task2712/README.md) — `bản update` (27/12/2026). Tổng kết toàn bộ lượt `S27`–`S29` (69 dòng `evidence.csv`), phản biện EGM Goldfish, báo cáo học thuật song ngữ, review `TAO.md` -> `REVIEW_TAO.md`, tái cấu trúc RQ-first `main.pdf`/`main_vi.pdf` (25 tr., bảng đủ `G1`–`G9`), đồng bộ tài liệu repo và luận giải chọn hướng D5 tại `D5_reason.md`.
- *Lưu ý mốc 28–29/12/2026 (`S30`):* Bản bàn giao phản biện mới nhất [FINAL.md](../FINAL.md) (nâng sổ chính lên 81 dòng `P01-C1`–`P70-C1`, giữ `G1` ở `D4`, kèm gói `L4` tại [.tmb/DELEGATES.md §3.1](../.tmb/DELEGATES.md#31-focused-l4-second-reader-package-for-g1-pre-d45-gate)) nằm trực tiếp ở thư mục gốc của kho chung (xem nhật ký tổng hợp tại [daily.md](../daily.md)).
