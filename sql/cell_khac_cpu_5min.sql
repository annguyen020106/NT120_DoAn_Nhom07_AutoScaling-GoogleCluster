-- Chuỗi CPU 5 phút cho các cell tự trích thêm (b, g, h), cùng cách cộng với cell e.
-- Đổi <cell> thành b, g hoặc h. Đã chạy ngày 11/12/2026 trên project nt120-517306, trong hạn mức miễn phí:
--   g: 215,2 GB   h: 228,3 GB   b: 232,1 GB   (mỗi cell trả về 8.929 dòng)
-- Kết quả: data/bigquery/gc19_<cell>_bigquery_5min.csv; chuỗi sạch: data/cell_<cell>_cpu_5min.csv
-- Cột n_qua_3_cua_so đếm bản ghi dài hơn 3 cửa sổ (nếu khác 0 thì cách chia 3 phần bị thiếu); cả 3 cell đều bằng 0.
WITH u AS (
  SELECT start_time AS s, end_time AS e, average_usage.cpus AS c,
         (alloc_collection_id IS NULL OR alloc_collection_id = 0) AS na,
         DIV(start_time, 300000000) AS w0
  FROM `google.com:google-cluster-data`.clusterdata_2019_<cell>.instance_usage
  WHERE end_time > start_time
)
SELECT p.w,
       SUM(p.v) AS cpu_all_tl,
       SUM(IF(na, p.v, 0)) AS cpu_noalloc_tl,
       COUNTIF(p.k = 0) AS n_dong,
       SUM(IF(p.k = 2, 1, 0)) AS n_tran_3_cua_so,
       SUM(IF(p.k = 0 AND e > (w0 + 3) * 300000000, 1, 0)) AS n_qua_3_cua_so
FROM u, UNNEST([
  STRUCT(0 AS k, w0 AS w, c * (LEAST(e, (w0 + 1) * 300000000) - s) / 300000000 AS v),
  STRUCT(1 AS k, w0 + 1 AS w, c * GREATEST(0, LEAST(e, (w0 + 2) * 300000000) - (w0 + 1) * 300000000) / 300000000 AS v),
  STRUCT(2 AS k, w0 + 2 AS w, c * GREATEST(0, e - (w0 + 2) * 300000000) / 300000000 AS v)
]) AS p
WHERE p.k = 0 OR p.v > 0
GROUP BY p.w
ORDER BY p.w;

-- Sức chứa CPU (đọc 3,3 MB): b 7.582,02 NCU (10.047 máy); g 7.963,13 (12.796); h 10.317,02 (11.592); e 7.266,94 (14.122)
SELECT cell, SUM(cpu_cap) AS cpu_capacity, COUNT(*) AS n_machines FROM (
  SELECT 'b' cell, machine_id, MAX(capacity.cpus) cpu_cap FROM `google.com:google-cluster-data`.clusterdata_2019_b.machine_events GROUP BY machine_id
  UNION ALL SELECT 'g', machine_id, MAX(capacity.cpus) FROM `google.com:google-cluster-data`.clusterdata_2019_g.machine_events GROUP BY machine_id
  UNION ALL SELECT 'h', machine_id, MAX(capacity.cpus) FROM `google.com:google-cluster-data`.clusterdata_2019_h.machine_events GROUP BY machine_id
  UNION ALL SELECT 'e', machine_id, MAX(capacity.cpus) FROM `google.com:google-cluster-data`.clusterdata_2019_e.machine_events GROUP BY machine_id
) GROUP BY cell ORDER BY cell;
