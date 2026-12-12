"""Xuất chuỗi sạch của cell e và hình kiểm tra dữ liệu.

Đầu vào : data/bigquery/gc19_e_bigquery_5min.csv (kết quả truy vấn BigQuery)
Đầu ra  : data/cell_e_cpu_5min.csv (time, cpu)  và  data/bigquery/kiem_tra_cell_e.png
Chuỗi chính = cpu_noalloc_tl: loại đếm trùng alloc set, cộng theo thời lượng đo, đơn vị NCU.
"""
import sys
import numpy as np, pandas as pd
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt

SRC, ROSSI, OUT_CSV, OUT_PNG = sys.argv[1:5]
CAP = 7266.94                                   # tổng sức chứa CPU của cell e (machine_events)

b = pd.read_csv(SRC)
r = pd.read_csv(ROSSI)[['time', 'avgcpu']].dropna()
m = b.merge(r, on='time')                      # giữ đúng 29 ngày trùng với Rossi
out = m[['time', 'cpu_noalloc_tl']].rename(columns={'cpu_noalloc_tl': 'cpu'})
out.to_csv(OUT_CSV, index=False)

s = out['cpu'].to_numpy(); n = len(s)
day = np.arange(n) / 288
hour = (pd.to_datetime(out['time'], unit='us').dt.hour + pd.to_datetime(out['time'], unit='us').dt.minute / 60).to_numpy()
acf = [pd.Series(s).autocorr(k) for k in range(0, 2 * 288 + 1)]
naive_mae = np.mean(np.abs(s[2:] - s[:-2]))                  # đoán 10 phút tới = giá trị hiện tại
mean_mae = np.mean(np.abs(s[2:] - s[:int(n * .6)].mean()))   # đoán bằng trung bình train
print(f'{n} điểm, {n/288:.1f} ngày | min {s.min():.0f} trung vị {np.median(s):.0f} max {s.max():.0f} NCU '
      f'(= {s.max()/CAP:.0%} sức chứa) | ACF1 {acf[1]:.3f} ACF288 {acf[288]:.3f} | '
      f'MAE 10 phút: Naive {naive_mae:.0f}, Trung bình {mean_mae:.0f} NCU')

fig = plt.figure(figsize=(11, 7))
g = fig.add_gridspec(2, 2, height_ratios=[1.3, 1])
a0 = fig.add_subplot(g[0, :])
a0.plot(day, s, lw=0.6, color='#2E75B6', label='Tải CPU (NCU), cộng theo thời lượng')
a0.axhline(CAP, color='#C00000', ls='--', lw=1, label=f'Sức chứa cell e ≈ {CAP:,.0f} NCU')
for f, lab in [(.6, 'hết train'), (.8, 'hết validation')]:
    a0.axvline(day[int(n * f)], color='#888', lw=0.8, ls=':')
    a0.text(day[int(n * f)] + .2, CAP * .97, lab, fontsize=8, color='#555', va='top')
a0.set_ylim(0, CAP * 1.05); a0.set_xlabel('Ngày (từ 01/05/2019)'); a0.set_ylabel('NCU')
a0.set_title('Cell e: tải CPU 5 phút, chưa chuẩn hóa MinMax', fontsize=11)
a0.legend(loc='lower right', fontsize=8, frameon=False)

a1 = fig.add_subplot(g[1, 0])
prof = pd.DataFrame({'h': np.floor(hour), 'y': s}).groupby('h')['y']
a1.fill_between(prof.mean().index, prof.quantile(.1), prof.quantile(.9), color='#2E75B6', alpha=.2, label='10%–90%')
a1.plot(prof.mean().index, prof.mean(), color='#2E75B6', lw=1.5, label='trung bình')
a1.set_xlabel('Giờ trong ngày (UTC)'); a1.set_ylabel('NCU'); a1.set_title('Nhịp theo giờ', fontsize=10)
a1.legend(fontsize=8, frameon=False)

a2 = fig.add_subplot(g[1, 1])
a2.plot(np.arange(len(acf)) / 288, acf, color='#2E75B6', lw=1)
a2.axhline(0, color='#888', lw=0.6)
for k in (1, 2):
    a2.plot(k, acf[288 * k], 'o', color='#C55A11', ms=4)
    a2.annotate(f'{acf[288*k]:.2f}', (k, acf[288 * k]), xytext=(4, 6), textcoords='offset points', fontsize=8)
a2.set_xlabel('Độ trễ (ngày)'); a2.set_ylabel('ACF'); a2.set_title(f'Tự tương quan (lag 5 phút = {acf[1]:.3f})', fontsize=10)
for a in (a0, a1, a2):
    a.spines[['top', 'right']].set_visible(False); a.grid(alpha=.25, lw=.5)
fig.tight_layout(); fig.savefig(OUT_PNG, dpi=130)
