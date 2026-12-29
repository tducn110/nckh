1. Research gap :
- Chốt các câu hỏi nghiên cứu cụ thể : hiện tại chưa có 
-  đọc các paper liên quan và ghi vào bảng : mỗi class có bao nhiêu mẫu test và có các lỗi gì liên quan đến mẫu và kết quả thực nghiệm đáng quan tâm không ? 
- từ những bài báo có liên quan đến lĩnh vực đang nghiên cứu, việc những paper khác ít nhiều sẽ đã từng làm rồi thì kết quả nghiên cứu có thực sự trả về  được câu trả lời thoã đáng không nó là thiếu hụt hay giới hạn của nghiên cứu 
- Viết gap thành phrase : " Các Nghiên cứu hiện có chưa cung cấp đủ bằng chứng về  [ cái gì đấy ], do [ các prove thiếu hụt cụ thể ] khiến cho câu hỏi nghiên cứu và kết quả kết luận đưa ra chưa được chứng minh bao quát 
EX: “Các nghiên cứu báo cáo hiệu năng tổng thể, nhưng chưa cho thấy worst-class recall có ổn định khi số mẫu test của từng class nhỏ hay không; vì vậy độ tin cậy của kết quả trên class ít mẫu vẫn chưa rõ.” Đây mới là một gap ứng viên; cần đối chiếu với các paper thực tế trước khi kết luận nó tồn tại.

---
TOPIC: 
tình trạng hiện tại : về câu hỏi nghiên cứu : 

-
Có thể  đơn giản hoá quy trình nhận diện ảnh có nhãn bằng cách lựa chọn và kết hợp các phương pháp hiện có trong khi vẫn duy trì hiệu năng nhận diện ở mức chấp nhận được hay không ?

hoặc : 

Trong các phương pháp hiện có phương pháp hoặc cách kết hợp nào cải thiện hiệu năng nhận diện ảnh có nhãn đặc biệt trên các lớp khó nhận diện ? 

----
tiếp tục đến chương 3, chủ đề 1: từ số hoá vật lý đến học đặc trưng bằng backprpagations 

Ảnh vật lý
   ↓ số hóa: đo sáng, lấy mẫu thành pixel/bit
P01 · Máy tính nhận được ảnh dưới dạng dữ liệu
   ↓ biểu diễn: chọn pixel đơn, cặp pixel, vùng, nét...
P02 · Dùng ví dụ có nhãn để lập bảng điểm cho từng ký tự
   ↓ đặc trưng qua nhiều vị trí và tầng
P04 · Neocognitron tự học bộ phát hiện nét/mẫu, chịu dịch chuyển
   ↓ học có giám sát bằng lỗi dự đoán
P03 · Backpropagation cập nhật CNN để dự đoán nhãn chữ số

p01: máy tính nhận ảnh ntn, Scanner đo độ sáng ở từng ô rồi biến kết quả thành bit, Paper được state lên nói về việc đưa ảnh vào máy và xử lý ảnh 
p02: khi đã có ảnh trong máy làm sao để gắn nhãn cho nó L 
người thiết kế chia cảm biến thành các nhóm, lúc dạy chữ I, hệ thống ghi các trạng thái cảm biến nào đi cùng nhãn I, lúc nhận diện thì cộng điểm cho nhãn : phân loại có giám sát, nhưng đặc trưng và bảng tra cứu do con người thiết kế : ( cần context kĩ hơn )
p04: có thể để  mạng tự hình thành bộ phát hiện nét / mẫu không ? : Các Tầng S/C học và kết hợp phản hồi đặc trưng ở nhiều vị trí để bớt nhạy với dịch chuyển, p04 là đặc trưng tự tổ chức chưa dùng backpropagation và chưa phải bằng chứng accuracy phân loại trên một tập test độc lập 
p04: nếu biết nhãn đúng có thể dùng lỗi dự đoán để học đặc trưng không ? : 
Có Backpropagation truyền lỗi ngược qua mạng để cập nhật trọng số, CNN học các bộ lọc để  dùng cục bộ chung qua nhiều vị trí rồi dự đoán nhãn chữ số,

--> pipeline cow banr laf : Cách học đăc trưng rồi đến học đặc trưng có giám sát bằng backpropagation 