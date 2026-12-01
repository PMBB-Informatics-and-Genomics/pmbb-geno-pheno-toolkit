# Phenotype table (I/O standard v0)

The phenotype table holds one row per sample with the phenotypes and the covariates used in association testing. It is the wide table written by phenotyping pipelines and read by association pipelines.

## Format

- Plain text, tab-separated (`.tsv`), UTF-8, one header row, one row per sample.
- Comma-separated (`.csv`) is accepted for compatibility if the file extension is `.csv`. Pipelines detect the delimiter from the extension.
- **Missing values:** the literal string `NA`. Empty cells are read as `NA` but writers must emit `NA`.
- Column names are case-sensitive, contain no spaces or tabs, and are unique.

## Columns

| Column | Type | Required | Description |
|---|---|---|---|
| `sample_id` | string | yes | Unique sample identifier, first column. Read as text. Matches the `sample_id` of the [sample sheet](sample-sheet.md) and the genotype data. |
| binary phenotype | integer | optional | `1` = case, `0` = control, `NA` = missing or excluded. No other values. |
| quantitative phenotype | number | optional | Decimal or scientific notation, `NA` for missing. |
| categorical covariate | string or integer | optional | Level labels or integer codes, `NA` for missing. |
| continuous covariate | number | optional | `NA` for missing. |

Phenotype and covariate columns can appear in any order after `sample_id`.

## Standard covariate names

Pipelines take covariate column names as parameters, so these names are conventions that make configs portable rather than requirements:

| Column | Type | Meaning |
|---|---|---|
| `sex` | integer | `1` = male, `2` = female, `NA` = unknown or not reported (PLINK convention). |
| `age` | number | Age in years at the reference date of the analysis. |
| `genotype_pc1` ... `genotype_pc10` | number | Genetic principal components. |

## Phenotype manifest (companion file)

Phenotyping pipelines also write a `phenotype_manifest.tsv` that describes the columns of the table. Columns of the manifest:

| Column | Type | Description |
|---|---|---|
| `column_name` | string | Name of the column in the phenotype table. |
| `phenotype` | string | Name of the phenotype that produced the column. |
| `data_type` | string | Type of the column, for example binary, quantitative or categorical. |
| `code` | string | Source code the column was built from, if any. |
| `warnings` | string | Warnings raised while building the column. |

## Rules

- Never code a missing value as `-9`, `.`, empty-string-only or `0`. Use `NA`.
- A binary phenotype with `0` for "not recorded" must say so in the pipeline documentation; in the table, `0` always means a confirmed control.
- Row order is not significant. Writers sort by `sample_id`.
