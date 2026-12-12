"""Xuất chuỗi sạch cho các cell tự trích thêm (b, g, h) theo đúng cách đã làm với cell e.

Đầu vào : data/bigquery/gc19_<cell>_bigquery_5min.csv  (truy vấn ở sql/cell_khac_cpu_5min.sql)
          data/rossi2023/gc19_<cell>.csv                 (để giữ đúng 29 ngày và đối chiếu)
Đầu ra  : data/cell_<cell>_cpu_5min.csv (time, cpu) và bảng kiểm tra in ra màn hình.
Chạy    : python data/bigquery/lam_sach_cell_khac.py   (từ thư mục gốc của repo)
"""
import os
import numpy as np, pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA = os.path.join(ROOT, 'data')
# Sức chứa CPU (NCU) = tổng MAX(capacity.cpus) theo máy trong bảng machine_events, truy vấn ngày 11/12/2026
CAP = {'b': (7582.02, 10047), 'e': (7266.94, 14122), 'g': (7963.13, 12796), 'h': (10317.02, 11592)}

rows = []
for cell in ('b', 'g', 'h'):
    b = pd.read_csv(os.path.join(DATA, 'bigquery', f'gc19_{cell}_bigquery_5min.csv'))
    r = pd.read_csv(os.path.join(DATA, 'rossi2023', f'gc19_{cell}.csv'))[['time', 'avgcpu']].dropna()
    m = b.merge(r, on='time')                                  # giữ đúng khoảng thời gian của Rossi
    out = m[['time', 'cpu_noalloc_tl']].rename(columns={'cpu_noalloc_tl': 'cpu'})
    out.to_csv(os.path.join(DATA, f'cell_{cell}_cpu_5min.csv'), index=False)

    s = out['cpu'].to_numpy(); cap, n_may = CAP[cell]
    step_ok = bool((out['time'].diff().dropna() == 300e6).all())
    rows.append({
        'cell': cell, 'số điểm': len(s), 'liền mạch': step_ok, 'thiếu': int(out['cpu'].isna().sum()),
        'sức chứa (NCU)': cap, 'số máy': n_may,
        'min': round(s.min()), 'trung vị': round(np.median(s)), 'max': round(s.max()),
        'max/sức chứa': f'{s.max() / cap:.0%}', 'chu kỳ vượt sức chứa': int((s > cap).sum()),
        'tương quan với Rossi': round(np.corrcoef(s, m['avgcpu'])[0, 1], 3),
        'ACF 5 phút': round(pd.Series(s).autocorr(1), 3), 'ACF 1 ngày': round(pd.Series(s).autocorr(288), 2),
        'MAE Naive 10 phút': round(np.mean(np.abs(s[2:] - s[:-2]))),
        'bản ghi trải > 3 cửa sổ': int(b['n_qua_3_cua_so'].sum()),
    })
pd.set_option('display.width', 200)
print(pd.DataFrame(rows).set_index('cell').T.to_string())
