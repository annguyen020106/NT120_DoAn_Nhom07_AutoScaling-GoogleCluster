# Đồ án NT120.R12 – Dự báo tải CPU và Auto-Scaling trên Google Borg 2019

Nhóm 07 đánh giá ARIMA, XGBoost và LSTM cho dự báo tải CPU một bước, sau đó mô phỏng cấp phát Reactive và Predictive. Các đối chứng gồm Static, Static-2, Static-Optimal, phân vị trượt và Oracle. Notebook có mã, kết quả chạy và phân tích của các thí nghiệm A và B.

## Cấu trúc

```text
Project/
├── Notebooks/
│   └── NNT120_DoAn_Nhom07_AutoScalingGoogleCluster.ipynb
├── Results/
├── Images/
│   ├── 01.png
│   ├── 02.png
│   └── ... 09.png
├── requirements.txt
└── README.md
```

## Chạy lại

1. Dùng môi trường Python 3.12 đã cài các thư viện trong `requirements.txt`.
2. Đặt `BORG_CSV` trỏ tới `borg_traces_data.csv` bản 1 nếu đã tải, hoặc đặt CSV cạnh notebook hay tại gốc `Project`. KaggleHub dùng cache của `derrickmwiti/google-2019-cluster-sample/versions/1` nếu có. Khi lần tải đầu gặp HTTP 429, dùng CSV bản 1 có sẵn qua một trong hai cách trên.
3. Mở notebook từ thư mục `Project` hoặc `Project/Notebooks`, khởi động kernel mới và chọn **Run All**.

Notebook ghi sáu bảng CSV chính vào `Project/Results/` và chín biểu đồ vào `Project/Images/`. Các bảng kiểm tra chi tiết, cấu hình thực nghiệm và kết luận nằm trong output của notebook.
