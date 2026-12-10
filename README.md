# Đồ án NT120.R12 – Dự báo tải CPU và Auto-Scaling trên Google Borg 2019

Nhóm 07 đánh giá ARIMA, XGBoost và LSTM cho dự báo tải CPU một bước, sau đó mô phỏng cấp phát Reactive và Predictive. Các đối chứng gồm Static, Static-2, Static-Optimal, phân vị trượt và Oracle. Notebook có mã, kết quả chạy và phân tích của các thí nghiệm A và B.

## Cấu trúc

```text
NT120_DoAn_Nhom07_AutoScaling-GoogleCluster/
├── Notebooks/
│   └── NT120_DoAn_Nhom07_DuDoanTaiTrenCloudChoAutoScaling.ipynb
├── Results/                                  # 6 bảng CSV kết quả
│   ├── du_bao_validation.csv
│   ├── du_bao_test.csv
│   ├── mo_phong_test.csv
│   ├── tong_ket_du_bao.csv
│   ├── tong_ket_mo_phong.csv
│   └── do_nhay_cach_dung_chuoi.csv
├── Images/                                   # 9 biểu đồ
│   ├── 01_eda_du_lieu_tho.png
│   ├── 02_chuoi_tai_cpu_va_acf.png
│   ├── 03_chia_tap_thoi_gian.png
│   ├── 04_huan_luyen_lstm_xgboost.png
│   ├── 05_so_sanh_sai_so_mo_hinh.png
│   ├── 06_du_bao_tai_tap_test.png
│   ├── 07_mo_phong_cap_phat_tai_nguyen.png
│   ├── 08_phong_to_cap_phat_dinh_tai.png
│   └── 09_danh_doi_thieu_thua_theo_q.png
├── requirements.txt
└── README.md
```

## Chạy lại

1. Dùng môi trường Python 3.12 đã cài các thư viện trong `requirements.txt`.
2. Đặt `BORG_CSV` trỏ tới `borg_traces_data.csv` bản 1 nếu đã tải, hoặc đặt CSV cạnh notebook hay tại thư mục gốc của đồ án. KaggleHub dùng cache của `derrickmwiti/google-2019-cluster-sample/versions/1` nếu có. Khi lần tải đầu gặp HTTP 429, dùng CSV bản 1 có sẵn qua một trong hai cách trên.
3. Mở notebook từ thư mục gốc của đồ án hoặc từ `Notebooks/`, khởi động kernel mới và chọn **Run All**.
