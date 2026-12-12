# Hướng tiếp cận đồ án theo vòng đời học máy

**Đề 20 – Cloud Workload Prediction for Auto-Scaling · Nhóm 07 · NT120.R12**

Tài liệu này đặt đồ án vào **vòng đời 6 giai đoạn** mà môn học dùng làm xương sống (Lecture 02). Mỗi giai đoạn trả lời ba câu hỏi:

- Môn học yêu cầu gì?
- Áp vào bài toán auto-scaling trên Google cluster trace 2019 thì cụ thể là gì?
- Nhóm đã làm đến đâu, còn thiếu gì?

---

## 0. Tóm tắt nhanh

| | |
|---|---|
| **Bài toán đúng nghĩa** | Không phải "dự báo CPU cho chính xác". Bài toán là **quyết định cấp bao nhiêu instance**, có hiệu lực sau độ trễ khởi tạo $h$. Dự báo chỉ là phương tiện. |
| **Dạng học máy** | Hồi quy phân vị trên chuỗi thời gian, có giám sát. Nhãn $d_{t+h}$ tự sinh từ dữ liệu, không cần người gán. |
| **Độ đo chính** | Chi phí cấp phát bất đối xứng (thiếu phạt gấp $W$ lần thừa), **chốt trước khi huấn luyện**. MAE/RMSE chỉ là độ đo phụ. |
| **Cách chia dữ liệu** | Theo thời gian (60/20/20), có khoảng đệm $h$, cộng thêm đánh giá trên nhiều điểm cắt (rolling-origin). Không chia ngẫu nhiên. |
| **Đã xong** | Giai đoạn 1–4 trên chuỗi Rossi et al. (8 cell, đã chuẩn hóa MinMax). Kiểm chứng cấu trúc trace gốc bằng BigQuery (báo cáo dữ liệu trong `bao_cao/`). |
| **Việc chính còn lại** | Tự trích chuỗi từ BigQuery để có đơn vị thật và tách tầng production (phương án A hoặc B). Chạy lại giai đoạn 2–4 trên chuỗi mới. Viết giai đoạn 5–6 ở mức định hướng. |

---

## 1. Khung môn học: 6 giai đoạn, 2 pipeline

```text
 ┌──────────────┐   ┌──────────────┐   ┌──────────────┐   ┌──────────────┐   ┌──────────────┐   ┌──────────────┐
 │ 1. Phát biểu │──▶│ 2. Chuẩn bị  │──▶│ 3. Huấn luyện│──▶│ 4. Đánh giá  │──▶│ 5. Triển khai│──▶│ 6. Giám sát  │
 │    bài toán  │   │    dữ liệu   │   │    mô hình   │   │              │   │              │   │              │
 └──────▲───────┘   └──────▲───────┘   └──────────────┘   └──────┬───────┘   └──────────────┘   └──────┬───────┘
        │                  └─── kết quả đánh giá kém thường quay về đây ───┘                           │
        └──────────── drift, dịch vụ mới, tải đổi dạng ─── quay về điểm xuất phát ───────────────────────┘
```

Lecture 02 nhấn mạnh hai ý:

1. Đây là **vòng lặp có phản hồi**, không phải đường thẳng.
2. **Chất lượng dữ liệu là trần của chất lượng mô hình.**

Đồ án của nhóm minh họa đúng ý thứ nhất. Phiên bản 1 dùng mẫu Kaggle, ra chuỗi gần như nhiễu trắng (ACF(1) ≈ 0,04), nên mọi mô hình suy biến thành cấp phát cố định. Đó chính là mũi tên phản hồi từ giai đoạn 4 quay về giai đoạn 2, rồi về giai đoạn 1. Nên kể lại điều này trong báo cáo như một bài học, đừng giấu.

### Ánh xạ giai đoạn ↔ khung mẫu 13 mục ↔ bài giảng

| Giai đoạn | Mục trong notebook khung mẫu | Bài giảng liên quan | Trạng thái |
|---|---|---|---|
| 1. Phát biểu bài toán | 1.1–1.4, 2 | Buổi 2 (framing canvas, chọn metric trước) | ✅ Xong. Nên thêm bảng canvas 6 ô (mục 2 dưới đây). |
| 2. Chuẩn bị dữ liệu | 3.2, 3.3, 4.1–4.4 | Buổi 3 (Pandas, làm sạch), 4 (nguồn dữ liệu, provenance), 5 (EDA, fit/transform) | ⚠️ Xong trên dữ liệu Rossi; chưa có chuỗi tự trích. |
| 3. Huấn luyện | 5.1–5.4 | Buổi 6 (baseline trước), 10 | ✅ Xong. |
| 4. Đánh giá | 6.1–6.4, 7.1–7.3 | Buổi 7 (metric từ chi phí lỗi), 8 (overfitting, leakage, báo cáo trung thực) | ✅ Xong; cần chạy lại khi đổi dữ liệu. |
| 5. Triển khai | 8.2 (hướng phát triển) | Buổi 13 (mức định hướng) | ❌ Chưa viết. Chỉ cần mô tả, không cần làm thật. |
| 6. Giám sát | 7.3, 8.2 | Buổi 8 (drift), 14 | ❌ Chưa viết. Có sẵn số liệu để minh họa. |

---

## 2. Giai đoạn 1 – Phát biểu bài toán

### 2.1 Môn học yêu cầu

Theo Lecture 02, đồ án thất bại ngay từ khâu phát biểu bài toán vì ba lý do:

- Không chốt **đơn vị dự đoán**.
- **Nhãn** mang nghĩa khác với **quyết định** cần đưa ra.
- **Chọn metric sau khi đã thấy kết quả.**

Cách phòng là điền **framing canvas 6 ô**, ghi thêm chiến lược chia dữ liệu và người dùng kết quả, **trước khi mở notebook**.

### 2.2 Canvas của đồ án

| Ô | Nội dung cho đề 20 | Ghi chú phản biện |
|---|---|---|
| **1. Quyết định** | Số instance $n_{t+h}$ cấp cho dịch vụ, có hiệu lực tại chu kỳ $t+h$. Người thực hiện là bộ auto-scaler (tự động). | Scale out/in là hành động **đảo ngược được**, nên không cần người duyệt từng lần. Con người chỉ đặt chính sách: $W$, số instance min/max (xem giai đoạn 5). |
| **2. Đơn vị dự đoán** | **Một cell × một chu kỳ 5 phút**. Quyết định đưa ra tại $t$. | Cùng một trace có thể tạo nhiều bài toán khác nhau: theo máy, theo job, theo cell, theo tầng ưu tiên. Nhóm chọn tải tổng của cell (hoặc tầng production nếu chọn phương án B). Phải nói rõ lý do chọn. |
| **3. Nhãn** | $d_{t+h}$ = tổng `average_usage.cpus` của các instance top-level (không nằm trong alloc set) trong chu kỳ $t+h$. Nguồn: bộ đo của Borg. | **Nhãn ≠ quyết định:** usage là lượng CPU đã **dùng**, không phải lượng CPU **cần**. Lúc thiếu tài nguyên, task bị bóp nên usage thấp hơn nhu cầu thật. Ở mức cả cell, sai lệch này nhỏ, nhưng nên ghi vào phần hạn chế. |
| **4. Đặc trưng** | Chỉ dùng thông tin đến thời điểm $t$: giá trị trễ $d_t \dots d_{t-11}$; trung bình, độ lệch chuẩn, max trượt 1 giờ và 3 giờ; giá trị cùng giờ hôm qua; giờ trong ngày (sin/cos). | Cấm mọi thứ chỉ biết **sau** $t$: trung bình trượt **căn giữa** (`center=True`), số job kết thúc trong tương lai, chuẩn hóa fit trên toàn chuỗi. |
| **5. Tầm dự báo** | $h$ = độ trễ khởi tạo instance, mặc định 2 chu kỳ (10 phút). Kiểm tra độ nhạy với $h \in \{1, 2, 3\}$. | Đây là điểm khác biệt chính so với [Kamouni 2026]: mọi chính sách, kể cả chính sách chủ động, đều chịu cùng độ trễ. |
| **6. Hồ sơ lỗi** | Cấp thiếu → vi phạm SLA, quá tải. Cấp thừa → tốn tiền. Tỉ lệ $W = 5$, kiểm tra thêm $W \in \{2, 10\}$. | Từ $W$ suy ra phân vị tối ưu $\tau^* = W/(W+1) \approx 0{,}833$. Đây chính là "chọn metric từ chi phí lỗi" của Buổi 7, áp vào hồi quy. |
| *+ Chia dữ liệu* | Chia theo thời gian 60/20/20, đệm $h$ chu kỳ; rolling-origin 4 điểm cắt. | Lecture 02 và 08 yêu cầu "nêu chiến lược chia và lý do". |
| *+ Người dùng kết quả* | Đội vận hành (SRE) đặt $W$ và giới hạn scale; auto-scaler thực thi. | |

### 2.3 Chốt tiêu chí trước khi huấn luyện

Đã có trong mục 1.3 của notebook, giữ nguyên và **ghi rõ ngày chốt**:

| Mã | Tiêu chí | Ngưỡng |
|---|---|---|
| M0 | Dữ liệu đủ điều kiện để dự báo (go/no-go) | Tỉ lệ thiếu ≤ 1%, ACF(1) ≥ 0,5, skill của Naive tại $h$ ≥ 0,2 |
| M1 | Mô hình tốt nhất (chọn trên validation) giảm chi phí trên test so với đối chứng không học máy tốt nhất | ≥ 10% |
| M2 | Không đổi lấy kết quả bằng cách cấp thiếu nhiều hơn | Số chu kỳ cấp thiếu ≤ của Reactive |
| M3 | Kết luận bền vững | ≥ 6/8 cell và ≥ 6/9 ô lưới $W \times h$ |

> **Khi chuyển sang dữ liệu BigQuery, KHÔNG sửa các ngưỡng này sau khi thấy kết quả.** Nếu muốn thêm tiêu chí riêng cho tầng production, hãy viết ra *trước* khi chạy.

---

## 3. Giai đoạn 2 – Chuẩn bị dữ liệu (pipeline dữ liệu)

Lecture 02 chia pipeline dữ liệu thành 5 bước: **thu thập → nạp → khám phá → gán nhãn → chuẩn bị**. Dưới đây là cách áp từng bước cho trace 2019.

### 3.1 Thu thập: trích từ BigQuery

Những gì đã kiểm chứng (xem báo cáo dữ liệu):

- Bảng `instance_usage` của cell e có 6,49 tỷ dòng, nặng 1,93 TB.
- BigQuery tính phí **theo cột được đọc**, khoảng 52 GB mỗi cột. Lọc `WHERE` theo thời gian **không** làm giảm dung lượng quét.
- Hạn mức miễn phí là 1 TB/tháng.

| Phương án | Cột đọc | Dung lượng | Được gì |
|---|---|---|---|
| **A – Tổng tải** | `start_time`, `average_usage.cpus`, `alloc_collection_id` | ~156 GB | Chuỗi CPU 5 phút của cả cell, đơn vị NCU gốc |
| **B – Tách production** | A + `collection_id` (join với `collection_events` để lấy priority) | ~208 GB (+ ~1 GB) | Thêm chuỗi riêng cho tầng production (priority 120–359) |

**Khuyến nghị: B, chỉ cho cell e.** Tốn thêm 52 GB (vẫn dưới 25% hạn mức), nhưng xử lý được **hai hạn chế lớn nhất** đang ghi ở mục 7.3:

- Hạn chế 1: đơn vị chỉ là tương đối. B cho đơn vị NCU thật.
- Hạn chế 2: tải tổng của cell không đại diện cho một dịch vụ. B cho chuỗi riêng của tầng production.

Tầng production chiếm 62,8% số job, và đúng là loại dịch vụ cần auto-scale. Các cell khác giữ nguyên dữ liệu Rossi để kiểm tra độ bền (M3).

Quy trình an toàn:

1. Chạy thử (dry run) để xem số GB. Không mất phí.
2. Ghi con số vào sổ.
3. Mới chạy thật.
4. Lưu kết quả thành CSV/Parquet **một lần**, sau đó chỉ làm việc trên file.

### 3.2 Nạp dữ liệu và ghi nguồn gốc (provenance, Lecture 04)

Ghi vào mục 3.2 của notebook:

- Tên bộ dữ liệu: `google.com:google-cluster-data.clusterdata_2019_e`, trace v3, giấy phép CC-BY 4.0.
- **Nguyên văn câu SQL** (file `sql/02_usage_5min.sql`), số GB đã quét, ngày chạy.
- Số dòng kết quả, kỳ vọng khoảng 8.900 chu kỳ cho 31 ngày của trace (chuỗi Rossi có khoảng 8.350 chu kỳ).
- Đặt chuỗi Rossi và chuỗi tự trích cạnh nhau: đây là "lineage" mà Lecture 03 yêu cầu.

### 3.3 Khám phá dữ liệu (EDA) cho chuỗi thời gian

Mẫu báo cáo EDA của Lecture 05 viết cho bài toán phân loại. Bảng dưới chuyển nó sang chuỗi thời gian:

| Mẫu EDA của Buổi 5 | Bản tương ứng cho đề 20 |
|---|---|
| Dữ liệu và đơn vị: một dòng là gì, tỉ lệ nhãn | Một dòng = một chu kỳ 5 phút của một cell. Không có "tỉ lệ lớp"; thay bằng **độ đầy đủ của lưới thời gian**. |
| 1. Phân bố nhãn | Histogram của $d_t$ (tải có đuôi dài không? có điểm 0 bất thường không?) |
| 2. Histogram có trục log | Histogram của bước nhảy $d_t - d_{t-1}$ (đột biến) |
| 3. Boxplot theo lớp | Boxplot theo **giờ trong ngày** (chu kỳ ngày) |
| 4. Tương quan | **ACF/PACF** đến 2 ngày; tương quan CPU–RAM |
| 5. Hai đặc trưng tô màu theo lớp | Chuỗi theo thời gian + trung bình trượt 1 ngày, đánh dấu ranh giới train/val/test |
| Ba nhận xét kèm hệ quả cho mô hình | Ví dụ: "ACF(1) = 0,97 → Naive là baseline rất mạnh, mô hình phải thắng nó" |
| Nhật ký quyết định | Bảng: cột · vấn đề · cách xử lý · lý do · có fit trên train không |

**Kiểm tra go/no-go (M0) là cửa chặn cuối giai đoạn 2.** Nếu chuỗi production tự trích **không** qua M0, đó là kết quả hợp lệ và cần báo cáo. Khi đó quay lại giai đoạn 1 (dùng tải tổng của cell làm đơn vị) thay vì cố huấn luyện tiếp.

### 3.4 Làm sạch: những lỗi đặc thù của trace

Lecture 05 dặn: **chỉ các phép sửa không dùng thống kê mới được làm trước khi chia dữ liệu.**

| Vấn đề | Cách xử lý | Trước hay sau khi chia |
|---|---|---|
| Task chạy bên trong alloc set bị đếm hai lần | Lọc `alloc_collection_id IS NULL OR = 0` (giống notebook chính thức của Google) | Trước (lọc theo luật) |
| Cửa sổ đo ngắn hơn 5 phút | Nhân trọng số $w$ = thời lượng / 300 s (cột `cpu_top_weighted`) | Trước |
| Chu kỳ đầu và cuối trace thiếu dữ liệu | Bỏ các chu kỳ ở biên có số bản ghi thấp bất thường | Trước |
| Chu kỳ bị thiếu ở giữa | `asfreq('5min')`, nội suy tối đa 3 chu kỳ liền, ghi lại số chu kỳ đã nội suy | Trước |
| Đơn vị NCU | **Giữ nguyên**, không MinMax. Nếu cần co giãn thì fit trên train. | Sau |
| Dung lượng instance $C$ | Tính từ tập train (trung vị tải / 8), hoặc từ cấu hình máy thật trong `machine_events` | Sau (chỉ dùng train) |

### 3.5 Chia tập: theo thời gian, có khoảng đệm

- **Train 60% | Validation 20% | Test 20%** theo thứ tự thời gian. Đệm $h$ chu kỳ giữa các tập để mục tiêu $d_{t+h}$ của mẫu cuối tập trước không lấn sang tập sau.
- **Rolling-origin** với 4 điểm cắt: cho ra **độ phân tán** của kết quả thay vì một con số duy nhất (Lecture 08: "report a spread").
- **Không** dùng `train_test_split` ngẫu nhiên. Các chu kỳ liền nhau gần như trùng nhau (ACF(1) ≈ 0,9–0,99), nên chia ngẫu nhiên sẽ cho điểm số lạc quan giả: đúng trường hợp "near-duplicates straddling the split" của Lecture 02.

### 3.6 Tạo đặc trưng: hợp đồng fit/transform

Mọi đặc trưng được tạo **tại thời điểm quyết định $t$**, mục tiêu là $d_{t+h}$. Ba phép kiểm tra nên chạy và in kết quả ra:

1. **Kiểm tra tương lai:** thay toàn bộ dữ liệu sau $t$ bằng giá trị ngẫu nhiên. Đặc trưng tại $t$ phải không đổi (notebook đã làm ở 7.2b).
2. **Kiểm tra fit:** `StandardScaler` nằm trong `Pipeline` và chỉ `fit` trên train.
3. **Kiểm tra thẳng hàng:** với $h = 2$, đặc trưng của mẫu cuối train không được tham chiếu chỉ số thuộc validation.

---

## 4. Giai đoạn 3 – Huấn luyện mô hình (pipeline mô hình)

### 4.1 Baseline trước, độ phức tạp sau (Lecture 06)

Lecture 06 nêu bốn lý do phải có baseline: làm mốc so sánh, chạy nhanh nên lộ lỗi dữ liệu sớm, dễ truy nguyên, và *đôi khi đã đủ tốt*. Thứ tự đề xuất:

| Bậc | Mô hình / chính sách | Vai trò |
|---|---|---|
| 0 | **Naive** ($\hat d_{t+h} = d_t$), **Seasonal-naive** (cùng giờ hôm qua) | Baseline độ chính xác; tương ứng "majority class" của bài phân loại |
| 1 | **Static**, **Reactive kiểu HPA**, **Phân vị 99 cửa sổ**, **N-Sigma**, **Max** | Baseline quyết định không dùng học máy. Đây là đối thủ thật cần thắng. |
| 2 | **Hồi quy phân vị tuyến tính** ($\tau = 0{,}833$) | Mô hình học máy đơn giản nhất, dễ giải thích qua hệ số |
| 3 | **Gradient boosting phân vị** | Chỉ giữ nếu thắng bậc 2 *trên validation* |
| (4) | LSTM / Transformer | **Không bắt buộc.** Chỉ làm nếu còn thời gian, và đánh giá trong cùng khung chi phí. |

Notebook hiện tại cho thấy bậc 2 thắng bậc 3, và boosting bị quá khớp. Đây là minh họa tốt cho câu "đôi khi baseline đã đủ tốt".

### 4.2 Chọn siêu tham số đúng chỗ

- Mọi lựa chọn (learning rate, số lá, $u$ của Reactive, $N$ của N-Sigma, chọn "mô hình tốt nhất") đều làm **trên validation, theo chi phí cấp phát**, không theo MAE.
- **Không nhìn test** cho đến khi mọi lựa chọn đã cố định. Theo Lecture 02, "nhìn test một lần là nó thành tập validation thứ hai".
- Cố định `SEED = 42` và in phiên bản thư viện. Notebook từng gặp lỗi tái lập giữa Linux và Windows ở 7.2(g); nên giữ đoạn ghi chú về chuyện này.

### 4.3 Vì sao hồi quy phân vị, không phải "cân bằng lớp"?

Mục 4.4 của khung mẫu hỏi về mất cân bằng nhãn. Câu trả lời của đồ án tương ứng với **"threshold moving"** của Lecture 08:

- Bài phân loại dời ngưỡng xác suất theo tỉ lệ chi phí FP/FN.
- Bài hồi quy dời **phân vị dự báo** theo tỉ lệ chi phí thiếu/thừa: $\tau = W/(W+1)$.

Không cần lấy mẫu lại dữ liệu, và không có nguy cơ rò rỉ.

---

## 5. Giai đoạn 4 – Đánh giá

### 5.1 Độ đo: suy ra từ chi phí (Lecture 07)

Ba bước của Lecture 07, áp vào đề 20:

1. **Viết chi phí theo đơn vị vận hành.** Mỗi instance thiếu trong 5 phút = rủi ro vi phạm SLA. Mỗi instance thừa trong 5 phút = tiền thuê.
2. **Để tỉ lệ chi phí quyết định trọng số:** $W = 5$.
3. **Chốt và ghi lại trước khi huấn luyện:** chi phí trung bình mỗi chu kỳ $\bar L$ là độ đo chính.

| Độ đo | Vai trò |
|---|---|
| $\bar L$ (chi phí TB mỗi chu kỳ) | **Chính**: dùng để chọn mô hình và kết luận M1 |
| Số chu kỳ cấp thiếu / thừa | Tương ứng FN/FP; dùng cho M2 |
| Số instance trung bình | Chi phí tài nguyên |
| Độ phủ phân vị (tỉ lệ $d \le \hat d$) | Kiểm tra mô hình có hiệu chỉnh đúng không (kỳ vọng ≈ $\tau$) |
| MAE, RMSE, skill so với Naive | Phụ: để so với các bài báo, **không** dùng để chọn mô hình |

Thông điệp chính khi thuyết trình: **MAE chỉ cải thiện khoảng 7%, nhưng chi phí quyết định giảm 17,5%.** Đánh giá theo độ chính xác sẽ đánh giá thấp giá trị của dự báo.

### 5.2 Kiểm tra độ tin cậy (Lecture 08)

| Họ lỗi trong Lecture 08 | Dạng xuất hiện ở đề 20 | Kiểm tra trong notebook |
|---|---|---|
| Quá khớp | Boosting có pinball loss trên test cao hơn train 56–138% | 7.2(a) |
| Rò rỉ mục tiêu | Đặc trưng dùng $d_{t+1..t+h}$; trung bình trượt căn giữa | 7.2(b) |
| Nhiễm bẩn train–test | Các chu kỳ liền nhau nằm hai bên ranh giới chia | Khoảng đệm $h$ |
| Rò rỉ tiền xử lý | MinMax fit trên toàn chuỗi (dữ liệu Rossi) | **Dữ liệu tự trích sẽ loại bỏ được lỗi này.** Nên ghi rõ. |
| Một con số đơn lẻ | Test chỉ khoảng 5,6 ngày | Bootstrap theo khối ngày, rolling-origin |
| Tổng quát hóa | Chỉ đúng với cell e? | 8 cell, lưới $W \times h$, mô hình chung, chuyển giao sang cell chưa thấy |
| Drift | Cell d tụt tải quanh ngày 19/05 | Đưa vào giai đoạn 6 |

**Checklist báo cáo trung thực (Lecture 08):**

- [x] Nêu chiến lược chia dữ liệu và lý do
- [x] Báo cáo độ phân tán (khoảng tin cậy bootstrap, 4 điểm cắt)
- [ ] **Nêu rõ tập dữ liệu mà kết quả tổng quát hóa được:** "tải tổng của cell Borg tháng 5/2019, chu kỳ 5 phút". Không mở rộng sang "mọi dịch vụ cloud".
- [x] Ít nhất 2 hạn chế, kèm một thí nghiệm có thể kiểm chứng chúng (hạn chế 1–2 → thí nghiệm BigQuery phương án B)

---

## 6. Giai đoạn 5 – Triển khai (mức định hướng)

Môn học chỉ yêu cầu ở mức định hướng (Buổi 13), nhưng một đoạn ngắn trong mục 8.2 sẽ cho thấy nhóm hiểu trọn vòng đời. Đề xuất:

```text
mỗi 5 phút:
  đọc metric CPU của dịch vụ (Prometheus / metrics-server)
  → tính đặc trưng (12 trễ, trung bình trượt, giờ)          ~ micro giây
  → QR tuyến tính dự báo phân vị τ của tải sau h chu kỳ     ~ micro giây
  → n = clamp(⌈d̂ / C⌉, n_min, n_max)
  → đặt số replica (ví dụ qua External Metrics của KEDA/HPA)
  → ghi nhật ký: thời điểm, đặc trưng, d̂, phiên bản mô hình, τ, n, n thực tế cần
```

- **Độ trễ và thông lượng không phải vấn đề:** mô hình tuyến tính với khoảng 20 hệ số.
- **Con người ở đâu (Lecture 02, "Where the Human Stays")?** Scale là hành động đảo ngược được, nên không cần duyệt từng quyết định. Nhưng **người vận hành sở hữu chính sách**: $W$ (hoặc $\tau$), `n_min`/`n_max`, và công tắc chuyển về Reactive.
- **Phương án dự phòng:** nếu mô hình lỗi hoặc thiếu dữ liệu, rơi về Reactive. Đây là lý do giữ Reactive làm đối chứng.

## 7. Giai đoạn 6 – Giám sát

| Tín hiệu | Ngưỡng báo động gợi ý | Hành động |
|---|---|---|
| **Độ phủ phân vị trượt 1 ngày** lệch khỏi $\tau$ (vd. < 0,75) | Báo drift | Huấn luyện lại trên 3 tuần gần nhất |
| Số chu kỳ cấp thiếu/ngày vượt mức của Reactive | 2 ngày liên tiếp | Chuyển về Reactive (rollback), điều tra |
| Phân bố đầu vào thay đổi (trung bình trượt 1 ngày lệch > 3σ so với train) | Ví dụ cell d quanh 19/05 | Đánh dấu covariate shift |
| Lịch cố định | Hằng tuần | Huấn luyện lại, so sánh với mô hình cũ trên validation mới |

Có thể **minh họa bằng dữ liệu có sẵn**: vẽ độ phủ trượt theo ngày trên tập test của cell d. Nếu thấy độ phủ tụt sau 19/05, đó là ví dụ drift thật trong trace, ăn điểm phần thảo luận.

---

## 8. Các vòng phản hồi có thể xảy ra

| Nếu… | Quay về | Làm gì |
|---|---|---|
| Chuỗi production tự trích không qua go/no-go | Giai đoạn 1 | Giữ tải tổng của cell làm đơn vị dự đoán; báo cáo kết quả âm này |
| Chi phí của mô hình không thắng Reactive trên chuỗi mới | Giai đoạn 2 | Xem lại đặc trưng (thêm số job đang chạy, số task pending?), **không** đổi tiêu chí M1 |
| Validation chọn boosting rồi thua trên test (đã gặp 1 lần) | Giai đoạn 3 | Chọn bằng trung bình nhiều điểm cắt validation thay vì một cửa sổ |
| Kết quả tốt đến mức đáng ngờ (vd. giảm > 60%) | Giai đoạn 2 | Tìm rò rỉ trước khi ăn mừng (Lecture 08: "a result above 99% is a reason to look for leakage") |

---

## 9. Lộ trình từ hiện tại đến lúc nộp

| # | Việc | Giai đoạn | Người phụ trách (theo bảng mục 9 của notebook) | Đầu ra |
|---|---|---|---|---|
| 1 | Chốt phương án A hoặc B, ghi ngày chốt | 1–2 | Cả nhóm | Một dòng trong mục 1.4 |
| 2 | Dry run, rồi chạy thật `02_usage_5min.sql` (+ join priority nếu chọn B) cho cell e | 2 | Chiêu Ân | `data/cell_e_usage_5min.csv`, số GB đã quét |
| 3 | Chạy `00_kiem_tra_chat_luong_du_lieu.ipynb`: lưới thời gian, biên, so với chuỗi Rossi (tương quan sau khi MinMax) | 2 | Chiêu Ân | Bảng go/no-go cho chuỗi mới |
| 4 | Thêm chuỗi mới làm "cell e (tự trích)" vào notebook chính; giữ nguyên tiêu chí M0–M3 | 2–4 | Phước An | Bảng kết quả bổ sung trong mục 6.3 |
| 5 | Nếu có B: chạy pipeline trên chuỗi production, so với tổng cell | 4 | Quang Hậu | Một hình + một đoạn nhận xét trong mục 7.1 |
| 6 | Thêm bảng canvas 6 ô vào mục 1.2, đoạn triển khai/giám sát vào 8.2, hình độ phủ trượt cell d | 1, 5, 6 | Quang Hậu | |
| 7 | Cập nhật mục 7.3: gạch hạn chế nào đã được giải quyết, hạn chế nào còn | 4 | Phước An | |
| 8 | Restart & Run All trên **máy của từng thành viên**; điền checklist mục 12 | — | Cả nhóm | Notebook sạch, không lỗi |
| 9 | Cập nhật slide theo kết quả mới; tập trả lời các câu hỏi ở mục 10 dưới đây | — | Cả nhóm | |

> Nếu không đủ thời gian hoặc không muốn dùng hạn mức BigQuery: **bỏ bước 2–5**. Đồ án hiện tại đã hoàn chỉnh vòng 1–4. Khi đó báo cáo dữ liệu (đã kiểm chứng bằng BigQuery) đóng vai trò phụ lục cho mục 3.2, và hạn chế 1–2 giữ nguyên trong mục 7.3.

---

## 10. Chuẩn bị vấn đáp, theo ba dạng câu tự luận của môn

Lecture 00 cho biết phần tự luận cuối kỳ hỏi ba dạng: **chọn phương pháp**, **đọc kết quả và giới hạn**, **rủi ro và sử dụng có trách nhiệm**. Các câu dưới đây nhiều khả năng sẽ bị hỏi khi thuyết trình.

**Chọn phương pháp**

- *Vì sao hồi quy phân vị mà không dự báo trung bình?* → Chi phí bất đối xứng. Dự báo trung bình cấp thiếu khoảng 50% thời gian theo định nghĩa, mỗi lần thiếu bị phạt gấp 5. Phân vị tối ưu là $W/(W+1)$.
- *Vì sao không dùng LSTM?* → Chuỗi ngắn (khoảng 5.000 mẫu huấn luyện). Baseline tuyến tính đã thắng và không quá khớp. Bài báo [5] cho thấy chính xác hơn chưa chắc quyết định tốt hơn.
- *Vì sao chia theo thời gian?* → Triển khai thật luôn dự báo tương lai. Chia ngẫu nhiên đặt các chu kỳ gần như trùng nhau ở hai bên ranh giới.

**Đọc kết quả và giới hạn**

- *Kết quả tổng quát hóa cho tập dữ liệu nào?* → Tải tổng của cell Borg, tháng 5/2019, chu kỳ 5 phút, độ trễ khởi tạo 5–15 phút. Chưa kiểm chứng cho một dịch vụ đơn lẻ hay trace khác.
- *Vì sao boosting kém hơn tuyến tính?* → Quan hệ gần tuyến tính ($d_t$ chiếm trọng số lớn nhất). Boosting học thêm nhiễu: độ phủ chỉ 0,71–0,75 so với kỳ vọng 0,833.
- *17,5% có chắc không?* → Khoảng tin cậy bootstrap không chứa 0, kết quả giữ được ở 8/8 cell. Nhưng test chỉ có 5,6 ngày.

**Rủi ro và sử dụng có trách nhiệm**

- *Nếu tải đổi dạng đột ngột?* → Giám sát độ phủ, rollback về Reactive, có giới hạn `n_min`/`n_max`.
- *Có thể bị tấn công không?* → Kẻ tấn công có thể tạo tải giả theo chu kỳ để mô hình cấp thừa (tấn công kinh tế, kiểu "Economic Denial of Sustainability") hoặc đầu độc dữ liệu huấn luyện lại. Giảm thiểu bằng giới hạn scale và huấn luyện lại có kiểm duyệt.
- *Quyền riêng tư?* → Trace đã được Google ẩn danh hóa (tên job, người dùng đều đã băm). Nhóm chỉ dùng số liệu tổng hợp theo cell.

---

## 11. Tài liệu đã đọc để viết hướng dẫn này

- **Slide môn NT120:**
  - Lecture 00 (thông tin môn, rubric A1, dạng câu tự luận)
  - Lecture 02 (vòng đời 6 giai đoạn, framing canvas, chọn metric trước, chia dữ liệu)
  - Lecture 03–05 (dữ liệu, provenance, EDA, hợp đồng fit/transform)
  - Lecture 06 (baseline)
  - Lecture 07 (metric từ chi phí lỗi, dời ngưỡng)
  - Lecture 08 (overfitting, leakage, mất cân bằng, drift, báo cáo trung thực)
  - Lecture 10–11 (tổng quan, không bắt buộc cho đồ án)
- **Thông báo lớp:** mẫu trình bày đồ án, lịch thi giữa kỳ.
- **`NT120_DoAn_KhungMau.ipynb`:** khung 13 mục và checklist tự đánh giá.
- **Đồ án của nhóm:**
  - Notebook nộp bài, README, `sql/02_usage_5min.sql`, `tai_lieu/DANH_MUC_BAI_BAO.md`
  - Báo cáo dữ liệu `bao_cao/BaoCao_TimHieuDuLieu_GoogleClusterTrace2019.docx` (kết quả kiểm chứng BigQuery)
