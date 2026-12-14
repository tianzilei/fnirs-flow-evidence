# 从文献提取记录到工作流对象

原始结构设计于 2026 年 7 月 9 日。本文说明如何把[提取表](literature_extraction_tables.md)中的方法拆成可追溯的工作流对象，并记录候选参数、适用场景和报告要求。

[JSON 结构文件](literature_flow_evidence.schema.json)接受 `0.1.0` 和 `0.2.0` 两个结构版本。后者引入 `AtomEvidenceLink` 和 `target_atom_type`。公开文献快照为 [v2.0.0](../S5_validation_and_qa/library_manifest.json)，实验使用的软件为 [fnirs-flow v1.3.3](../execution_evidence/v1.3.3/registry/README.md)。

## 1. 核心原则

下表说明证据与对象之间的对应关系。

| 证据类型 | 进入对象 | 说明 |
|---|---|---|
| 可执行方法步骤 | `MethodAtom` | 例如 OD、TDDR、bandpass、MBLL、GLM、Pearson connectivity |
| 参数值或范围 | `ParameterCandidate` | 先作为候选，不自动升级为强默认 |
| 方法学风险 | `RiskRuleCandidate` | 例如 ML window split、缺失 contrast、缺失 Fisher z |
| 综述/指南/共识 | `ReportingRequirement` | 优先进入报告清单和最低报告集 |
| 来源与对象的证据关系 | `AtomEvidenceLink` | 记录来源 ID、证据用途和可用的目标 ID |
| 节点库映射 | `NodeEvidenceLink` | 把 atom、参数、风险和报告要求链接到 node template |
| flow 位置约束 | `FlowSlotContract` | 限制某个 slot 允许放入哪些 node/operation |

不得把 review/guideline 中的示例参数直接写成可执行默认值。不得用文献频率直接替代项目默认值；频率只能提高候选优先级。

## 2. MethodAtom

`MethodAtom` 是最小可组合方法单元。提取时应把一篇文献的方法拆成多个 atom。

示例：

```text
raw intensity -> optical density -> wavelet motion correction -> bandpass -> MBLL
```

应拆为：

```text
optical_density
wavelet_motion_correction
bandpass_filter
mbll_conversion
```

### 必填字段

| field | description |
|---|---|
| atom_id | 全局唯一 ID，例如 `atom-PMC1234567-bandpass-01` |
| study_id | 来源研究 ID |
| domain | acquisition、qc、preprocessing、analysis、machine_learning 等 |
| scenario | task、resting_state、hyperscanning、machine_learning、general 等 |
| operation | 原子操作，例如 `bandpass_filter`、`first_level_glm` |
| target_flow_slot | 对应 flow slot，例如 `filter_slot` |
| target_atom_type | 对应节点类型，例如 `bandpass_filter` |
| input_schema | 输入对象，例如 `OpticalDensityData` |
| output_schema | 输出对象，例如 `OpticalDensityData` |
| parameters | 机器可读参数对象 |
| parameter_status | 每个参数的状态 |
| evidence_use | `method_atom`、`preset_node`、`risk_rule` 等 |
| evidence_refs | 至少一条 evidence_quotes 追溯 |
| readiness_status | `ready`、`needs_attention`、`blocked` |
| missing_for_execution | 还缺哪些字段才能执行 |

### parameter_status 取值

| value | meaning |
|---|---|
| reported | 文献明确报告 |
| inferred | 从多处文本谨慎推断 |
| candidate | 作为候选值，不能自动当默认 |
| project_default | 来自本项目默认或软件默认，不是文献报告 |
| missing | 执行需要但文献未报告 |
| not_applicable | 对该文献或场景不适用 |

## 3. ParameterCandidate

`ParameterCandidate` 用于保存文献中出现的参数值、范围或常见设置。

### 升级规则

| promote_to_default | 使用条件 |
|---|---|
| yes | 多篇高可信全文支持，参数定义一致，且不依赖场景或设备 |
| conditional | 只在特定场景、设备、任务或数据类型下使用 |
| no | 只作为候选、敏感性分析或文献说明 |

[文献快照的 562 个候选参数](../S3_methodatom_traceability/parameter_candidates.csv)和[软件注册表的 475 个候选参数](../execution_evidence/v1.3.3/registry/parameter_candidates.csv)均标记为 `promote_to_default=no`。应用时需结合研究设计和设备条件核对。

## 4. FlowSlotContract

Flow slot 是受控 flow 的功能位置。它限制该位置允许放入哪些 operation、node type、输入输出 schema 和风险规则。

### 推荐 P0 slot

| slot_id | input_schema | output_schema | allowed operations |
|---|---|---|---|
| `data_import_slot` | `FilePath` | `RawData` | snirf_reader、bids_import、nirx_reader、hitachi_reader |
| `metadata_validation_slot` | `RawData` | `ValidatedMetadata` | raw_metadata_validation、bids_required_fields_check |
| `acquisition_qc_slot` | `RawData` | `RawData` | source_detector_distance_check、channel_type_check |
| `optical_density_slot` | `RawData` | `OpticalDensityData` | optical_density |
| `signal_qc_slot` | `OpticalDensityData` | `QualityControlledData` | sci_check、cv_check、snr_check、bad_channel_marking |
| `motion_correction_slot` | `OpticalDensityData` | `OpticalDensityData` | tddr、wavelet、spline、ica、pca |
| `filter_slot` | `OpticalDensityData` or `HaemoglobinData` | same as input | bandpass、lowpass、highpass |
| `short_channel_slot` | `HaemoglobinData` | `HaemoglobinData` | short_channel_regression、physiology_regression |
| `mbll_slot` | `OpticalDensityData` | `HaemoglobinData` | beer_lambert_law |
| `task_glm_slot` | `HaemoglobinData` + `DesignSpec` | `GLMResults` | design_matrix、first_level_glm、contrast |
| `resting_connectivity_slot` | `HaemoglobinData` | `ConnectivityMatrix` | pearson、coherence、plv、wtc、graph_metric |
| `ml_validation_slot` | `FeatureMatrix` | `ModelEvaluation` | subject_wise_split、nested_cv、external_test |
| `reporting_slot` | `RunArtifacts` | `ReportingChecklist` | methods_report、risk_register、reproducibility_manifest |

## 5. Readiness Profiles

Readiness profile 用于替代“只要有行就是 ready”的宽松检查。每个目标 node type 都必须有最小字段集。

### 5.1 motion correction node

必需字段：

```text
preprocessing_methods.input_signal
preprocessing_methods.output_signal
preprocessing_methods.motion_correction
preprocessing_methods.motion_correction_domain
preprocessing_methods.preprocessing_step_sequence
preprocessing_methods.parameter_values_extracted
evidence_quotes.linked_field
evidence_quotes.evidence_level
evidence_quotes.quote_or_summary
```

高优先级缺口：

```text
motion detection threshold
application signal domain
software function or package
whether correction happened before or after filtering
```

### 5.2 filter node

必需字段：

```text
preprocessing_methods.input_signal
preprocessing_methods.output_signal
preprocessing_methods.filter_low_hz
preprocessing_methods.filter_high_hz
preprocessing_methods.filter_type_order
preprocessing_methods.preprocessing_step_sequence
evidence_quotes.quote_or_summary
```

如果只报告 “band-pass filtered” 但没有频率边界，`readiness_status=needs_attention`，不能进入强默认。

### 5.3 QC node

必需字段：

```text
preprocessing_methods.raw_qc_metrics
preprocessing_methods.qc_thresholds
preprocessing_methods.bad_channel_rule
preprocessing_methods.channel_exclusion_summary
acquisition.source_detector_distance_mm
evidence_quotes.quote_or_summary
```

如果只有 SCI/CV/SNR 名称但无阈值，生成 `ParameterCandidate` 和 `RiskRuleCandidate`，不要生成 ready node。

### 5.4 short-channel / physiology node

必需字段：

```text
acquisition.short_channels_n
acquisition.short_channel_distance_mm
acquisition.short_channel_geometry_detail
acquisition.short_channel_selection_rule
preprocessing_methods.short_channel_regression
preprocessing_methods.systemic_physiology_regression
preprocessing_methods.preprocessing_step_sequence
```

如果短通道存在但几何或选择规则缺失，节点可以作为可选模块，但必须触发 warning。

### 5.5 task GLM node

必需字段：

```text
analysis_methods.design_matrix_spec
analysis_methods.hrf_model
analysis_methods.nuisance_regressors
analysis_methods.contrast_spec
analysis_methods.group_model_spec
analysis_methods.multiple_comparison_control
```

缺少 contrast 时，不得生成 ready GLM preset；只能生成 reporting requirement 或 needs-attention node。

### 5.6 resting connectivity node

必需字段：

```text
analysis_methods.connectivity_metric
analysis_methods.frequency_band_hz
analysis_methods.resting_connectivity_details
analysis_methods.null_model_or_permutation
analysis_methods.sensitivity_analyses
```

如果文献只报告 “functional connectivity” 而未说明 metric，写 `connectivity_metric=not_reported`，并触发 reporting 风险。

### 5.7 hyperscanning node

必需字段：

```text
analysis_methods.hyperscanning_details
analysis_methods.connectivity_metric
analysis_methods.null_model_or_permutation
analysis_methods.frequency_band_hz
analysis_methods.validation_unit
```

必须区分 subject、dyad、group、trial、window。缺少 pseudo-dyad/permutation/null model 时，风险等级至少为 medium。

### 5.8 ML validation node

必需字段：

```text
analysis_methods.validation_unit
analysis_methods.ml_split_strategy
analysis_methods.cv_scheme
analysis_methods.train_validation_test_split
analysis_methods.preprocessing_inside_cv
analysis_methods.performance_metrics
analysis_methods.leakage_risk
```

如果 `validation_unit` 是 trial 或 window，且同一 subject 可同时进入训练和测试，`leakage_risk=high`。如果 preprocessing 或 feature selection 是否在 fold 内拟合不清楚，`readiness_status=needs_attention`，不得标为低风险。

## 6. Evidence Use Routing

提取完成后，每条证据必须选择一个主要用途。

| evidence_use | 进入对象 | 例子 |
|---|---|---|
| method_atom | `MethodAtom` | TDDR、bandpass、MBLL |
| parameter_candidate | `ParameterCandidate` | 0.01-0.2 Hz、SCI 0.8 |
| preset_node | `NodeEvidenceLink` | evidence-backed bandpass preset |
| risk_rule | `RiskRuleCandidate` | trial-wise ML split leakage |
| reporting_requirement | `ReportingRequirement` | 必须报告 source-detector distance |
| background_only | 不进入节点库 | 引言中的一般领域背景 |
| exclude | 不使用 | 非功能性 NIRS 或来源不足 |

## 7. 公开表之间的关联

1. 从[方法表](../S3_methodatom_traceability/method_atoms.csv)取得 `atom_id`，在[证据链接表](../S3_methodatom_traceability/atom_evidence_links.csv)中筛选 `target_object_type=method_atom`，再按 `target_object_id` 匹配。
2. 通过 `source_id` 查询[文献来源](../S3_methodatom_traceability/sources.csv)。外部手册的例外见[追溯示例](../S3_methodatom_traceability/README.md)。
3. 缺少目标 ID 时，查看方法本身的 `evidence_refs`，保留其原有证据层级。部分字段只说明综合来源，不能据此推定某一篇论文直接支持该方法。
4. 结合[槽位约束](../S3_methodatom_traceability/flow_slot_contracts.csv)和[风险与报告要求](../S4_risk_and_reporting_rules/README.md)检查输入、输出和必要字段。

## 8. 复核重点

开发期的复核项目涵盖代码重建候选、机器学习数据泄漏、质量控制、滤波、运动校正和短通道几何信息。任务 GLM 需核对设计矩阵、对比、混杂项和多重比较。静息态和超扫描需核对连接指标、频段和零模型。公开快照的实际条目数及复核状态以[质量汇总](../S5_validation_and_qa/library_summary.csv)为准。

## 9. 单篇提取输出判断

完成一篇文献后，至少回答：

```text
这篇文献能支持哪个 flow slot？
能拆成哪些 MethodAtom？
每个 atom 的 input/output schema 是什么？
哪些参数是 reported，哪些只是 inferred/candidate？
哪些字段缺失会阻塞执行？
这篇文献更适合作为 node、参数候选、风险规则还是报告要求？
每个关键判断是否有 evidence_quotes 支持？
```

如果无法回答这些问题，该文献不应进入 evidence-backed node library，只能作为背景或待复核证据。
