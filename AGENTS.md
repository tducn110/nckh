# Reading & Explanation Rules (`nckh`)

Quy tắc bắt buộc khi phân tích, highlight và giải thích tài liệu tiếng Anh trong dự án này.

## 1. Quy trình highlight và giải thích khi đọc tài liệu tiếng Anh

1. **Highlight trước, giải thích sau:** khi user yêu cầu highlight trên PDF/tài liệu, thêm highlight trực tiếp trước rồi mới trình bày giải thích.
2. **Hiểu đúng ngữ cảnh "skim" (đọc lướt):** user đọc lướt tài liệu tiếng Anh không đồng nghĩa với việc hiểu sai tư duy kỹ thuật, mà do vốn tiếng Anh chưa vững nên dễ bỏ qua (*skip*) các từ/cụm từ mang tải nghĩa quyết định (ví dụ: `prespecified`, `abstention`, `source-aware`, `learned transforms`).
3. **Cách phân tích đúng mục tiêu skim:**
   - Chỉ rõ **từ/cụm từ nào dễ bị skip khi skim** và **nghĩa chính xác của từ đó trong câu** (từ điển ngữ cảnh + vai trò kỹ thuật).
   - Không tự dựng cột *"Dễ hiểu lầm thành..."* hay giả định user đang nghĩ sai.

## 2. Quy tắc giữ nguyên thuật ngữ chuẩn

- **Không dịch thuật ngữ kỹ thuật chuẩn sang tiếng Việt.** Khi giải thích cơ chế hoặc lấy ví dụ, chèn trực tiếp thuật ngữ tiếng Anh chuẩn vào câu tiếng Việt để hình thành tiêu chuẩn từ vựng chung.
  - Ví dụ đúng: *"Nếu thực hiện `data augmentation` (nhân bản, xoay nghiêng/xoay dọc ảnh) rồi mới chia tập, ảnh gốc nằm ở `train` còn bản biến đổi nằm ở `test` -> gây `data leakage`."*
  - Ví dụ sai: dịch cứng thành *"tăng cường dữ liệu"*, *"rò rỉ dữ liệu"* mà bỏ mất thuật ngữ chuẩn.
- Giữ nguyên các thuật ngữ cốt lõi trong dự án: `prediction unit`, `prespecified boundary`, `closed-vocabulary`, `valid labelled images`, `abstention` / `rejection`, `automatic coverage`, `conditional error` (`error among accepted cases`), `source-aware split`, `writer-disjoint split`, `learned transforms`, `data augmentation`, `duplicate checks`, `data leakage`, `worst-class recall`, `tie-breaking`, `OOD` (`out-of-distribution`), `ECE`.

## 3. Quy tắc diễn đạt — Cấm dựng giả định sai (Strawman / Unprompted Negation)

- **Không dùng mẫu câu đối lập *"không nằm ở X mà ở Y"* hoặc *"không phải A mà là B"*** khi prompt của user không hề có biểu hiện hiểu sai hay khẳng định X/A.
- **Chỉ trích dẫn và sửa lỗi** khi prompt của user thực sự chứa phát biểu sai hoặc hiểu nhầm rõ ràng.
- Khi không có lỗi để sửa, trình bày trực tiếp và trung tính theo cấu trúc liệt kê:
  - *"Hiện tại tồn tại 3 vấn đề như sau: (1) ..., (2) ..., (3) ..."*
