-- Chuỗi CPU 5 phút của cell e (Google Cluster Data 2019), tính hai phiên bản trong một lần đọc.
-- Đã chạy ngày 11/12/2026 trên project nt120-517306: đọc 155,8 GB (145 GiB), trả về 8.929 dòng.
-- Kết quả: data/bigquery/gc19_e_bigquery_5min.csv
SELECT DIV(start_time, 300000000) AS w,                     -- số thứ tự cửa sổ 5 phút
       SUM(average_usage.cpus) AS cpu_all,                  -- không loại đếm trùng
       SUM(IF(alloc_collection_id IS NULL OR alloc_collection_id = 0,
              average_usage.cpus, 0)) AS cpu_noalloc        -- loại phần chạy trong alloc set
FROM `google.com:google-cluster-data`.clusterdata_2019_e.instance_usage
GROUP BY w
ORDER BY w

-- ===== Bản dùng chính: cộng theo thời lượng đo (bỏ đỉnh nhọn giả) =====
-- Đã chạy ngày 11/12/2026: đọc 207,7 GB (193 GiB), 8.929 dòng. Kết quả nằm ở các cột *_tl
-- của data/bigquery/gc19_e_bigquery_5min.csv; chuỗi sạch ở data/cell_e_cpu_5min.csv.
-- Mỗi bản ghi được chia vào tối đa 3 cửa sổ 5 phút theo phần thời gian nằm trong từng cửa sổ.
-- UNNEST giúp chỉ đọc bảng một lần (dùng UNION ALL cho 3 phần sẽ đọc bảng 3 lần).
WITH u AS (
  SELECT start_time AS s, end_time AS e, average_usage.cpus AS c,
         (alloc_collection_id IS NULL OR alloc_collection_id = 0) AS na,
         DIV(start_time, 300000000) AS w0
  FROM `google.com:google-cluster-data`.clusterdata_2019_e.instance_usage
  WHERE end_time > start_time
)
SELECT p.w,
       SUM(p.v) AS cpu_all_tl,
       SUM(IF(na, p.v, 0)) AS cpu_noalloc_tl,
       COUNTIF(p.k = 0) AS n_dong,
       SUM(IF(p.k = 2, 1, 0)) AS n_tran_3_cua_so
FROM u, UNNEST([
  STRUCT(0 AS k, w0 AS w, c * (LEAST(e, (w0 + 1) * 300000000) - s) / 300000000 AS v),
  STRUCT(1 AS k, w0 + 1 AS w, c * GREATEST(0, LEAST(e, (w0 + 2) * 300000000) - (w0 + 1) * 300000000) / 300000000 AS v),
  STRUCT(2 AS k, w0 + 2 AS w, c * GREATEST(0, e - (w0 + 2) * 300000000) / 300000000 AS v)
]) AS p
WHERE p.k = 0 OR p.v > 0
GROUP BY p.w
ORDER BY p.w;

-- ===== Sức chứa CPU của cell e (1 MB): 7.266,94 NCU, 14.122 máy =====
