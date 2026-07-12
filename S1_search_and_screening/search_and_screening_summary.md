# S1. Evidence scope and comparator corpus

## Purpose

This directory documents the PubMed search definitions, screening snapshots, organized full-text download audit, extraction-table counts, and the NeuroImage toolbox/software papers used to inform the manuscript's software-paper framing.

## Included material

The nine PubMed module searches were run on 2026-07-06. `search_queries.json`, `search_queries.md`, and `query_index.csv` preserve the exact search text, module-level counts, and PubMed URLs. The searches yielded 11,694 module-level records and 7,997 unique PMIDs after deduplication. `search_summary.csv` provides the module counts.

The 151-record core screening snapshot contains 107 include, 40 exclude, and 4 needs-review decisions. This is a targeted software-evidence screening stage, not a final PRISMA systematic-review corpus.

`organized_download_audit.json` records a separate organized corpus of 1,562 records: 1,547 HTML files were downloaded and matched the manifest, and 15 records lacked local HTML. Downloaded HTML is not redistributed here.

`neuroimage_toolbox_software_PMID.csv` contains 15 comparator records with publication date, software name, article title, journal, DOI, PMID, and PubMed URL. The table supports comparison of manuscript structure and software-reporting conventions; it is not a systematic review of neuroimaging software.

The 1,638-row public runtime source index is provided separately at `../S3_methodatom_traceability/sources.csv`. Public DOI, PubMed, or PMC locators replace local extraction paths.

## Screening boundary

The development evidence base was PubMed-centered and was assembled to derive candidate software objects and reporting checks. The dated query log and a screening decision summary are included, but the repository does not contain a complete full-text exclusion table or a finalized PRISMA flow. It therefore must not be used to claim exhaustive literature coverage or a completed systematic review.

The evidence supports the narrower claim that the released MethodAtoms, ParameterCandidates, RiskRuleCandidates, and ReportingRequirements retain structured source identifiers and provenance links.

## Extraction-table count audit

The 10 core development CSV tables contain 16,997 parsed data rows in the audited snapshot. An earlier status report stated 17,882, but its own per-table counts sum to 16,997. `extraction_table_counts.json` records the table-level counts and correction. Manuscript text should use 16,997 unless a different immutable extraction snapshot is archived and documented.

## Excluded source material

Downloaded PDFs, OCR-derived full text, publisher HTML, and local parsing files are excluded. Reviewers can resolve public bibliographic records through DOI, PMID, or PMCID fields in the runtime source index.
