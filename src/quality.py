"""Kiểm tra chất lượng chuỗi tải 5 phút (bước 0, trước khi làm bất kỳ mô hình nào).

Mọi hàm nhận DataFrame đọc từ CSV do src/fetch_bigquery.py tạo ra:
  - cell_<x>_usage_5min.csv : một dòng cho mỗi chu kỳ 5 phút có bản ghi
  - cell_<x>_capacity.csv   : một dòng, tổng dung lượng CPU/RAM của cell
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

BIN_US = 300_000_000          # 5 phút tính bằng micro giây
BINS_PER_HOUR = 12
BINS_PER_DAY = 288


# ---------------------------------------------------------------- đọc dữ liệu
def load_cell(data_dir: str | Path, cell: str) -> tuple[pd.DataFrame, dict]:
    data_dir = Path(data_dir)
    usage = pd.read_csv(data_dir / f"cell_{cell}_usage_5min.csv").sort_values("bin_5min")
    cap = pd.read_csv(data_dir / f"cell_{cell}_capacity.csv").iloc[0].to_dict()
    return usage.reset_index(drop=True), cap


def to_full_grid(usage: pd.DataFrame) -> pd.DataFrame:
    """Dàn chuỗi ra lưới 5 phút liên tục; chu kỳ không có bản ghi nào thành NaN."""
    full = pd.RangeIndex(int(usage["bin_5min"].min()), int(usage["bin_5min"].max()) + 1, name="bin_5min")
    grid = usage.set_index("bin_5min").reindex(full)
    grid["missing"] = grid["n_all"].isna()
    return grid


# ---------------------------------------------------------- các phép kiểm tra
def completeness(grid: pd.DataFrame) -> dict:
    miss = grid["missing"].to_numpy()
    # độ dài đoạn trống liên tiếp dài nhất
    longest, run = 0, 0
    for m in miss:
        run = run + 1 if m else 0
        longest = max(longest, run)
    return {
        "số chu kỳ": len(grid),
        "số ngày": len(grid) / BINS_PER_DAY,
        "chu kỳ trống": int(miss.sum()),
        "tỉ lệ trống": float(miss.mean()),
        "đoạn trống dài nhất (chu kỳ)": longest,
    }


def alloc_effect(usage: pd.DataFrame) -> dict:
    """Không lọc alloc set thì tổng CPU tăng bao nhiêu, và có bao nhiêu cửa sổ đo ngắn."""
    cpu_top, cpu_all = usage["cpu_top"].sum(), usage["cpu_all"].sum()
    return {
        "CPU tăng thêm nếu không lọc alloc": float(cpu_all / cpu_top - 1) if cpu_top > 0 else np.nan,
        "tỉ lệ bản ghi thuộc alloc": float(1 - usage["n_top"].sum() / usage["n_all"].sum()),
        "tỉ lệ cửa sổ đo < 5 phút (top-level)": float(usage["n_top_short"].sum() / usage["n_top"].sum()),
        "tương quan cpu_top vs cpu_top_weighted": float(np.corrcoef(usage["cpu_top"], usage["cpu_top_weighted"])[0, 1]),
    }


def utilization(grid: pd.DataFrame, cap: dict, col: str = "cpu_top_weighted") -> pd.Series:
    """Tỉ lệ sử dụng CPU của cả cell (0..1) theo từng chu kỳ 5 phút."""
    kind = "cpu" if col.startswith("cpu") else "memory"
    return (grid[col] / float(cap[f"{kind}_capacity"])).rename(f"util_{kind}")


def edge_report(util: pd.Series, k: int = 3) -> pd.DataFrame:
    """So sánh k chu kỳ đầu/cuối với trung vị: chu kỳ dở dang ở biên trace thường lệch hẳn."""
    med = float(util.median())
    rows = [("đầu", i, util.iloc[i]) for i in range(k)] + [("cuối", i, util.iloc[i]) for i in range(-k, 0)]
    return pd.DataFrame(
        [{"biên": b, "vị trí": i, "util": v, "so với trung vị": v / med if med else np.nan} for b, i, v in rows]
    )


def acf_at(y: pd.Series, lags=(1, BINS_PER_HOUR, BINS_PER_DAY)) -> dict:
    """Tự tương quan tại các độ trễ; NaN bị bỏ theo từng cặp."""
    return {f"ACF({lag})": float(y.autocorr(lag)) for lag in lags}


def baseline_errors(y: pd.Series, train_frac: float = 0.7, season: int = BINS_PER_DAY) -> pd.DataFrame:
    """So ba baseline rẻ trên phần cuối chuỗi (chia theo thời gian, không xáo trộn).

    skill = 1 - MAE(mô hình) / MAE(Mean train). Dương nghĩa là tốt hơn đoán trung bình.
    """
    n_tr = int(len(y) * train_frac)
    test = y.iloc[n_tr:]
    preds = {
        "Mean(train)": pd.Series(y.iloc[:n_tr].mean(), index=test.index),
        "Naive (5 phút trước)": y.shift(1).iloc[n_tr:],
        "Seasonal-naive (hôm qua)": y.shift(season).iloc[n_tr:],
    }
    rows = {}
    for name, p in preds.items():
        ok = test.notna() & p.notna()
        err = (test[ok] - p[ok]).to_numpy()
        rows[name] = {"MAE": np.abs(err).mean(), "RMSE": np.sqrt((err ** 2).mean()), "số điểm": int(ok.sum())}
    out = pd.DataFrame(rows).T
    out["skill so với Mean"] = 1 - out["MAE"] / out.loc["Mean(train)", "MAE"]
    return out


# ------------------------------------------------------------ điểm kiểm tra
def danh_gia_go_no_go(metrics: dict) -> tuple[bool, list[str]]:
    """Quyết định có đi tiếp sang bước mô hình hay không.

    metrics gồm các khóa:
      "tỉ lệ trống"        : tỉ lệ chu kỳ 5 phút không có bản ghi (0..1)
      "ACF(1)", "ACF(288)" : tự tương quan ở độ trễ 5 phút và 1 ngày
      "skill naive"        : skill của Naive so với Mean(train) trên phần test
      "skill seasonal"     : skill của Seasonal-naive so với Mean(train)

    Trả về (đi_tiếp, lý_do): đi_tiếp=True nếu đạt mọi điều kiện,
    lý_do là danh sách câu giải thích cho từng điều kiện đạt/không đạt.
    """
    # Cùng ngưỡng với GO_RULES trong notebook nộp bài (mục 1.3 và 3.3).
    # "skill seasonal" chỉ ghi lại để tham khảo: trên dữ liệu Rossi, Seasonal-naive
    # thường kém Naive vì mức tải trôi giữa các ngày, nên không dùng làm điều kiện chặn.
    bat_buoc = [
        ("tỉ lệ trống", metrics["tỉ lệ trống"], lambda v: v <= 0.01, "≤ 0,01"),
        ("ACF(1)", metrics["ACF(1)"], lambda v: v >= 0.5, "≥ 0,5"),
        ("skill naive", metrics["skill naive"], lambda v: v >= 0.2, "≥ 0,2"),
    ]
    ly_do = []
    for ten, gia_tri, dat, nguong in bat_buoc:
        ly_do.append(f"{'ĐẠT' if dat(gia_tri) else 'KHÔNG ĐẠT'}: {ten} = {gia_tri:.3f} (yêu cầu {nguong})")
    for ten in ("ACF(288)", "skill seasonal"):
        if ten in metrics:
            ly_do.append(f"THAM KHẢO: {ten} = {metrics[ten]:.3f}")
    di_tiep = all(dat(gia_tri) for _, gia_tri, dat, _ in bat_buoc)
    return di_tiep, ly_do
