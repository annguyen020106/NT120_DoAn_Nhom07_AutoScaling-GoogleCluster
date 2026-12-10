-- Tải CPU/RAM của một cell, gom theo chu kỳ 5 phút (300 s = 300.000.000 µs).
--
-- top_level = instance KHÔNG chạy bên trong alloc set. Đây là bộ lọc mà notebook
-- chính thức của Google dùng khi tính usage:
--   (alloc_collection_id IS NULL OR alloc_collection_id = 0)
-- Truy vấn giữ cả số liệu chưa lọc (cpu_all, n_all) để đo xem việc không lọc
-- làm tải tăng bao nhiêu (bản Kaggle của đồ án cũ không lọc).
--
-- w = phần của chu kỳ 5 phút mà cửa sổ đo phủ được (cửa sổ ngắn < 5 phút thì w < 1).
-- Notebook của Google bỏ hẳn các cửa sổ < 5 phút; ở đây giữ cả hai cách
-- (cpu_top: cộng thẳng, cpu_top_weighted: nhân trọng số w) để so sánh.
--
-- Chỉ đọc 5 cột (start_time, end_time, alloc_collection_id, average_usage.cpus,
-- average_usage.memory) để giảm số GB BigQuery phải quét.
WITH u AS (
  SELECT
    start_time,
    end_time,
    (alloc_collection_id IS NULL OR alloc_collection_id = 0) AS top_level,
    average_usage.cpus   AS cpu,
    average_usage.memory AS mem,
    LEAST(GREATEST(end_time - start_time, 0), 300000000) / 300000000 AS w
  FROM `google.com:google-cluster-data`.clusterdata_2019_{cell}.instance_usage
)
SELECT
  DIV(start_time, 300000000)     AS bin_5min,
  SUM(IF(top_level, cpu, 0))     AS cpu_top,
  SUM(IF(top_level, cpu * w, 0)) AS cpu_top_weighted,
  SUM(IF(top_level, mem, 0))     AS mem_top,
  SUM(IF(top_level, mem * w, 0)) AS mem_top_weighted,
  SUM(cpu)                       AS cpu_all,
  COUNTIF(top_level)             AS n_top,
  COUNT(*)                       AS n_all,
  COUNTIF(top_level AND end_time - start_time < 300000000) AS n_top_short
FROM u
GROUP BY bin_5min
ORDER BY bin_5min
