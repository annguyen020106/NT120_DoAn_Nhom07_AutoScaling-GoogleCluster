"""So chuỗi cell e tự tính từ BigQuery với chuỗi Rossi: tìm độ lệch thời gian, tính tương quan, vẽ hình."""
import sys
import numpy as np, pandas as pd
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt

bq = pd.read_csv(sys.argv[1]).set_index('w').sort_index()
bq = bq.reindex(range(bq.index.min(), bq.index.max() + 1))          # lộ chỗ thiếu nếu có
ro = pd.read_csv(sys.argv[2])
r = ro['avgcpu'].to_numpy()
mm = lambda x: (x - np.nanmin(x)) / (np.nanmax(x) - np.nanmin(x))

print('BigQuery:', len(bq), 'cửa sổ; thiếu', int(bq['cpu_all'].isna().sum()))
print('Rossi   :', len(r), 'điểm; thiếu', int(np.isnan(r).sum()))

res = {}
for col in ['cpu_all', 'cpu_noalloc']:
    b = bq[col].to_numpy()
    best = (-1, None)
    for lag in range(0, len(b) - len(r) + 1):                       # Rossi điểm 0 ứng với BigQuery cửa sổ thứ lag
        seg = b[lag:lag + len(r)]
        ok = ~np.isnan(seg) & ~np.isnan(r)
        c = np.corrcoef(seg[ok], r[ok])[0, 1]
        if c > best[0]: best = (c, lag)
    c, lag = best
    seg = mm(b[lag:lag + len(r)])
    mae = np.nanmean(np.abs(seg - r))
    res[col] = (c, lag, seg, mae)
    print(f'{col:12s} lệch tốt nhất = {lag} cửa sổ (w={bq.index[lag]}), tương quan = {c:.4f}, '
          f'MAE sau MinMax = {mae:.4f}')

win = res['cpu_all'][1]
print('Mốc w đầu tiên khớp Rossi:', bq.index[win], '-> Rossi bỏ', win, 'cửa sổ đầu,',
      len(bq) - win - len(r), 'cửa sổ cuối')

fig, ax = plt.subplots(2, 1, figsize=(11, 6.2), gridspec_kw={'height_ratios': [2, 1]})
t = np.arange(len(r)) / 288
ax[0].plot(t, r, color='#222', lw=0.8, label='Rossi (avgcpu)')
ax[0].plot(t, res['cpu_noalloc'][2], color='#2E75B6', lw=0.8, alpha=0.8,
           label=f"BigQuery, loại đếm trùng (r = {res['cpu_noalloc'][0]:.3f})")
ax[0].plot(t, res['cpu_all'][2], color='#C55A11', lw=0.8, alpha=0.6,
           label=f"BigQuery, không loại (r = {res['cpu_all'][0]:.3f})")
ax[0].set_ylabel('CPU cell e (MinMax 0–1)'); ax[0].set_xlabel('Ngày kể từ đầu chuỗi Rossi')
ax[0].legend(loc='lower right', fontsize=8, frameon=False)
ax[0].set_title('Chuỗi CPU 5 phút của cell e: Rossi so với tự tính từ BigQuery', fontsize=11)
for col, color in [('cpu_noalloc', '#2E75B6'), ('cpu_all', '#C55A11')]:
    ax[1].plot(t, res[col][2] - r, color=color, lw=0.6, alpha=0.8)
ax[1].axhline(0, color='#888', lw=0.6)
ax[1].set_ylabel('BigQuery − Rossi'); ax[1].set_xlabel('Ngày kể từ đầu chuỗi Rossi')
for a in ax: a.spines[['top', 'right']].set_visible(False); a.grid(alpha=0.25, lw=0.5)
fig.tight_layout(); fig.savefig(sys.argv[3], dpi=130)
