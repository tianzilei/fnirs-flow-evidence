# Literature searches and screening

This directory documents the searches used to develop the [v2.0.0 literature library](../S5_validation_and_qa/library_manifest.json). The software evaluation uses a separately versioned [runtime registry](../execution_evidence/v1.3.3/registry/README.md).

## How to read the counts

| Record set | Count | What was counted |
|---|---:|---|
| [PubMed searches](search_summary.csv) on 6 July 2026 | 11,694 | Retrieved records summed over nine modules, including overlap |
| Unique PubMed IDs | 7,997 | Deduplicated count reported during development. The full result lists are outside this snapshot. |
| [Core screening decisions](screening_summary.json) | 151 | 107 included, 40 excluded and four requiring review |
| [Organized download audit](organized_download_audit.json) | 1,562 | 1,547 local HTML files matched the manifest and 15 were missing |
| [Extraction audit](extraction_table_counts.json) | 16,997 | Data rows across ten development tables, excluding headers |
| [Literature source index](../S3_methodatom_traceability/sources.csv) | 1,637 | Public source records with a DOI, PMID or PMCID |
| [NeuroImage software comparators](neuroimage_toolbox_software_PMID.csv) | 15 | Examples used to examine software reporting conventions |

The screening, download and extraction audits used different record sets. Their counts cannot be subtracted to infer exclusions between stages. The targeted search supports the provenance of candidate methods, parameters and reporting checks. A complete full-text exclusion log and PRISMA flow are unavailable.

## Search and extraction records

The [readable search log](search_queries.md), [JSON definitions](search_queries.json) and [CSV index](query_index.csv) preserve the nine queries and URLs. Live PubMed results can change. Use the dated counts when comparing the modules.

The 12 July [count audit](extraction_table_counts.json) corrected a development report that gave 17,882 rows. The ten table counts sum to 16,997. The [field dictionary](../S2_extraction_schema/literature_extraction_tables.md) explains the row units. The public snapshot includes these definitions and counts, selected objects and evidence links. It excludes the full development tables, downloaded articles, publisher HTML, OCR text and parser files.

See [method traceability](../S3_methodatom_traceability/README.md) for an example of following a method to a source.
