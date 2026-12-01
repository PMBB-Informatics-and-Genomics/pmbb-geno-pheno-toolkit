<!--
INSTRUCTIONS FOR THE AI WRITER (delete this block in the finished README):
- Fill prose only. Never edit anything between the params:start / params:end markers; CI regenerates it from nextflow_schema.json.
- Versions, DOIs and image tags come only from toolkit.yml and the GitHub releases. Never invent or hand-type them.
- Keep the section order below. Replace every <placeholder>. Remove a section's guidance comment once filled.
-->

# <display_name>

[![CI](https://github.com/PMBB-Informatics-and-Genomics/<repo>/actions/workflows/ci.yml/badge.svg)](https://github.com/PMBB-Informatics-and-Genomics/<repo>/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/PMBB-Informatics-and-Genomics/<repo>)](https://github.com/PMBB-Informatics-and-Genomics/<repo>/releases)
[![DOI](https://zenodo.org/badge/DOI/<doi from toolkit.yml>.svg)](https://doi.org/<doi from toolkit.yml>)

<!-- Omit the DOI badge until toolkit.yml has a non-null `doi` (only major releases >= 1.0.0 of public repos get one). -->

## Overview

<!-- 2-4 sentences: what the pipeline does, which toolkit category it belongs to (toolkit.yml `category`), what a user gets out. -->

## Quick start

```bash
nextflow run PMBB-Informatics-and-Genomics/<repo> -r vX.Y.Z -profile docker -params-file params.yaml
```

<!-- Minimal params.yaml example with the required parameters only. -->

## Installation

- [Nextflow](https://www.nextflow.io/) >= 24.04.3
- Docker or Singularity/Apptainer. The container image is `pennbiobank/<x>:<version>`; the version matches the pipeline release tag.

## Inputs

<!-- Describe each input and link to the I/O standard version listed in toolkit.yml `io_standard`, for example:
[Sample sheet](https://github.com/PMBB-Informatics-and-Genomics/pmbb-geno-pheno-toolkit/blob/main/standards/v0/sample-sheet.md),
[Phenotype table](https://github.com/PMBB-Informatics-and-Genomics/pmbb-geno-pheno-toolkit/blob/main/standards/v0/phenotype-table.md),
[Summary statistics](https://github.com/PMBB-Informatics-and-Genomics/pmbb-geno-pheno-toolkit/blob/main/standards/v0/sumstats.md). -->

## Parameters

<!-- params:start -->
<!-- params:end -->

## Outputs

<!-- List the output files, their formats (as named in the I/O standard) and where they are written under --outdir. -->

Every run also writes `manifest.json` to the output directory. It records the pipeline name and version, the I/O standard version, the start time, the parameters used and a list of the output files. Its format is defined by [`manifest.schema.json`](https://github.com/PMBB-Informatics-and-Genomics/pmbb-geno-pheno-toolkit/blob/main/standards/v0/manifest.schema.json).

## Profiles and platforms

<!-- List the available profiles (for example docker, singularity) and the platforms in toolkit.yml `platforms_tested`. -->

## Testing

<!-- How to run the bundled tests (nf-test) and the stub run, and where the test data lives. -->

## Upgrading

<!-- Notes for moving between releases; link to the changelog. Follow the versioning rules: a major release means params, inputs or outputs changed incompatibly. -->

If this pipeline was moved to a new repository or reset (a "swap") and you previously pulled it with Nextflow, the cached copy may be stale. Clear it before running again:

```bash
nextflow drop PMBB-Informatics-and-Genomics/<repo>
```

## Citation

<!-- Cite the Zenodo DOI from toolkit.yml. If `doi` is null, cite the repository URL and release tag. See CITATION.cff. -->

## Changelog

See [CHANGELOG.md](CHANGELOG.md) and the [GitHub releases](https://github.com/PMBB-Informatics-and-Genomics/<repo>/releases).
