# Risk rules and reporting requirements

The v2.0.0 literature snapshot contains two kinds of checks. The [17 risk-rule candidates](risk_rule_candidates.csv) describe conditions that trigger review. The [13 reporting requirements](reporting_requirements.csv) identify information needed to interpret a workflow.

| Table | Fields | How to read the values |
|---|---|---|
| Risk rules | `rule_id`, `condition`, `severity`, `review_required`, `suggested_action` | Seven records carry the label `fatal`, four `high`, four `medium` and two `low`. Fifteen are marked for review. |
| Reporting requirements | `requirement_id`, `required_fields`, `report_section`, `priority` | Ten records are marked `required` and three `recommended` within the applicable scenario. |

## Example for short channels

In the [workflow contracts](../S3_methodatom_traceability/flow_slot_contracts.csv), `short_channel_slot` lists `RULE_sc_geometry` in `risk_rule_ids`. The rule flags use of short-channel regression without a documented geometry or selection rule. Filtering the reporting table by the same `target_flow_slot` gives `REQ_short_channel`, which describes what to report. These entries explain the intended check. An execution record is needed to determine what ran in a specific analysis.

The [earlier evidence links](../S3_methodatom_traceability/atom_evidence_links.csv) contain 57 rows classified as risk rules with no individual target ID. Keep the rule definitions and link counts separate when tracing a specific claim.

## Software evaluation

For fnirs-flow v1.3.3 use the seven [runtime risk rules](../execution_evidence/v1.3.3/registry/risk_rule_candidates.csv) and eight [runtime reporting requirements](../execution_evidence/v1.3.3/registry/reporting_requirements.csv). The [registry guide](../execution_evidence/v1.3.3/registry/README.md) describes their provenance. The [execution index](../execution_evidence/v1.3.3/README.md#reading-the-records) explains how to interpret the generated methods reports.
