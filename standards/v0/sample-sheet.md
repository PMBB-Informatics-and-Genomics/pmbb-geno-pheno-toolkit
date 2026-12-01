# Sample sheet (I/O standard v0)

The sample sheet lists the samples a run may use and says which cohort each sample belongs to. A cohort is any named subset of samples that is analysed separately, for example an ancestry group, a sex-stratified subset or the full set.

## Format

- Plain text, tab-separated (`.tsv`), UTF-8, one header row, one row per sample.
- Comma-separated (`.csv`) is accepted for compatibility if the file extension is `.csv`. Pipelines detect the delimiter from the extension.
- Missing values are empty cells (readers also accept the literal `NA`).

## Columns

| Column | Type | Required | Description |
|---|---|---|---|
| `sample_id` | string | yes | Unique sample identifier. Read as text, never as a number, so leading zeros and prefixes are preserved. Must be unique within the file and must match the identifiers in the genotype data and the phenotype table. |
| `<cohort_name>` | integer `0`/`1` | one or more | One column per cohort. `1` = the sample is a member of the cohort, `0` = not a member. Cohort names are free text without spaces or tabs. Never empty. |

Example:

```
sample_id	cohort_all	cohort_group1	cohort_group2
S0001	1	1	0
S0002	1	0	1
```

## Rules

- A sample may belong to several cohorts.
- Every `sample_id` in a phenotype table that is analysed with this sheet must appear in the sheet. Samples absent from the sheet are not analysed.
- Column names are case-sensitive.
