# `toolkit.yml`

Every pipeline repository has a `toolkit.yml` at its root. It is the single source for the pipeline's catalog metadata: the README, the landing page and the release tooling read the display name, category, image, tested platforms, I/O standard and DOI from here, so nobody hand-types them elsewhere.

## Example

```yaml
display_name: Example Pipeline
category: association   # phenotyping | association | meta-analysis | prs | annotation | heritability | post-gwas
description: One line, user-facing.
image: pennbiobank/example-pipeline
platforms_tested: [local-docker]
io_standard: v0
doi: null
zenodo_concept_id: null
```

## Fields

| Field | Type | Description |
|---|---|---|
| `display_name` | string | Human-readable pipeline name, used as the README title and in the catalog. |
| `category` | string | Exactly one of the values below. |
| `description` | string | One line, user-facing. |
| `image` | string | Container image repository without a tag, in the form `pennbiobank/<name>`. Release tags are `pennbiobank/<name>:<version>`; `:latest` is pushed from 1.0.0 on only. |
| `platforms_tested` | list of strings | Platforms where the pipeline has actually been run, for example `local-docker`. List only what was tested. |
| `io_standard` | string | Version of the [I/O standards](v0/) the pipeline's inputs and outputs follow, for example `v0`. It must match the `io_standard` written to `manifest.json`. |
| `doi` | string or `null` | Zenodo DOI of the pipeline. `null` until one exists. A DOI is created only for major releases (X.0.0, X >= 1) of public repositories. |
| `zenodo_concept_id` | string or `null` | Zenodo concept record ID that groups all versions of the pipeline. `null` until the first DOI is created. |

## Allowed `category` values

| Value | Meaning |
|---|---|
| `phenotyping` | Builds phenotype tables from source data. |
| `association` | Runs association tests (GWAS, ExWAS, gene-based tests). |
| `meta-analysis` | Combines summary statistics across cohorts. |
| `prs` | Polygenic risk score construction or evaluation. |
| `annotation` | Annotates variants or results. |
| `heritability` | Heritability and genetic correlation estimates. |
| `post-gwas` | Downstream analysis of association results. |

## Rules

- Versions are not stored here. The pipeline version comes from the release tag and is managed by release-please.
- `doi` and `zenodo_concept_id` are added by a PR, using the values printed by the release job (the release job does not commit them).
- A change to `io_standard` that is not backward compatible is a major release.
