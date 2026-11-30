# Đồ án môn học NT120.R12 — Dự báo tải CPU & Auto-Scaling trên Google Cluster Trace 2019

**Nhóm thực hiện:** Nhóm 07 — Lớp NT120.R12 (Nhập môn Trí tuệ Nhân tạo cho Mạng máy tính và An toàn thông tin)

---

## 1. Giới thiệu

Đồ án nghiên cứu bài toán **dự báo tải CPU một bước thời gian** ($t-1 \rightarrow t$) trên dữ liệu vết cụm máy chủ Google Borg 2019 và đánh giá hiệu quả khi đưa dự báo vào **bộ điều khiển Auto-Scaling** (so sánh chính sách `Reactive`, `Predictive`, `Static` / `Static-2`, `Phân vị trượt` và `Oracle`).

---

## 2. Cấu trúc thư mục & Thư mục khởi chạy

```text
NT120-DoAn-Nhom07/
├── Notebooks/
│   └── NT120_DoAn_Nhom07_AutoScalingGoogleCluster_v4.ipynb
├── data/
│   └── borg_traces_data.csv        # Đặt file CSV tại đây (hoặc tải tự động qua kagglehub)
├── Images/                         # Tự động sinh khi chạy notebook (biểu đồ .png 300 dpi)
├── Results/                        # Tự động sinh khi chạy notebook (bảng kết quả .csv)
├── requirements.txt
└── README.md