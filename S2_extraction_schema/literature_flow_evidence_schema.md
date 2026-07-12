# Literature-to-Flow Evidence Schema

生成日期：2026-07-09

本文定义从 fNIRS 文献提取表到 fnirs-flow 节点库的中间层。目标不是把每篇文献直接变成一个 flow，而是把文献方法拆成可追溯、可组合、可验证的 method atom，再根据证据等级生成参数候选、preset node、风险规则和报告清单。

机器可读 schema：`schemas/literature_flow_evidence.schema.json`

## 1. 核心原则

文献证据进入 flow 系统前必须先分流：

| 证据类型 | 进入对象 | 说明 |
|---|---|---|
| 可执行方法步骤 | `MethodAtom` | 例如 OD、TDDR、bandpass、MBLL、GLM、Pearson connectivity |
| 参数值或范围 | `ParameterCandidate` | 先作为候选，不自动升级为强默认 |
| 方法学风险 | `RiskRuleCandidate` | 例如 ML window split、缺失 contrast、缺失 Fisher z |
| 综述/指南/共识 | `ReportingRequirement` | 优先进入报告清单和最低报告集 |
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

当前阶段建议绝大多数参数使用 `conditional` 或 `no`。尤其是 QC 阈值、运动校正阈值、短通道参数、GLM contrast 和 ML 性能设置，不应直接升级为全局默认。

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

## 7. 推荐 CSV 中间表

如果继续用 CSV 管理中间层，建议新增以下文件：

```text
outputs/literature_extraction/method_atoms.csv
outputs/literature_extraction/parameter_candidates.csv
outputs/literature_extraction/flow_slot_contracts.csv
outputs/literature_extraction/risk_rule_candidates.csv
outputs/literature_extraction/reporting_requirements.csv
outputs/literature_extraction/node_evidence_links.csv
outputs/literature_extraction/readiness_profiles.csv
```

这些表与 JSON schema 同构；CSV 中复杂字段使用 JSON 字符串。

## 8. 下一轮提取优先级

下一轮不要继续扩大低相关 pending 文献。优先处理：

1. 244 条 `include_for_code_reconstruction=true` 的直接候选。
2. 83 条 ML leakage 风险记录。
3. QC、filter、motion correction、short-channel 几何字段缺口。
4. task GLM 的 design matrix、contrast、nuisance、multiple comparison。
5. resting/hyperscanning 的 connectivity metric、frequency band、null model。
6. 175 条 `conditional` 证据，转成 risk rule 或 reporting requirement。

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
