> **Superseded.** This was a pre-publication placeholder. The published EAGLE-SDN deposit is [doi:10.5281/zenodo.25393979](https://doi.org/10.5281/zenodo.25393979), with its package in [../eagle-sdn-v2](../eagle-sdn-v2/README.md). Author: Nisar Ali (sole author). The notes below are kept as a historical record.

# EAGLE-SDN — Publication Deposit Candidate

This directory contains metadata and release instructions for the verified EAGLE-SDN research package. The downloadable deposit candidate is prepared separately and is not yet a public DOI deposit.

## Contents
- Anonymous 9-page manuscript PDF and LaTeX source.
- Experiment implementation, archived per-seed outputs, result tables, figures and validation scripts.
- Audit report documenting what was rerun and what was only checked.
- SHA-256 manifest.

## Evidence and limitations
The supplied archives contained 10,200 routing-model result rows. The 1,000 core runs were rerun on 18 December 2026. Other archived groups were checked for row counts, missing values, uniqueness and documented consistency, but were not all rerun from scratch. This is not a live Mininet/Open vSwitch/OpenFlow deployment.

The model is a conditional fluid-model simulation. Attack labels are idealized and delay is a heuristic proxy. Detector operating-point recall is low (3/29 flood windows); broad detection generalization is not supported.

## Dataset rights
The InSDN dataset archive is excluded from the deposit candidate because its supplied notice identifies it as CC BY-NC 4.0. The original attribution/licence notice is retained. Obtain the dataset from its original source and comply with its licence.

## Mandatory human-author checks before public deposit
The manuscript is anonymized. Confirm all authors and author order, affiliations, corresponding author, contributions, funding, conflicts, ethics/data statements, and journal/preprint policy. Do not infer coauthors or affiliations. Review the AI assistance disclosure and accept responsibility for all code and claims.

No DOI has been assigned. This directory is not a claim of Zenodo publication.
