-- Tổng dung lượng CPU/RAM của một cell (đơn vị chuẩn hóa của trace).
-- Theo truy vấn query_cell_capacity trong notebook chính thức của Google
-- (github.com/google/cluster-data, clusterdata_analysis_colab.ipynb).
-- Lưu ý: lấy MAX theo từng máy trên toàn trace, nên là cận trên nếu có máy
-- được thêm/bớt giữa tháng.
SELECT
  SUM(cpu_cap)    AS cpu_capacity,
  SUM(memory_cap) AS memory_capacity,
  COUNT(*)        AS n_machines
FROM (
  SELECT
    machine_id,
    MAX(capacity.cpus)   AS cpu_cap,
    MAX(capacity.memory) AS memory_cap
  FROM `google.com:google-cluster-data`.clusterdata_2019_{cell}.machine_events
  GROUP BY machine_id
)
