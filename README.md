# Đồ án NT120 – Nhóm 07 (làm lại): Dự báo tải cho Auto-Scaling trên Google cluster trace 2019

Bản làm lại của đồ án đề 20, sửa trên nhánh `chillan` của Nguyễn Chiêu Ân. Bản cũ (tag `v1-kaggle`, nhánh `main`) dùng bản sample Kaggle;
chuỗi tải gom từ bản đó gần như nhiễu trắng (ACF(1) ≈ 0,04, R² train ≈ 0) và không lọc alloc set, nên mọi mô hình
suy biến thành cấp phát cố định. Bản này dùng **tải đầy đủ của 8 cell** ở độ phân giải 5 phút.

**Notebook nộp bài:** [`Notebooks/new_NT120_DoAn_Nhom07_DuBaoPhanViAutoScaling.ipynb`](Notebooks/new_NT120_DoAn_Nhom07_DuBaoPhanViAutoScaling.ipynb),
theo khung mẫu 13 mục của môn, dùng dữ liệu 4 cell (e, b, g, h) tự trích từ BigQuery. Báo cáo kèm theo ở `bao_cao/`.

**Notebook cũ:** [`Notebooks/NT120_DoAn_Nhom07_BanCu_ChieuAn.ipynb`](Notebooks/NT120_DoAn_Nhom07_BanCu_ChieuAn.ipynb)
(trước đây tên `NT120_DoAn_Nhom07_DuDoanTaiTrenCloudChoAutoScaling.ipynb`), chỉ giữ để tham khảo. File này do Chiêu Ân tạo,
đã được sửa ngày 10/12/2026 sang chuỗi của Rossi et al. (2023); bản gốc dùng Kaggle của Chiêu Ân nằm ở tag `v1-kaggle`.
Phần mô tả và kết quả ngay dưới đây là của notebook cũ này.

Kết quả của notebook cũ (cell e, độ trễ khởi tạo 10 phút, phạt cấp thiếu gấp 5): hồi quy phân vị tuyến tính giảm 17,5% chi phí
cấp phát và gần một nửa số chu kỳ cấp thiếu so với Reactive kiểu HPA; giữ được trên 8/8 cell và 9/9 tổ hợp W × h.

Bước tiếp theo: tự trích dữ liệu bằng BigQuery (phần "Tự trích dữ liệu" bên dưới) để có đơn vị thật và tách tầng production.

## Nguyên tắc

1. **Kiểm tra dữ liệu trước khi làm mô hình** (bước 0, điểm kiểm tra go/no-go).
2. Tầm dự báo bằng độ trễ khởi tạo instance, để Predictive có lý do tồn tại.
3. Hồi quy phân vị, chọn mô hình theo loss cấp phát trên validation.
4. Đánh giá cuốn chiếu nhiều lần cắt; tiêu chí kết luận đặt trước.

## Cấu trúc

```text
NT120_DoAn_Nhom07_AutoScaling-GoogleCluster/
├── sql/
│   ├── 01_cell_capacity.sql      # tổng dung lượng CPU/RAM của cell
│   └── 02_usage_5min.sql         # tải 5 phút, có/không lọc alloc set
├── src/
│   ├── fetch_bigquery.py         # chạy SQL trên BigQuery, lưu CSV vào data/
│   └── quality.py                # các phép kiểm tra chất lượng + tiêu chí go/no-go
├── Notebooks/
│   ├── new_NT120_DoAn_Nhom07_DuBaoPhanViAutoScaling.ipynb  # notebook nộp bài
│   ├── NT120_DoAn_Nhom07_BanCu_ChieuAn.ipynb          # notebook cũ, chỉ để tham khảo
│   └── 00_kiem_tra_chat_luong_du_lieu.ipynb          # kiểm tra dữ liệu BigQuery tự trích
├── data/                         # CSV tải về (không đưa lên git)
├── Images/                       # hình do notebook nộp bài sinh ra
├── slides/                       # slide trình bày (sinh bằng src/make_slides.py)
├── tai_lieu/DANH_MUC_BAI_BAO.md  # 93 bài báo dùng Google cluster trace
└── requirements.txt
```

## Chạy notebook nộp bài

```text
pip install -r requirements.txt
jupyter notebook Notebooks/new_NT120_DoAn_Nhom07_DuBaoPhanViAutoScaling.ipynb   # Kernel → Restart & Run All
```

## Tự trích dữ liệu từ BigQuery

1. Tạo project trên [BigQuery sandbox](https://console.cloud.google.com/bigquery) (không cần thẻ tín dụng, 1 TB truy vấn/tháng).
2. Cài thư viện: `pip install -r requirements.txt`
3. Ước tính số GB sẽ quét (không tốn quota):
   `python src/fetch_bigquery.py --project <PROJECT_ID> --cell a`
4. Nếu con số chấp nhận được, chạy thật:
   `python src/fetch_bigquery.py --project <PROJECT_ID> --cell a --run`
5. Mở `Notebooks/00_kiem_tra_chat_luong_du_lieu.ipynb` và Run All.

Cách không cần Python cho bước 3–4: dán nội dung `sql/*.sql` (thay `{cell}` bằng `a`) vào BigQuery console,
xem dung lượng ước tính ở góc trên, chạy, rồi "Save results" → CSV với tên `data/cell_a_capacity.csv` và
`data/cell_a_usage_5min.csv`.

## Nguồn dữ liệu

Google cluster-usage traces v3 (2019), giấy phép CC-BY 4.0: https://github.com/google/cluster-data.
Bộ lọc `alloc_collection_id IS NULL OR alloc_collection_id = 0` theo notebook phân tích chính thức của Google
(`clusterdata_analysis_colab.ipynb`).
