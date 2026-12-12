# Định hình bài toán — Nhóm 07, đề 20

Tài liệu này chốt giai đoạn 1 (phát biểu bài toán) của vòng đời học máy NT120, theo framing canvas 6 ô. Nhóm cần thống nhất tài liệu này trước khi chạy BigQuery hay sửa notebook.

## 1. Phát biểu trong một câu

> **Mỗi 5 phút, dự báo phân vị 83,3% của tải CPU cả cell sau 10 phút, để quyết định cần bật bao nhiêu khối năng lực (node) cho cell đó, sao cho tổng chi phí cấp thiếu (phạt gấp 5 lần) và cấp thừa là nhỏ nhất.**

Tên đề tài đề xuất: *Dự báo tải ngắn hạn trên Google Borg 2019 để co giãn năng lực cụm máy, có tính đến độ trễ khởi tạo.*

## 2. Vì sao phát biểu lại

Notebook hiện giả định "tải tổng của một cell đại diện cho tải của một dịch vụ cần auto-scale" (mục 1.2, giả định 1). Giả định này yếu, vì:

- Một cell có khoảng 10.000 máy và hàng nghìn job của nhiều người dùng. Tải tổng của cell không có hình dạng của một dịch vụ riêng lẻ: nó mượt hơn nhiều, vì các dịch vụ bù trừ cho nhau.
- Giảng viên dễ hỏi: "Dịch vụ nào? Instance của dịch vụ nào?". Hiện nhóm không trả lời được từ dữ liệu.

Dữ liệu thực ra khớp với một quyết định khác, có thật trong vận hành đám mây: **co giãn năng lực của cả cụm máy**. Ví dụ là Kubernetes Cluster Autoscaler, bật và tắt node theo tải của cả cụm (khác với HPA, vốn co giãn pod của một dịch vụ), hay việc bật và tắt máy vật lý để tiết kiệm điện. Node mới mất vài phút mới sẵn sàng, nên độ trễ h = 10 phút là hợp lý.

**Phần không đổi:** dữ liệu, code, mô hình, hàm chi phí và kết quả (giảm 17,5% chi phí so với Reactive ở cell e, thắng 8/8 cell). Chỉ cách diễn giải "instance" thay đổi: **1 instance = 1 khối năng lực** có dung lượng C.

## 3. Framing canvas 6 ô

| Ô | Nội dung | Ghi chú |
|---|---|---|
| **1. Quyết định** | Tại chu kỳ t, chọn số khối năng lực n(t+h) sẽ bật cho cell, có hiệu lực tại t+h. | Người ra quyết định: đội vận hành cụm (SRE, capacity planner). Mô hình chỉ đề xuất; con người sở hữu chính sách. |
| **2. Đơn vị dự đoán** | Một cell × một chu kỳ 5 phút. | 8 cell a–h, mỗi cell khoảng 8.350 chu kỳ (29 ngày). |
| **3. Nhãn** | d(t+h) = CPU trung bình đã dùng của cell trong chu kỳ t+h (chuẩn hóa MinMax, theo Rossi). Số khối thực sự cần: m = ⌈d / C⌉. | Nhãn là **usage**, không phải nhu cầu: khi quá tải, usage bị chặn ở dung lượng. Ghi vào hạn chế. |
| **4. Đặc trưng** | Chỉ dùng dữ liệu đến t: trễ d(t)…d(t−11); cùng giờ hôm qua d(t+h−288); thống kê trượt 1 giờ và 3 giờ; độ dốc; giờ trong ngày (sin/cos). | Không đặc trưng nào nhìn tương lai (notebook mục 4.2). |
| **5. Tầm dự báo** | h = 2 chu kỳ = 10 phút, bằng độ trễ bật một khối năng lực. | Độ nhạy: lưới W × h (notebook mục 7.2). Mọi chính sách, kể cả Reactive, chịu cùng độ trễ h. |
| **6. Hồ sơ lỗi** | Cấp thiếu đắt gấp W = 5 lần cấp thừa. Chi phí mỗi chu kỳ: L = 5·max(0, m − n) + max(0, n − m). Mức dự báo tối ưu là phân vị τ = W/(W+1) ≈ 0,833. | Thước đo chính là tổng chi phí L trên tập test. Thước đo phụ là số chu kỳ cấp thiếu (M2). |

### Tiêu chí chốt trước khi huấn luyện (giữ nguyên như notebook)

| Mã | Mục tiêu | Ngưỡng |
|---|---|---|
| M0 | Dữ liệu đủ điều kiện dự báo | Tỉ lệ thiếu ≤ 1%, ACF(1) ≥ 0,5, skill của Naive tại h ≥ 0,2 |
| M1 | Mô hình tốt nhất thắng chính sách không học máy tốt nhất | Giảm chi phí ≥ 10% |
| M2 | Không thắng bằng cách cấp thiếu nhiều hơn | Số chu kỳ cấp thiếu ≤ của Reactive |
| M3 | Kết luận bền vững | ≥ 6/8 cell và ≥ 6/9 ô của lưới W × h |

## 4. Giai đoạn 5–6: triển khai và giám sát (hiện còn thiếu)

**Triển khai** (mô tả, không cần chạy thật):

- Mô hình đề xuất n(t+h). Bộ điều khiển áp thêm ba ràng buộc: mức tối thiểu n_min, mức tối đa n_max, và số khối thay đổi tối đa mỗi chu kỳ (tránh dao động).
- Đội vận hành chọn W (giá của một lần cấp thiếu so với cấp thừa), không phải người làm mô hình.
- Phương án dự phòng: khi mô hình lỗi hoặc thiếu dữ liệu đầu vào, quay về chính sách Reactive.

**Giám sát:**

- Mỗi ngày đo **độ phủ**: tỉ lệ chu kỳ mà tải thật không vượt dự báo. Độ phủ nên gần τ = 0,833.
- Nếu độ phủ trượt 1 ngày tụt dưới một ngưỡng (ví dụ 0,75) thì huấn luyện lại; nếu vẫn thấp thì chuyển sang Reactive.
- Minh họa bằng cell d, nơi tải tụt mạnh quanh ngày 19/05.

## 5. Phạm vi: dữ liệu này cho phép và không cho phép kết luận gì

**Được kết luận:**

- Dự báo phân vị có giảm chi phí co giãn năng lực cụm so với cách phản ứng hay không, khi mọi chính sách chịu cùng độ trễ.
- Kết quả có giữ được trên 8 cell với đặc điểm rất khác nhau hay không.

**Không được kết luận:**

- Số core hay số tiền tiết kiệm thật (đơn vị đã MinMax).
- Hành vi auto-scale của một dịch vụ riêng lẻ (HPA của một ứng dụng).
- Nhu cầu thật lúc quá tải (usage bị chặn).
- Mọi thứ ngoài 8 cell của Google trong tháng 5/2019.

## 6. Những chỗ cần sửa trong notebook

| Mục | Sửa gì |
|---|---|
| Tiêu đề | "auto-scaling" → "co giãn năng lực cụm máy (auto-scaling mức cụm)" |
| 1.1 | Thêm một đoạn: phân biệt co giãn mức dịch vụ (HPA) với co giãn mức cụm (Cluster Autoscaler); đồ án thuộc loại thứ hai. |
| 1.2 | "số instance" → "số khối năng lực"; thay giả định 1 bằng: "Bài toán là co giãn năng lực của cả cell; mỗi khối năng lực có dung lượng C". |
| 1.4 | Thêm các ý "không được kết luận" ở mục 5 trên. |
| 7 hoặc 8 | Thêm mục ngắn về triển khai và giám sát (mục 4 trên), kèm hình độ phủ trượt của cell d. |

## 7. Câu hỏi nhóm cần thống nhất

1. Đồng ý đổi cách diễn giải sang co giãn năng lực cụm? (Nếu không, phải giữ giả định 1 và giải thích được vì sao.)
2. Giữ W = 5 làm mặc định? Lý do hiện tại: theo Kamouni [1] và đồ án v1. Nên nói thêm W do đội vận hành chọn, và lưới W × h cho thấy kết luận có đổi theo W hay không.
3. Ai sửa mục 1 (Hậu) và ai thêm mục triển khai, giám sát?
