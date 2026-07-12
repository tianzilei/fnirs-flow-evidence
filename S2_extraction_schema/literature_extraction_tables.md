# fNIRS 文献提取表格设计

字段命名使用 snake_case，布尔值使用 `true/false/unknown`，未报告使用 `not_reported`，不适用使用 `not_applicable`。所有表都保留 `notes`、`needs_review`、`extractor_id`、`extraction_date`。

## 1. sources

一行代表一个可追溯来源。

| field | required | description |
|---|---:|---|
| source_id | yes | 来源唯一 ID，例如 `SRC_PMC10001851_LOCAL` |
| study_id | yes | 关联研究 ID |
| source_type | yes | `local_pmc_html`、`pubmed`、`pmc_xml`、`publisher_html`、`pdf`、`crossref`、`semantic_scholar`、`openalex` |
| pmid | no | PubMed ID |
| pmcid | no | PMC ID |
| doi | no | DOI |
| url_or_path | yes | 开发环境中的来源 URL 或路径；公开快照仅保留可公开解析的 URL |
| access_date | yes | 在线访问或本地读取日期，`yyyy-mm-dd` |
| full_text_available | yes | `true/false/unknown` |
| content_level | yes | `full_text`、`abstract_only`、`metadata_only` |
| license | no | 开放许可或版权状态 |
| retrieval_status | yes | `ok`、`missing`、`blocked`、`paywalled`、`parse_error` |
| parser_used | no | `html`、`jats_xml`、`pdf_text`、`api_json`、`manual` |
| notes | no | 来源备注 |
| source_confidence | no | `high`、`medium`、`low`，用于标记来源可靠性 |
| local_index_consistency | no | 本地 CSV/HTML/文件名是否一致；不一致时标记原因 |

## 2. studies

一行代表一篇文章或一个完整研究。

| field | required | description |
|---|---:|---|
| study_id | yes | 研究唯一 ID |
| title | yes | 标题 |
| year | yes | 出版年 |
| journal | no | 期刊 |
| article_type | yes | `empirical`、`method`、`guideline`、`review`、`meta_analysis`、`protocol` |
| relevance_tier | yes | `core`、`high`、`medium`、`low`、`exclude` |
| study_category | yes | `core_guideline`、`method_validation`、`empirical_task`、`empirical_resting`、`real_world`、`hyperscanning`、`machine_learning`、`review` |
| research_question | no | 研究问题或目的 |
| primary_domain | no | clinical、education、cognition、social、motor、neurodevelopment、aging 等 |
| population_summary | no | 人群简述 |
| sample_size_total | no | 总样本量 |
| design_type | no | block、event、mixed、resting、naturalistic、longitudinal、cross-sectional |
| modality | no | fNIRS only、fNIRS+EEG、fNIRS+MRI、multimodal |
| key_contribution | no | 对本项目最重要贡献 |
| limitation_summary | no | 作者局限性 |
| project_use | yes | `pipeline_design`、`field_trend`、`method_support`、`risk_evidence`、`background_only` |
| notes | no | 备注 |
| full_text_review_status | no | `seed_extracted`、`full_text_checked`、`needs_second_pass` |
| planning_recommendation | no | 该文献对本项目分析计划的直接建议 |

## 3. samples

一行代表一个独立样本、cohort 或 dyad/group 样本。

| field | required | description |
|---|---:|---|
| sample_id | yes | 样本唯一 ID |
| study_id | yes | 研究 ID |
| group_label | no | 健康对照、患者组、实验组等 |
| n_participants | no | 人数 |
| n_dyads_or_groups | no | hyperscanning 中 dyad/group 数 |
| age_mean | no | 平均年龄 |
| age_range | no | 年龄范围 |
| sex_or_gender_reported | no | 报告方式 |
| clinical_status | no | 健康、疾病、诊断标准 |
| inclusion_criteria | no | 纳入标准 |
| exclusion_criteria | no | 排除标准 |
| attrition_or_exclusion_n | no | 被试排除数量 |
| attrition_or_exclusion_reason | no | 排除原因 |
| phenotype_fields_reported | no | skin_tone、hair_texture、hair_density、head_circumference 等 |
| subgroup_quality_analysis | no | 是否按表型或人口学变量分析信号质量 |
| notes | no | 备注 |

## 4. acquisition

一行代表一个采集设置。

| field | required | description |
|---|---:|---|
| acquisition_id | yes | 采集 ID |
| study_id | yes | 研究 ID |
| device_brand_model | no | 设备品牌/型号 |
| wavelengths_nm | no | 波长 |
| sampling_rate_hz | no | 采样率 |
| channels_n | no | 通道数 |
| sources_n | no | source 数 |
| detectors_n | no | detector 数 |
| short_channels_n | no | 短通道数 |
| source_detector_distance_mm | no | 常规源探距 |
| short_channel_distance_mm | no | 短通道源探距 |
| measured_regions | no | PFC、temporal、motor 等 |
| optode_localization | no | digitized、10-20、template、not_reported |
| task_or_condition | no | 任务/条件 |
| synchronized_streams | no | behavior、video、ECG、respiration、accelerometer 等 |
| data_format_reported | no | SNIRF、NIRS-BIDS、vendor、not_reported |
| notes | no | 备注 |
| short_channel_geometry_detail | no | 短通道距离、位置、数量和选择策略的自由文本 |
| optode_coordinate_availability | no | digitized coordinates、template coordinates、not_reported 等 |

## 5. preprocessing_methods

一行代表一个预处理路径。

| field | required | description |
|---|---:|---|
| preprocessing_id | yes | 预处理 ID |
| study_id | yes | 研究 ID |
| raw_qc_metrics | no | SCI、CV、SNR、saturation、dropout 等 |
| bad_channel_rule | no | 坏通道判定 |
| motion_detection | no | 运动检测方法 |
| motion_correction | no | TDDR、wavelet、spline、PCA、discard 等 |
| optical_density_conversion | no | 是否从 raw intensity 转 OD |
| mbll_dpf | no | MBLL/DPF 参数 |
| filter_settings | no | 高通/低通/带通 |
| short_channel_regression | no | `used`、`not_used`、`no_short_channels`、`not_reported` |
| systemic_physiology_regression | no | 心率、呼吸、血压、全局信号等 |
| chromophores | no | HbO、HbR、HbT |
| software | no | MNE-NIRS、Homer3、AnalyzIR、自定义 |
| software_version | no | 版本 |
| reproducibility_artifacts | no | code、data、parameters、logs、none |
| notes | no | 备注 |
| pipeline_order | no | 预处理顺序，例如 OD -> motion -> filter -> MBLL |
| parameter_values_extracted | no | 是否已提取关键参数值 |

## 6. analysis_methods

一行代表一个统计或机器学习分析。

| field | required | description |
|---|---:|---|
| analysis_id | yes | 分析 ID |
| study_id | yes | 研究 ID |
| scenario | yes | task、resting_state、real_world、hyperscanning、machine_learning、review |
| primary_outcome | no | 主要结局 |
| roi_or_channel_strategy | no | ROI、channel-wise、whole-head、network |
| model_type | no | GLM、mixed_model、correlation、coherence、graph、SVM、RF、CNN、GNN 等 |
| hrf_model | no | canonical、FIR、basis、not_applicable |
| nuisance_regressors | no | motion、short_channel、physiology、drift、global_signal |
| multiple_comparison_control | no | FDR、Bonferroni、cluster、none、not_reported |
| resting_connectivity_details | no | 频段、Fisher z、图指标 |
| hyperscanning_details | no | IBS 指标、同步误差、置换/伪同步 |
| ml_features | no | beta、time_window、connectivity、time_frequency、raw/deep |
| ml_split_strategy | no | subject-wise、trial-wise、window-wise、nested_cv、external_test |
| leakage_risk | no | low、medium、high、unclear、not_applicable |
| sensitivity_analyses | no | 已做敏感性分析 |
| notes | no | 备注 |
| validation_unit | no | ML/预测模型拆分单位：subject、session、dyad、trial、window、external_dataset |
| preprocessing_inside_cv | no | ML 中预处理和特征选择是否只在训练折内拟合 |

## 7. results_claims

一行代表一个结果或结论。

| field | required | description |
|---|---:|---|
| claim_id | yes | 结论 ID |
| study_id | yes | 研究 ID |
| analysis_id | no | 分析 ID |
| claim_type | yes | activation、connectivity、classification、method_comparison、guideline、limitation |
| claim_summary | yes | 中文概述 |
| direction | no | increase、decrease、difference、association、prediction、no_effect |
| brain_region_or_network | no | ROI/通道/网络 |
| statistic_reported | no | t、F、p、CI、effect size、accuracy、AUC 等 |
| supports_pipeline_decision | no | 支持本项目哪个 pipeline 决策 |
| caution_for_pipeline | no | 对本项目的警示 |
| notes | no | 备注 |

## 8. risk_register

一行代表一个方法学风险。

| field | required | description |
|---|---:|---|
| risk_id | yes | 风险 ID |
| study_id | yes | 研究 ID |
| risk_domain | yes | qc、motion、physiology、statistics、ml_leakage、inclusion、reporting、data_availability |
| risk_level | yes | low、medium、high、unclear |
| risk_summary | yes | 风险概述 |
| mitigation_reported | no | 作者采取的缓解措施 |
| implication_for_project | yes | 对本项目 pipeline 的含义 |
| needs_review | yes | 是否需要人工复核 |
| notes | no | 备注 |
| template_action | no | 该风险触发的模板或 pipeline 修改建议 |

## 9. evidence_quotes

一行代表一条可追溯证据。核心字段必须至少有一条证据记录。

| field | required | description |
|---|---:|---|
| evidence_id | yes | 证据 ID |
| study_id | yes | 研究 ID |
| linked_table | yes | 对应表名 |
| linked_field | yes | 对应字段名 |
| evidence_level | yes | verbatim、inferred、not_reported、not_applicable |
| quote_or_summary | yes | 短引文或中文概述 |
| source_url_or_path | yes | 开发环境中的来源 URL 或路径；公开快照不得包含私有绝对路径 |
| section_or_anchor | no | Methods、Results、Table 1、Supplement 等 |
| page_or_line | no | 页码、段落、行号、HTML anchor |
| extraction_confidence | yes | high、medium、low |
| notes | no | 备注 |
| requires_second_pass | no | 该证据是否需要全文二次复核 |

## 10. agent_tasks

一行代表一个可分配给 agent 的提取任务。

| field | required | description |
|---|---:|---|
| task_id | yes | 任务 ID |
| batch_id | yes | 批次 ID |
| study_id | no | 研究 ID |
| input_identifier | yes | PMID、PMCID、DOI、URL 或本地路径 |
| input_type | yes | csv_row、local_html、pmid、pmcid、doi、url |
| priority | yes | core、high、medium、low |
| extraction_scope | yes | metadata_only、full_extraction、methods_only、ml_only、qc_only、review_only |
| assigned_to | no | agent 或人工 |
| status | yes | todo、in_progress、done、needs_review、blocked |
| blocker | no | 阻塞原因 |
| output_files | no | 输出路径 |
| qa_status | no | pending、passed、failed |
| notes | no | 备注 |
| review_priority | no | `core`、`high`、`routine`，用于安排复核 |

## 11. v2 代码重建字段

当前 CSV 已升级到 `fnirs_extraction_schema_v2_code_reconstruction`。旧字段继续保留，用于文献综述、筛选和证据追溯；新增字段用于判断一篇文献是否足以支持后续重建可执行 fNIRS pipeline 代码。

新增字段的核心原则：

- 综述字段可以是概括性文本；代码重建字段必须尽量拆成可执行参数、单位、步骤顺序和输入输出对象。
- 不从综述、引言或背景段落中的示例参数推断本文实际代码参数。
- 如果字段来自项目默认值而非文献原文，必须标记 default/inferred，不能写成作者报告值。
- `code_reconstruction_ready=false` 是正常 first-pass 状态；只有完成二次全文核验并填好关键字段后才可改为 `true`。

### 11.1 所有主表通用新增字段

| field | description |
|---|---|
| schema_version | 当前结构版本，现为 `fnirs_extraction_schema_v2_code_reconstruction` |

### 11.2 sources 新增字段

| field | description |
|---|---|
| extraction_method | `manual_full_text_complete_read`、`rule_matched_full_text_first_pass`、`abstract_only` 等 |
| source_sections_available | 本地/在线来源中是否可读 Methods、Results、Supplement、Data availability 等 |
| supplement_status | 补充材料状态：`available_checked`、`not_available`、`not_checked` |
| full_text_parse_scope | 全文读取范围，如 complete article、metadata+abstract+body-window matching |

### 11.3 studies 新增字段

| field | description |
|---|---|
| extraction_depth | `complete_full_text_first_pass`、`matched_full_text_first_pass`、`abstract_only` |
| evidence_role | 该文献在项目中的角色：pipeline 方法证据、背景、边界案例等 |
| include_for_code_reconstruction | 是否可进入代码重建证据池：`true/false/conditional` |
| target_pipeline_scenario | 对应代码分支：task、resting_state、real_world、hyperscanning、machine_learning、review |
| code_reconstruction_priority | `high/medium/low`，用于安排二次复核 |
| second_pass_priority | `required/recommended/routine` |
| key_missing_for_code | 当前阻碍代码重建的关键缺口 |

### 11.4 acquisition 新增字段

| field | description |
|---|---|
| montage_name | montage/probe 名称或作者命名 |
| optode_count | optode 总数；不要和 channels_n 混用 |
| channel_distance_rule | 长通道距离规则或范围 |
| short_channel_selection_rule | 短通道选择、配对或回归策略 |
| probe_coverage | 覆盖区域的可执行描述，如 PFC bilateral、whole-head |
| coordinate_system | 10-20、MNI、digitized native、template 等 |
| fiducials_reported | nasion/inion/preauricular 等基准点是否报告 |
| event_marker_source | 事件来源：task log、video、behavior sensor、manual coding 等 |
| raw_data_format | SNIRF、NIRS-BIDS、vendor、MATLAB、CSV 等 |
| bids_required_fields_reported | BIDS/SNIRF 关键字段是否足以运行读取器 |
| code_reconstruction_ready | 该采集行是否足以生成读取/元数据代码 |

### 11.5 preprocessing_methods 新增字段

| field | description |
|---|---|
| input_signal | raw intensity、optical density、HbO/HbR 等 |
| output_signal | 本步骤或流程输出 |
| qc_thresholds | SCI/CV/SNR/saturation/dropout 等阈值，尽量结构化 |
| channel_exclusion_summary | 被试/通道/试次排除规则与数量 |
| motion_correction_domain | 运动校正应用在哪个信号域 |
| filter_low_hz | 高通或带通低边界；只填数字和单位 |
| filter_high_hz | 低通或带通高边界；只填数字和单位 |
| filter_type_order | Butterworth/FIR/IIR、阶数、zero-phase 等 |
| dpf_values | DPF 数值、年龄/波长依赖策略 |
| mbll_extinction_coefficients | MBLL 消光系数来源或软件默认 |
| preprocessing_step_sequence | 可执行步骤顺序，例如 `raw -> OD -> TDDR -> filter -> MBLL -> SCR` |
| software_function_or_package | 软件包和函数/API，如 `mne.preprocessing.nirs.optical_density` |
| intermediate_outputs | QC 表、bad-channel mask、OD、HbO/HbR、design matrix 等 |
| parameter_json | 机器可读参数快照；复杂流程优先填 JSON |
| evidence_trace_status | matched 值、manual summary、exact quote checked 等 |
| code_reconstruction_ready | 该预处理行是否足以生成代码 |

### 11.6 analysis_methods 新增字段

| field | description |
|---|---|
| design_matrix_spec | task GLM 事件、HRF、漂移、nuisance 和列名 |
| contrast_spec | contrast 名称、权重、主/次要对比 |
| group_model_spec | 组水平模型、随机效应、协变量 |
| autocorrelation_or_noise_model | 自相关、稳健估计、AR 模型等 |
| effect_size_metric | beta、Cohen d、partial eta2、CI 等 |
| connectivity_metric | correlation、coherence、wavelet coherence、graph metric 等 |
| frequency_band_hz | resting/hyperscanning 频段 |
| null_model_or_permutation | pseudo-dyad、circular shift、permutation 等 |
| cv_scheme | nested CV、GroupKFold、LOSO、external test 等 |
| train_validation_test_split | 训练/验证/测试拆分和边界 |
| performance_metrics | accuracy、AUC、F1、calibration、CI 等 |
| calibration_or_explainability | 校准、SHAP、feature importance、saliency 等 |
| code_module_candidate | 可映射到的代码模块：task_glm、connectivity、ml_validation 等 |
| executable_requirements | 还缺哪些信息才能执行 |
| code_reconstruction_ready | 该分析行是否足以生成代码 |

### 11.7 新增辅助表

| table | file | purpose |
|---|---|---|
| pipeline_steps | `outputs/literature_extraction/pipeline_steps.csv` | 项目级可执行 pipeline step 模板；把文献证据映射为 step_order、input_object、output_object、operation、software/API 和参数 |
| reporting_checklist | `outputs/literature_extraction/reporting_checklist.csv` | 二次全文抽取清单；用于补齐代码重建必需字段 |
| code_reconstruction_requirements | `outputs/literature_extraction/code_reconstruction_requirements.csv` | 从下游代码需求反推提取字段、默认策略和验证规则 |

### 11.8 代码重建 readiness 判断

运行：

```bash
python3 scripts/audit_code_reconstruction_readiness.py
```

输出：

- `outputs/literature_extraction/code_reconstruction_readiness_audit.md`
- `outputs/literature_extraction/code_reconstruction_readiness_issues.csv`

若某篇文献要用于实际代码默认值或 pipeline 规则，必须先解决 readiness issue 中的 critical/high 缺口，尤其是：

- raw data format、采样率、波长、源探距、事件来源；
- QC 阈值、通道/被试/试次排除规则；
- 预处理顺序、滤波低/高边界、滤波类型/阶数、MBLL/DPF；
- task GLM 的 design matrix、contrast、group model；
- resting/hyperscanning 的频段、连接指标、null model；
- ML 的 validation unit、split、nested CV 和 preprocessing-inside-CV。

## 12. v4 Flow 节点证据中间层

当前文献提取不应止步于“论文方法摘要”。为了支持 fnirs-flow 的 evidence-backed node library，二次提取结果需要继续翻译为 flow 节点证据中间层。

机器可读 schema：

```text
schemas/literature_flow_evidence.schema.json
```

人工提取与复核指南：

```text
docs/literature/literature_flow_evidence_schema.md
```

### 12.1 新增中间对象

| object | purpose |
|---|---|
| MethodAtom | 最小可组合方法单元，例如 OD、TDDR、bandpass、MBLL、GLM、Pearson connectivity |
| ParameterCandidate | 文献报告或综合得到的参数候选；不自动升级为强默认 |
| FlowSlotContract | 约束某个 flow slot 可接受的 operation、node type、输入输出和风险规则 |
| RiskRuleCandidate | 从方法学风险、综述或指南生成的验证规则候选 |
| ReportingRequirement | 从 review/guideline/报告缺口生成的最低报告要求 |
| NodeEvidenceLink | 把 atom、参数候选、风险规则和报告要求链接到 node template |
| ReadinessProfile | 定义某类 node 从文献证据进入可执行状态所需的最小字段集 |

### 12.2 推荐新增 CSV 文件

| file | description |
|---|---|
| `outputs/literature_extraction/method_atoms.csv` | 每行一个方法原子 |
| `outputs/literature_extraction/parameter_candidates.csv` | 每行一个参数候选或参数范围 |
| `outputs/literature_extraction/flow_slot_contracts.csv` | 每行一个 flow slot 合约 |
| `outputs/literature_extraction/risk_rule_candidates.csv` | 每行一个风险规则候选 |
| `outputs/literature_extraction/reporting_requirements.csv` | 每行一个报告要求 |
| `outputs/literature_extraction/node_evidence_links.csv` | 每行一个 node-template 与证据的映射 |
| `outputs/literature_extraction/readiness_profiles.csv` | 每行一个 node 类型的 readiness 字段要求 |

CSV 中复杂字段使用 JSON 字符串，例如 `parameters`、`parameter_status`、`evidence_refs`、`missing_for_execution`。

### 12.3 evidence_use 路由

每条证据必须明确用途：

| evidence_use | 路由 |
|---|---|
| method_atom | 进入 `MethodAtom` |
| parameter_candidate | 进入 `ParameterCandidate` |
| preset_node | 进入 `NodeEvidenceLink`，并等待人工确认是否进入 node library |
| risk_rule | 进入 `RiskRuleCandidate` |
| reporting_requirement | 进入 `ReportingRequirement` |
| background_only | 保留为背景，不进入节点库 |
| exclude | 排除，不进入 evidence-backed flow |

### 12.4 readiness 不再只看是否有行

`code_reconstruction_ready=true` 只能表示原始提取表有足够代码重建信息；进入 node library 还必须满足对应 `ReadinessProfile`。

例如 filter node 至少需要：

```text
input_signal
output_signal
filter_low_hz
filter_high_hz
filter_type_order
preprocessing_step_sequence
evidence quote or summary
```

ML validation node 至少需要：

```text
validation_unit
ml_split_strategy
cv_scheme
train_validation_test_split
preprocessing_inside_cv
performance_metrics
leakage_risk
```

如果字段缺失，生成 `ParameterCandidate`、`RiskRuleCandidate` 或 `ReportingRequirement`，不要生成 ready preset node。
