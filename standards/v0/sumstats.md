# Summary statistics (I/O standard v0)

Association pipelines write per-variant summary statistics in the [GWAS-SSF](https://www.ebi.ac.uk/gwas/docs/summary-statistics-format) layout (the GWAS Catalog standard), using its column names.

## Format

- Plain text, tab-separated, UTF-8, one header row, one row per variant per analysis. Gzip-compressed (`.tsv.gz`) is allowed.
- Missing values are the literal string `NA`.
- Column names are lower case, exactly as below.

## Columns

| Column | Type | Required | Description |
|---|---|---|---|
| `chromosome` | string | yes | Chromosome without a `chr` prefix: `1`-`22`, `X`, `Y`, `MT`. |
| `base_pair_location` | integer | yes | 1-based position. |
| `effect_allele` | string | yes | Allele the effect size refers to. |
| `other_allele` | string | yes | The other allele. |
| `beta` | number | yes | Effect size for the effect allele (log odds ratio for binary traits). |
| `standard_error` | number | yes | Standard error of `beta`. |
| `effect_allele_frequency` | number | yes | Frequency of the effect allele, 0 to 1. |
| `p_value` | number | yes | P-value, 0 to 1, in scientific notation if needed. |
| `variant_id` | string | yes | Variant identifier, for example `chr:pos:ref:alt` or an rsID. |
| `n` | integer | yes | Number of samples used for the variant. |

Additional columns (for example allele counts, case and control counts, imputation quality) may follow the columns above. Their names are lower case with underscores. Readers must ignore columns they do not know.

## Rules

- One file per phenotype and cohort combination unless the pipeline documents otherwise; the manifest names the format `gwas-ssf`.
- `beta` and `effect_allele_frequency` always refer to `effect_allele`.
