# Đọc tiếp ngày 26/12/2026 · Năm research gap về nén và chọn classifier

**Loại bản** · Bản bổ sung cá nhân, lưu local. Ngày 26/12/2026, thứ Bảy.

**Bản trước** · [task2512](../task2512/README.md) ngày 25/12/2026. Giữ nguyên [PDF cũ](../task2512/plan_tducn.pdf) gồm 20 trang và 11 native highlight annotations ở trang 4, nguồn LaTeX, HTML và roadmap.

**Lý do bổ sung** · Hôm qua nhóm rà G1–G8 về lựa chọn mô hình và VLM. Hôm nay có thêm năm câu hỏi X1 × X2, cần kiểm tiền lệ, điều kiện áp dụng và giá trị trên lô mới. Dùng mã XG01–XG05 lần lượt cho G01–G05 trong bản bàn để giữ nguyên ID cũ.

## Đọc từ đâu nếu chưa đọc hôm qua?

1. Mở [roadmap 25/12](../task2512/roadmap_tducn.md), mục 0. Đọc trang 4 PDF cũ để nắm prediction unit, sau đó [ví dụ phone recall](../../topics/02_datasets_and_evaluation/datasets.md). Ghi lại vì sao giảm overall error vẫn có thể làm hỏng một lớp.
2. Mở [review hôm nay](review.md), đọc bảng đầu và mục 1–2. Phần này phân biệt VIBES có trong repo với số X1 × X2 được kể lại. Đọc mục 3 với ví dụ 1/19 và 1/20, sau đó đến mục 5 về trường hợp thứ tự không thể đổi kết quả.
3. Khi cần đối chiếu, đọc [Pareto Testing, Eq.8–9](https://arxiv.org/pdf/2210.07913#page=7), [SqueezeFit, Table 1](https://arxiv.org/pdf/1812.02768#page=18) và [NUCS, Tables 2–3](https://arxiv.org/pdf/2504.13234#page=8). Quay về mục 4–8 để chọn phép kiểm và điều kiện dừng.

## Thay đổi chính

| File mới | Nội dung |
|---|---|
| [thao-luan.md](thao-luan.md) | Bản ghi biên tập 17 mục của trao đổi ban đầu, gồm số liệu được cung cấp, phân công và lịch dự kiến |
| [review.md](review.md) | Đối chiếu từng gap, trường hợp áp dụng, phản ví dụ, lựa chọn thay thế, phép kiểm và quyết định |
| [evidence.csv](evidence.csv) | 25 dòng trích từ 24 công trình, tách giới hạn theo nguồn và nhận xét độc lập |
| [search.md](search.md) | Truy vấn thực chạy, đường dẫn PDF gốc, truy vết citation, nguồn truy cập hạn chế |
| [check.py](check.py) | Kiểm số học, VIBES và phản ví dụ nhỏ cho năm hướng. Từ root chạy `python3 tasks/task2612/check.py` |
| [README.md](README.md) | Điểm vào bản bổ sung |

Chỉ nối thêm mục vào [danh sách task](../README.md) và [daily.md](../../daily.md). Không xóa file. Bảng evidence và search ở đây là phần bổ sung cá nhân, tách riêng các claim chưa được second reader kiểm. Không thay đổi roadmap chung hoặc giao việc cho thành viên.

## Phần tiếp theo

- [ ] Đối chiếu nguồn X1 × X2 khi có trong repo, đặc biệt thứ tự query, nhãn đã mở, mẫu số lớp và 2 cặp ở ngưỡng 5 pp.
- [ ] Chọn bối cảnh có trần byte, số lần sử dụng và giá nhãn xác định được. Nếu nhãn có sẵn, ưu tiên lợi ích về quyết định và chi phí xử lý.
- [ ] Kiểm toàn văn Certified Stopping, hoàn tất kiểm citation và phản biện độc lập trước khi xét [D4.5](../../.tmb/PLAN.md). Chưa chốt novelty hay chạy thí nghiệm model.
