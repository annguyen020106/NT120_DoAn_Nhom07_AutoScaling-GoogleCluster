"""Demo dự báo và auto-scaling theo thời gian thực bằng cách phát lại tập test của cell e.

Mỗi tick là một chu kỳ 5 phút. Tại tick t, chương trình CHỈ được thấy tải tới t, rồi:
  1. tạo đặc trưng từ lịch sử,
  2. dự báo mức tải phân vị q cho t + 10 phút (QR tuyến tính, đã hiệu chỉnh trên VA2),
  3. quyết định số bậc năng lực cho t + 10 phút, cho cả Predictive và Reactive,
  4. so năng lực đang có tại t (quyết định từ 10 phút trước) với tải thật tại t.

Cách chạy (từ thư mục gốc repo):
    python src/demo_realtime.py                    # có hình cập nhật trực tiếp
    python src/demo_realtime.py --khong-ve --so-tick 100
    python src/demo_realtime.py --q 0.95 --toc-do 30
"""
import argparse
import collections
import os
import sys
import time

import numpy as np
import pandas as pd
from sklearn.linear_model import QuantileRegressor
from sklearn.preprocessing import StandardScaler

H = 2                          # 10 phút
CAP_CELL = 7266.94             # sức chứa CPU của cell e (NCU)
N_BAC = 20
C = CAP_CELL / N_BAC
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


# ----------------------------------------------------------------------------- đặc trưng
def feature_row(hist, hour_now, h=H):
    """Đặc trưng tại thời điểm hiện tại, chỉ từ lịch sử `hist` (phần tử cuối = tải hiện tại).
    Cùng thứ tự cột với make_features trong notebook."""
    s = hist
    lags = [s[-1 - k] for k in range(12)]
    hr = (hour_now + h * 5 / 60) % 24
    return np.array(lags + [s[-(288 - h) - 1 + 0], s[-(576 - h) - 1 + 0],
                            np.mean(s[-12:]), np.std(s[-12:], ddof=1), s[-1] - s[-7],
                            np.sin(2 * np.pi * hr / 24), np.cos(2 * np.pi * hr / 24)])


def batch_features(y, hours, h=H):
    """Đặc trưng cho mọi thời điểm có đủ lịch sử (dùng để huấn luyện)."""
    idx = np.arange(576, len(y) - h)
    X = np.array([feature_row(y[: t + 1], hours[t], h) for t in idx])
    return idx, X, y[idx + h]


# ----------------------------------------------------------------------------- an toàn
def ap_rao_chan(n_moi, n_dang_co):
    """Rào chắn an toàn trước khi gửi lệnh cho autoscaler.

    n_moi     : số bậc mà chính sách muốn có cho 10 phút tới
    n_dang_co : số bậc đang chạy hiện tại
    Trả về số bậc thực sự đặt.
    """
    # TODO(human): viết rào chắn an toàn cho việc giảm năng lực.
    return n_moi


# ----------------------------------------------------------------------------- chuẩn bị
def chuan_bi(q):
    df = pd.read_csv(os.path.join(ROOT, "data", "cell_e_cpu_5min.csv"))
    ts = pd.to_datetime(df["time"], unit="us", utc=True)
    y = df["cpu"].to_numpy(float)
    hours = (ts.dt.hour + ts.dt.minute / 60).to_numpy()
    n = len(y)
    a, b, c = int(n * .6), int(n * .7), int(n * .8)
    idx, X, tg = batch_features(y, hours)
    tr, va2 = idx + H < a, (idx >= b) & (idx + H < c)

    sc = StandardScaler().fit(X[tr])
    qr = QuantileRegressor(quantile=q, alpha=0.01, solver="highs").fit(sc.transform(X[tr]), tg[tr])  # alpha theo tinh chỉnh của notebook
    bien_qr = np.quantile(tg[va2] - qr.predict(sc.transform(X[va2])), q)       # hiệu chỉnh trên VA2
    bien_rea = np.quantile(tg[va2] - X[va2][:, 0], q)                           # biên của Reactive
    du_bao = lambda x: float(qr.predict(sc.transform(x[None, :]))[0] + bien_qr)
    return y, ts, hours, c, du_bao, bien_rea


def so_bac(muc):
    return int(np.clip(np.ceil(max(muc, 0) / C), 1, N_BAC))


# ----------------------------------------------------------------------------- vòng lặp
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--q", type=float, default=0.833)
    ap.add_argument("--toc-do", type=float, default=20, help="số tick mỗi giây")
    ap.add_argument("--so-tick", type=int, default=0, help="0 = phát hết tập test")
    ap.add_argument("--khong-ve", action="store_true", help="chỉ in ra terminal")
    args = ap.parse_args()

    print("Đang huấn luyện QR tuyến tính trên tập train ...")
    y, ts, hours, start, du_bao, bien_rea = chuan_bi(args.q)
    end = len(y) if not args.so_tick else min(len(y), start + args.so_tick)

    # Năng lực đã đặt cho các tick tương lai (quyết định trước H tick)
    ke_hoach = {"Predictive": collections.deque([so_bac(y[start - 1])] * H),
                "Reactive": collections.deque([so_bac(y[start - 1])] * H)}
    dang_co = {k: so_bac(y[start - 1]) for k in ke_hoach}
    dem = {k: {"thiếu": 0, "thừa": 0} for k in ke_hoach}
    lich_su = collections.defaultdict(list)

    if not args.khong_ve:
        import matplotlib.pyplot as plt
        plt.ion()
        fig, ax = plt.subplots(figsize=(11, 4.5))

    for t in range(start, end):
        # (1) năng lực tại t là quyết định từ H tick trước
        for k in ke_hoach:
            dang_co[k] = ke_hoach[k].popleft()
        can = int(np.ceil(y[t] / C))
        for k in ke_hoach:
            dem[k]["thiếu"] += dang_co[k] < can
            dem[k]["thừa"] += dang_co[k] > can

        # (2) dự báo và quyết định cho t + H, chỉ dùng y[: t + 1]
        x = feature_row(y[: t + 1], hours[t])
        muon = {"Predictive": so_bac(du_bao(x)), "Reactive": so_bac(y[t] + bien_rea)}
        for k in ke_hoach:
            ke_hoach[k].append(ap_rao_chan(muon[k], dang_co[k]))

        lich_su["t"].append(ts[t]); lich_su["tải"].append(y[t])
        for k in ke_hoach:
            lich_su[k].append(dang_co[k] * C)

        dong = (f"{ts[t]:%d/%m %H:%M}  tải {y[t]:6.0f}  cần {can:2d} bậc | "
                + " | ".join(f"{k[:4]} {dang_co[k]:2d} {'THIẾU' if dang_co[k] < can else 'thừa ' if dang_co[k] > can else 'đủ   '}"
                             for k in ke_hoach))
        print(dong)

        if not args.khong_ve and (t - start) % 3 == 0:
            ax.clear()
            w = slice(-288, None)                                       # 1 ngày gần nhất
            ax.plot(lich_su["t"][w], lich_su["tải"][w], color="black", lw=1, label="tải thật")
            ax.step(lich_su["t"][w], lich_su["Reactive"][w], where="post", color="#C00000", label="năng lực Reactive")
            ax.step(lich_su["t"][w], lich_su["Predictive"][w], where="post", color="#2E75B6", label="năng lực Predictive (QR)")
            ax.set_title(" | ".join(f"{k}: thiếu {v['thiếu']}, thừa {v['thừa']}" for k, v in dem.items()), fontsize=10)
            ax.set_ylabel("NCU"); ax.legend(loc="lower left", fontsize=8)
            plt.pause(0.001)
        time.sleep(1 / args.toc_do)

    print("\nTổng kết:", {k: v for k, v in dem.items()})
    if not args.khong_ve:
        plt.ioff(); plt.show()


if __name__ == "__main__":
    sys.exit(main())
