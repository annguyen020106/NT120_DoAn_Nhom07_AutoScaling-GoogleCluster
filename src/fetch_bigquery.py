"""Lấy chuỗi tải 5 phút của một cell trace Google 2019 từ BigQuery.

Cách dùng (chạy từ thư mục gốc của đồ án):

    python src/fetch_bigquery.py --project <PROJECT_ID> --cell a            # chỉ ước tính GB sẽ quét
    python src/fetch_bigquery.py --project <PROJECT_ID> --cell a --run      # chạy thật, lưu CSV vào data/

Lần đầu chạy, trình duyệt sẽ mở để đăng nhập Google (pydata-google-auth).
Script luôn chạy thử (dry run) trước và in số GB sẽ quét; chỉ khi có --run mới
chạy truy vấn thật. BigQuery sandbox miễn phí 1 TB truy vấn mỗi tháng.

Cách khác không cần Python: dán nội dung sql/*.sql (thay {cell} bằng a..h) vào
BigQuery console, rồi "Save results" -> CSV vào data/ với đúng tên file bên dưới.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SQL_DIR = ROOT / "sql"
DATA_DIR = ROOT / "data"
CELLS = "abcdefgh"
SCOPES = ["https://www.googleapis.com/auth/cloud-platform"]

QUERIES = {
    # tên file SQL -> mẫu tên file CSV đầu ra
    "01_cell_capacity.sql": "cell_{cell}_capacity.csv",
    "02_usage_5min.sql": "cell_{cell}_usage_5min.csv",
}


def load_sql(name: str, cell: str) -> str:
    return (SQL_DIR / name).read_text(encoding="utf-8").replace("{cell}", cell)


def main() -> None:
    # Console Windows mặc định cp1252 không in được tiếng Việt.
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")

    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--project", required=True, help="Project ID Google Cloud dùng để chạy truy vấn (tính quota)")
    ap.add_argument("--cell", default="a", choices=list(CELLS), help="Cell của trace 2019 (a..h)")
    ap.add_argument("--run", action="store_true", help="Chạy truy vấn thật (mặc định chỉ dry run)")
    args = ap.parse_args()

    # Import trễ để `--help` vẫn chạy được khi chưa cài thư viện.
    import pandas_gbq
    import pydata_google_auth
    from google.cloud import bigquery

    creds = pydata_google_auth.get_user_credentials(SCOPES)
    client = bigquery.Client(project=args.project, credentials=creds)
    DATA_DIR.mkdir(exist_ok=True)

    total_gb = 0.0
    for sql_name, out_pattern in QUERIES.items():
        sql = load_sql(sql_name, args.cell)
        job = client.query(sql, job_config=bigquery.QueryJobConfig(dry_run=True, use_query_cache=False))
        gb = job.total_bytes_processed / 1e9
        total_gb += gb
        print(f"[dry run] {sql_name}: sẽ quét {gb:,.1f} GB")
    print(f"Tổng: {total_gb:,.1f} GB (hạn mức sandbox: 1.000 GB/tháng)")

    if not args.run:
        print("Chưa chạy thật. Thêm --run để chạy và lưu CSV.")
        return

    for sql_name, out_pattern in QUERIES.items():
        out = DATA_DIR / out_pattern.format(cell=args.cell)
        df = pandas_gbq.read_gbq(load_sql(sql_name, args.cell), project_id=args.project, credentials=creds)
        df.to_csv(out, index=False)
        print(f"Đã lưu {len(df):,} dòng -> {out.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
