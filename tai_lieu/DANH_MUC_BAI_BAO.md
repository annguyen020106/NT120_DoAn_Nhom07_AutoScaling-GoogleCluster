# Danh mục bài báo sử dụng Google cluster trace

Tạo ngày 2026-12-10. Nguồn danh sách: (1) OpenAlex – 480 công trình trích dẫn *Borg: the Next Generation* (bài giới thiệu trace 2019), lọc còn những bài có nhắc tới Google cluster trace trong tiêu đề/tóm tắt; (2) arXiv – tìm `Google cluster`, `Borg trace`, `Google Borg` trong tóm tắt.

**Lưu ý:** danh sách KHÔNG đầy đủ tuyệt đối – nhiều bài chỉ nhắc tới dataset trong thân bài nên không lọt bộ lọc tóm tắt. Cột *Trace* được đoán tự động bằng cách tìm từ khoá trong toàn văn PDF (`2019`, `2011`; `google?` = có nhắc Google trace nhưng không rõ bản nào; trống = chưa có PDF). Phân loại chủ đề cũng tự động theo từ khoá, cần đọc lại khi trích dẫn.

Tổng: **93 bài**, đã tải **54 PDF** vào `bai_bao/`. Các bài 🔒/❌ có thể lấy qua thư viện trường (IEEE Xplore, ScienceDirect).

## Thống kê theo chủ đề

| Chủ đề | Số bài |
|---|---|
| Xếp lịch, dispatch, công bằng | 41 |
| Dự đoán lỗi / độ tin cậy | 25 |
| Dự báo tải & auto-scaling | 15 |
| Sinh workload / mô phỏng / benchmark | 4 |
| Năng lượng / carbon | 4 |
| Phân tích đặc điểm trace | 2 |
| Khác | 2 |

## Xếp lịch, dispatch, công bằng

| # | Năm | Trace | Tình trạng | Tiêu đề | Link |
|---|---|---|---|---|---|
| 007 | 2026 |  | 🔒 không có bản mở | DRL-AGOCS: A Deep Reinforcement Learning-Augmented Cloud Workload Simulator for Adaptive Resource Scheduling | [DOI](https://doi.org/10.1109/csmla70906.2026.11724534) |
| 008 | 2026 | google? | ✅ đã tải | [Data Center Power Flexibility Characterization: A DeepSets Reinforcement Learning Approach](bai_bao/008_2026_data_center_power_flexibility_characterization_a.pdf) | [link](https://arxiv.org/pdf/2611.11155v1) |
| 010 | 2026 |  | ❌ tải lỗi | Hybrid Fuzzy Spark Lion Whale Algorithm for Energy-Efficient Resource Allocation and Task Migration in Cloud Data Centers | [DOI](https://doi.org/10.32604/cmc.2026.084063) |
| 012 | 2026 |  | 🔒 không có bản mở | Improving Nonpreemptive Multiserver Job Scheduling with Quickswap | [DOI](https://doi.org/10.1145/3797823.3797827) |
| 014 | 2026 | google? | ✅ đã tải | [LLM-Based Multi-Agent Collaboration for Constrained Multi-Objective Container Placement](bai_bao/014_2026_llmbased_multiagent_collaboration_for_constrained_multiobjective.pdf) | [link](https://arxiv.org/pdf/2610.07030v1) |
| 018 | 2026 |  | 🔒 không có bản mở | Research on storage early warning and scheduling for cloud data centers based on spatial-temporal graph atlas and dynamic extreme value theory | [DOI](https://doi.org/10.1186/s13677-026-00983-6) |
| 023 | 2026 | 2019 | ✅ đã tải | [Throughput-Optimal Multiresource-Job Scheduling with Continuous Requirement Distribution](bai_bao/023_2026_throughputoptimal_multiresourcejob_scheduling_with_continuous_requirement.pdf) | [DOI](https://doi.org/10.48550/arxiv.2605.21715) |
| 025 | 2026 |  | ❌ tải lỗi | WORKLOADAWARE: A Resource Allocation and Consolidation Technique for Heterogeneous Clouds | [DOI](https://doi.org/10.1109/tsc.2026.3734089) |
| 026 | 2026 | 2019 | ✅ đã tải | [When Does Learning Beat Heuristics? A Case Study in Kubernetes Scheduler Score Plugins](bai_bao/026_2026_when_does_learning_beat_heuristics_a.pdf) | [DOI](https://doi.org/10.48550/arxiv.2609.22142) |
| 027 | 2025 | google? | ✅ đã tải | [A Taxonomy of Schedulers -- Operating Systems, Clusters and Big Data Frameworks](bai_bao/027_2025_a_taxonomy_of_schedulers_operating_systems.pdf) | [link](https://arxiv.org/pdf/2511.01860v1) |
| 030 | 2025 |  | ❌ tải lỗi | BackFillMe: An Energy and Performance Efficient Virtual Machine Scheduler for IaaS Datacenters | [DOI](https://doi.org/10.1109/tsc.2025.3539190) |
| 031 | 2025 | 2019 | ✅ đã tải | [Balancing Fairness and Performance in Multi-User Spark Workloads with Dynamic Scheduling (extended version)](bai_bao/031_2025_balancing_fairness_and_performance_in_multiuser.pdf) | [link](https://arxiv.org/pdf/2510.15485v1) |
| 032 | 2025 | google? | ✅ đã tải | [Carbon-Aware Computing for Data Centers with Probabilistic Performance Guarantees](bai_bao/032_2025_carbonaware_computing_for_data_centers_with.pdf) | [DOI](https://doi.org/10.1109/tpwrs.2025.3630499) |
| 033 | 2025 | 2019 | ✅ đã tải | [Dispatching Odyssey: Exploring Performance in Computing Clusters under Real-world Workloads](bai_bao/033_2025_dispatching_odyssey_exploring_performance_in_computing.pdf) | [DOI](https://doi.org/10.23919/itc-3665175.2025.11078624) |
| 035 | 2025 |  | 🔒 không có bản mở | Energy-Aware Job Profiling and Mediation for Cloud and 6G Orchestration | [DOI](https://doi.org/10.1109/6gnet68413.2025.11314128) |
| 037 | 2025 | 2019+2011 | ✅ đã tải | [Enhancing Cluster Scheduling in HPC: A Continuous Transfer Learning for Real-Time Optimization](bai_bao/037_2025_enhancing_cluster_scheduling_in_hpc_a.pdf) | [DOI](https://doi.org/10.1109/ipdpsw66978.2025.00056) |
| 041 | 2025 |  | ❌ tải lỗi | Improving Multiresource Job Scheduling with Markovian Service Rate Policies | [DOI](https://doi.org/10.1145/3744970.3727290) |
| 043 | 2025 | google? | ✅ đã tải | [MOHAF: A Multi-Objective Hierarchical Auction Framework for Scalable and Fair Resource Allocation in IoT Ecosystems](bai_bao/043_2025_mohaf_a_multiobjective_hierarchical_auction_framework.pdf) | [link](https://arxiv.org/pdf/2508.14830v1) |
| 046 | 2025 | 2019 | ✅ đã tải | [“Two-Stagification”: Job Dispatching in Large-Scale Clusters via a Two-Stage Architecture](bai_bao/046_2025_twostagification_job_dispatching_in_largescale_clusters.pdf) | [DOI](https://doi.org/10.1109/medcomnet65822.2025.11103543) |
| 047 | 2024 |  | ❌ tải lỗi | Analyzing the impact of various parameters on job scheduling in the Google cluster dataset | [DOI](https://doi.org/10.1007/s10586-024-04377-8) |
| 049 | 2024 |  | 🔒 không có bản mở | Cluster Workload Allocation: A Predictive Approach Leveraging Machine Learning Efficiency | [DOI](https://doi.org/10.1109/access.2024.3520422) |
| 050 | 2024 |  | 🔒 không có bản mở | Data-Driven Workload Generation Based on Google Data Center Measurements | [DOI](https://doi.org/10.1109/hpsr62440.2024.10635925) |
| 051 | 2024 | google? | ✅ đã tải | [Dynamic Scheduling Strategies for Resource Optimization in Computing Environments](bai_bao/051_2024_dynamic_scheduling_strategies_for_resource_optimization.pdf) | [link](https://arxiv.org/pdf/2412.17301v1) |
| 052 | 2024 |  | 🔒 không có bản mở | Exploring Enhanced Dominant Resource Fairness Using Linear Programming Calculated Weights | [DOI](https://doi.org/10.1109/ucc63386.2024.00031) |
| 054 | 2023 |  | 🔒 không có bản mở | A Framework for Characterizing Very Large Cloud Workload Traces with Unsupervised Learning | [DOI](https://doi.org/10.1109/cloud60044.2023.00023) |
| 055 | 2023 | 2011 | ✅ đã tải | [An AI-Driven VM Threat Prediction Model for Multi-Risks Analysis-Based Cloud Cybersecurity](bai_bao/055_2023_an_aidriven_vm_threat_prediction_model.pdf) | [link](https://arxiv.org/pdf/2308.09578v1) |
| 060 | 2023 | 2019 | ✅ đã tải | [RLQ: Workload Allocation With Reinforcement Learning in Distributed Queues](bai_bao/060_2023_rlq_workload_allocation_with_reinforcement_learning.pdf) | [DOI](https://doi.org/10.1109/tpds.2022.3231981) |
| 065 | 2022 |  | 🔒 không có bản mở | Fairness constraint efficiency optimization for multiresource allocation in a cluster system serving internet of things | [DOI](https://doi.org/10.1002/dac.5395) |
| 066 | 2022 |  | ❌ tải lỗi | Machine learning regression to boost scheduling performance in hyper-scale cloud-computing data centres | [DOI](https://doi.org/10.1016/j.jksuci.2022.04.008) |
| 074 | 2020 | 2011 | ✅ đã tải | [Decentralized Edge-to-Cloud Load-balancing: Service Placement for the Internet of Things](bai_bao/074_2020_decentralized_edgetocloud_loadbalancing_service_placement_for.pdf) | [link](https://arxiv.org/pdf/2005.00270v3) |
| 077 | 2020 | 2011 | ✅ đã tải | [Flex: Closing the Gaps between Usage and Allocation](bai_bao/077_2020_flex_closing_the_gaps_between_usage.pdf) | [link](https://arxiv.org/pdf/2006.01354v1) |
| 079 | 2020 | google? | ✅ đã tải | [Online Distributed Job Dispatching with Outdated and Partially-Observable Information](bai_bao/079_2020_online_distributed_job_dispatching_with_outdated.pdf) | [link](https://arxiv.org/pdf/2012.13756v1) |
| 080 | 2020 | google? | ✅ đã tải | [Online Resource Procurement and Allocation in a Hybrid Edge-Cloud Computing System](bai_bao/080_2020_online_resource_procurement_and_allocation_in.pdf) | [link](https://arxiv.org/pdf/2001.08956v1) |
| 081 | 2019 | 2011 | ✅ đã tải | [Machine Learning Based Prediction and Classification of Computational Jobs in Cloud Computing Centers](bai_bao/081_2019_machine_learning_based_prediction_and_classification.pdf) | [link](https://arxiv.org/pdf/1903.03759v1) |
| 082 | 2019 | 2011 | ✅ đã tải | [No Delay: Latency-Driven, Application Performance-Aware, Cluster Scheduling](bai_bao/082_2019_no_delay_latencydriven_application_performanceaware_cluster.pdf) | [link](https://arxiv.org/pdf/1903.07114v3) |
| 083 | 2019 | google? | ✅ đã tải | [Redundancy Scheduling in Systems with Bi-Modal Job Service Time Distribution](bai_bao/083_2019_redundancy_scheduling_in_systems_with_bimodal.pdf) | [link](https://arxiv.org/pdf/1908.02415v2) |
| 085 | 2018 | 2011 | ✅ đã tải | [SGX-Aware Container Orchestration for Heterogeneous Clusters](bai_bao/085_2018_sgxaware_container_orchestration_for_heterogeneous_clusters.pdf) | [link](https://arxiv.org/pdf/1805.05847v2) |
| 086 | 2017 | google? | ✅ đã tải | [SLO-aware Colocation of Data Center Tasks Based on Instantaneous Processor Requirements](bai_bao/086_2017_sloaware_colocation_of_data_center_tasks.pdf) | [link](https://arxiv.org/pdf/1709.01384v1) |
| 088 | 2016 | google? | ✅ đã tải | [Optimizing egalitarian performance in the side-effects model of colocation for data center resource management](bai_bao/088_2016_optimizing_egalitarian_performance_in_the_sideeffects.pdf) | [link](https://arxiv.org/pdf/1610.07339v3) |
| 095 | 2013 | google? | ✅ đã tải | [Dominant Resource Fairness in Cloud Computing Systems with Heterogeneous Servers](bai_bao/095_2013_dominant_resource_fairness_in_cloud_computing.pdf) | [link](https://arxiv.org/pdf/1308.0083v1) |
| 096 | 2012 | google? | ✅ đã tải | [Mathematical Frameworks for Pricing in the Cloud: Revenue, Fairness, and Resource Allocations](bai_bao/096_2012_mathematical_frameworks_for_pricing_in_the.pdf) | [link](https://arxiv.org/pdf/1212.0022v2) |

## Dự đoán lỗi / độ tin cậy

| # | Năm | Trace | Tình trạng | Tiêu đề | Link |
|---|---|---|---|---|---|
| 001 | 2026 |  | 🔒 không có bản mở | A CNN and BiLSTM Network for Predicting Job Failures in Dynamic Cloud Workloads | [DOI](https://doi.org/10.1051/e3sconf/202673502005) |
| 002 | 2026 | google? | ✅ đã tải | [ATLAS: Alibaba Dataset and Benchmark for Learning-Augmented Scheduling](bai_bao/002_2026_atlas_alibaba_dataset_and_benchmark_for.pdf) | [link](https://proceedings.iclr.cc/paper_files/paper/2026/file/de15d58b049530fe7df634f71e47164b-Paper-Conference.pdf) |
| 003 | 2026 |  | ❌ tải lỗi | Calibration Under Extreme Imbalance: A Multi-Cluster Benchmark for Operational Queue Delay Prediction | [DOI](https://doi.org/10.36227/techrxiv.177041829.96464119/v1) |
| 004 | 2026 |  | 🔒 không có bản mở | Cloud Uptime Archive: Open-Access Availability Data of Web, Cloud, and Gaming Services | [DOI](https://doi.org/10.1109/tpds.2026.3673519) |
| 009 | 2026 | google? | ✅ đã tải | [Decentralized Task Scheduling in Distributed Systems: A Deep Reinforcement Learning Approach](bai_bao/009_2026_decentralized_task_scheduling_in_distributed_systems.pdf) | [link](https://arxiv.org/pdf/2603.24738v1) |
| 011 | 2026 |  | 🔒 không có bản mở | Hybrid ML models for task-failure prediction on google cluster traces | [DOI](https://doi.org/10.1007/s00607-026-01718-w) |
| 017 | 2026 |  | 🔒 không có bản mở | Predicting and mitigating early job failures in cloud data centers | [DOI](https://doi.org/10.1186/s13677-026-00961-y) |
| 019 | 2026 |  | 🔒 không có bản mở | SMTcheck: Accurate SMT Interference Prediction to Improve Scheduling Efficiency in Datacenters | [DOI](https://doi.org/10.1109/hpca68181.2026.11408462) |
| 034 | 2025 | google? | ✅ đã tải | [Efficient and Scalable Self-Healing Databases Using Meta-Learning and Dependency-Driven Recovery](bai_bao/034_2025_efficient_and_scalable_selfhealing_databases_using.pdf) | [link](https://arxiv.org/pdf/2507.13757v3) |
| 036 | 2025 |  | 🔒 không có bản mở | Enhancing Cloud Job Failure Prediction With a Novel Multilayer Voting-Based Framework | [DOI](https://doi.org/10.1109/access.2025.3593808) |
| 039 | 2025 | google? | ✅ đã tải | [Formal and Empirical Study of Metadata-Based Profiling for Resource Management in the Computing Continuum](bai_bao/039_2025_formal_and_empirical_study_of_metadatabased.pdf) | [link](https://arxiv.org/pdf/2504.20740v1) |
| 040 | 2025 |  | 🔒 không có bản mở | Funky: Cloud-Native FPGA Virtualization and Orchestration | [DOI](https://doi.org/10.1145/3772052.3772226) |
| 045 | 2025 | 2011 | ✅ đã tải | [Simulating Dynamic Cloud Marketspaces: Modeling Spot Instance Behavior and Scheduling with CloudSim Plus](bai_bao/045_2025_simulating_dynamic_cloud_marketspaces_modeling_spot.pdf) | [DOI](https://doi.org/10.48550/arxiv.2511.18137) |
| 056 | 2023 |  | 🔒 không có bản mở | Cloud Service Failure Prediction on Google’s Borg Cluster Traces Using Traditional Machine Learning | [DOI](https://doi.org/10.1109/synasc61333.2023.00029) |
| 058 | 2023 |  | 🔒 không có bản mở | Joint Optimization of Training Job Placement and SFC Orchestration for ML Services in ZTN | [DOI](https://doi.org/10.1109/gcwkshps58843.2023.10464559) |
| 061 | 2022 | 2011 | ✅ đã tải | [A High Availability Management Model based on VM Significance Ranking and Resource Estimation for Cloud Applications](bai_bao/061_2022_a_high_availability_management_model_based.pdf) | [link](https://arxiv.org/pdf/2211.16117v1) |
| 067 | 2022 | 2019+2011 | ✅ đã tải | [Missing data analysis and prediction: A Google cluster case study](bai_bao/067_2022_missing_data_analysis_and_prediction_a.pdf) | [DOI](https://doi.org/10.21203/rs.3.rs-1694484/v1) |
| 068 | 2022 |  | ❌ tải lỗi | Predicting machine behavior from Google cluster workload traces | [DOI](https://doi.org/10.1002/cpe.7559) |
| 070 | 2022 | 2011 | ✅ đã tải | [Towards a consistent interpretation of AIOps models](bai_bao/070_2022_towards_a_consistent_interpretation_of_aiops.pdf) | [link](https://arxiv.org/pdf/2202.02298v1) |
| 072 | 2021 | 2011 | ✅ đã tải | [REMR: A Reliability Evaluation Method for Dynamic Edge Computing Network under Time Constraints](bai_bao/072_2021_remr_a_reliability_evaluation_method_for.pdf) | [link](https://arxiv.org/pdf/2112.01913v1) |
| 075 | 2020 | google? | ✅ đã tải | [Efficient Replication for Straggler Mitigation in Distributed Computing](bai_bao/075_2020_efficient_replication_for_straggler_mitigation_in.pdf) | [link](https://arxiv.org/pdf/2006.02318v2) |
| 084 | 2019 | google? | ✅ đã tải | [Straggler Mitigation at Scale](bai_bao/084_2019_straggler_mitigation_at_scale.pdf) | [link](https://arxiv.org/pdf/1906.10664v2) |
| 087 | 2017 | google? | ✅ đã tải | [Straggler Mitigation by Delayed Relaunch of Tasks](bai_bao/087_2017_straggler_mitigation_by_delayed_relaunch_of.pdf) | [link](https://arxiv.org/pdf/1710.00414v1) |
| 091 | 2015 | google? | ✅ đã tải | [Efficient Straggler Replication in Large-scale Parallel Computing](bai_bao/091_2015_efficient_straggler_replication_in_largescale_parallel.pdf) | [link](https://arxiv.org/pdf/1503.03128v3) |
| 093 | 2015 | google? | ✅ đã tải | [Seeking Black Lining In Cloud](bai_bao/093_2015_seeking_black_lining_in_cloud.pdf) | [link](https://arxiv.org/pdf/1501.04473v1) |

## Dự báo tải & auto-scaling

| # | Năm | Trace | Tình trạng | Tiêu đề | Link |
|---|---|---|---|---|---|
| 005 | 2026 | google? | ✅ đã tải | [CloudCons: A Comprehensive End-to-End Benchmark for Cloud Resource Consolidation](bai_bao/005_2026_cloudcons_a_comprehensive_endtoend_benchmark_for.pdf) | [DOI](https://doi.org/10.48550/arxiv.2606.13513) |
| 016 | 2026 |  | 🔒 không có bản mở | PRESAGE: Uncertainty-Aware Predictive Elastic Scheduling for Cloud Analytics and GenAI Inference | [DOI](https://doi.org/10.1109/access.2026.3734498) |
| 020 | 2026 |  | ❌ tải lỗi | Smart Enterprise Cloud Computing Using Artificial Intelligence and Machine Learning Techniques: An Analytical Study of Intelligent Resource Optimization, Predictive Security, and Business Automation | [DOI](https://doi.org/10.25258/ijddt.16.57s.174) |
| 021 | 2026 |  | 🔒 không có bản mở | TR-GAN: Data-Augmentation-Aware Transformer-Rectification-Based Generative Adversarial Networks for Long-Term Cloud Workload Forecasting | [DOI](https://doi.org/10.1109/tcc.2026.3679330) |
| 022 | 2026 | 2019 | ✅ đã tải | [The Impact of Short-horizon CPU Forecasting on Predictive Autoscaling for Cloud-native Ecosystems](bai_bao/022_2026_the_impact_of_shorthorizon_cpu_forecasting.pdf) | [DOI](https://doi.org/10.12720/jait.17.12.2290-2304) |
| 024 | 2026 | 2011 | ✅ đã tải | [UPDATING THE FORECASTING MODEL OF A KUBERNETES SCHEDULER ON A WORKLOAD DRIFT DETECTOR SIGNAL](bai_bao/024_2026_updating_the_forecasting_model_of_a.pdf) | [DOI](https://doi.org/10.46299/j.isjea.20260506.16) |
| 029 | 2025 | google? | ✅ đã tải | [Artificial Intelligence for Cost-Aware Resource Prediction in Big Data Pipelines](bai_bao/029_2025_artificial_intelligence_for_costaware_resource_prediction.pdf) | [link](https://arxiv.org/pdf/2510.05127v1) |
| 038 | 2025 | 2019 | ✅ đã tải | [Federated Reinforcement Learning-Based Dynamic Resource Allocation and Task Scheduling in Edge for IoT Applications](bai_bao/038_2025_federated_reinforcement_learningbased_dynamic_resource_allocation.pdf) | [DOI](https://doi.org/10.3390/s25072197) |
| 053 | 2023 | 2019 | ✅ đã tải | [A Deep Dive into the Google Cluster Workload Traces: Analyzing the Application Failure Characteristics and User Behaviors](bai_bao/053_2023_a_deep_dive_into_the_google.pdf) | [DOI](https://doi.org/10.1109/ficloud58648.2023.00023) |
| 057 | 2023 |  | 🔒 không có bản mở | Dynamic Worker Availability Prediction at the Extreme Edge | [DOI](https://doi.org/10.1109/globecom54140.2023.10437966) |
| 059 | 2023 | google? | ✅ đã tải | [Multi-granularity three-way decision scheduling optimization based on cloud cluster bursty load](bai_bao/059_2023_multigranularity_threeway_decision_scheduling_optimization_based.pdf) | [DOI](https://doi.org/10.21203/rs.3.rs-2640641/v1) |
| 062 | 2022 | 2011 | ✅ đã tải | [A proactive autoscaling and energy-efficient VM allocation framework using online multi-resource neural network for cloud data center](bai_bao/062_2022_a_proactive_autoscaling_and_energyefficient_vm.pdf) | [link](https://arxiv.org/pdf/2212.01896v1) |
| 069 | 2022 |  | 🔒 không có bản mở | Task Failure Prediction Using Machine Learning Techniques in the Google Cluster Trace Cloud Computing Environment | [DOI](https://doi.org/10.18280/mmep.090234) |
| 073 | 2021 |  | ❌ tải lỗi | Take it to the limit: peak prediction-driven resource overcommitment in datacenters | [DOI](https://doi.org/10.1145/3447786.3456259) |
| 094 | 2014 | google? | ✅ đã tải | [An NBDMMM Algorithm Based Framework for Allocation of Resources in Cloud](bai_bao/094_2014_an_nbdmmm_algorithm_based_framework_for.pdf) | [link](https://arxiv.org/pdf/1412.8028v1) |

## Sinh workload / mô phỏng / benchmark

| # | Năm | Trace | Tình trạng | Tiêu đề | Link |
|---|---|---|---|---|---|
| 028 | 2025 | 2011 | ✅ đã tải | [AGOCS -- Accurate Google Cloud Simulator Framework](bai_bao/028_2025_agocs_accurate_google_cloud_simulator_framework.pdf) | [link](https://arxiv.org/pdf/2509.26120v1) |
| 063 | 2022 |  | 🔒 không có bản mở | An inter-cell resource usage analysis of large-scale datacentre trace logs | [DOI](https://doi.org/10.1109/ucc56403.2022.00054) |
| 064 | 2022 |  | 🔒 không có bản mở | Evaluating Data-Parallel Distributed Training Strategies | [DOI](https://doi.org/10.1109/comsnets53615.2022.9668349) |
| 090 | 2015 | 2011 | ✅ đã tải | [Analysis and Clustering of Workload in Google Cluster Trace based on Resource Usage](bai_bao/090_2015_analysis_and_clustering_of_workload_in.pdf) | [link](https://arxiv.org/pdf/1501.01426v1) |

## Năng lượng / carbon

| # | Năm | Trace | Tình trạng | Tiêu đề | Link |
|---|---|---|---|---|---|
| 044 | 2025 |  | 🔒 không có bản mở | Power-Aware Resource Utilization at Google Cluster Data Centers | [DOI](https://doi.org/10.1007/978-981-96-2697-7_9) |
| 078 | 2020 |  | ❌ tải lỗi | Leveraging application classes to save power in highly-utilized data centers | [DOI](https://doi.org/10.1145/3419111.3421274) |
| 089 | 2015 | 2011 | ✅ đã tải | [10 Observations on Google Cluster Trace + 2 Measures for Cluster Utilization Enhancement](bai_bao/089_2015_10_observations_on_google_cluster_trace.pdf) | [link](https://arxiv.org/pdf/1508.02111v2) |
| 092 | 2015 | google? | ✅ đã tải | [Request Prediction in Cloud with a Cyclic Window Learning Algorithm](bai_bao/092_2015_request_prediction_in_cloud_with_a.pdf) | [link](https://arxiv.org/pdf/1507.02372v1) |

## Phân tích đặc điểm trace

| # | Năm | Trace | Tình trạng | Tiêu đề | Link |
|---|---|---|---|---|---|
| 015 | 2026 | google? | ✅ đã tải | [OBASE: Object-Based Address-Space Engineering to Improve Memory Tiering](bai_bao/015_2026_obase_objectbased_addressspace_engineering_to_improve.pdf) | [DOI](https://doi.org/10.48550/arxiv.2603.00378) |
| 076 | 2020 |  | 🔒 không có bản mở | Exploring Characteristics of Inter-cluster Machines and Cloud Applications on Google Clusters | [DOI](https://doi.org/10.1109/bigdata50022.2020.9377802) |

## Khác

| # | Năm | Trace | Tình trạng | Tiêu đề | Link |
|---|---|---|---|---|---|
| 048 | 2024 |  | 🔒 không có bản mở | Burst Load Frequency Prediction Based on Google Cloud Platform Server | [DOI](https://doi.org/10.1109/tcc.2024.3449884) |
| 071 | 2021 |  | 🔒 không có bản mở | Can VM Live Migration Improve Job Throughput? Evidence from a Real World Cluster Trace | [DOI](https://doi.org/10.1007/978-3-030-92916-9_2) |
