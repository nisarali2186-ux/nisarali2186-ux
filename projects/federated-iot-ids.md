# Lightweight Federated Intrusion Detection for IoT Edge Networks

**Category:** Federated learning, IoT security, edge intrusion detection  
**Status:** Code and results archived on Zenodo; preprint submitted to Preprints.org (ID 251357, 18 December 2026, awaiting screening). Not peer reviewed.

- **Software and results DOI:** [10.5281/zenodo.25369474](https://doi.org/10.5281/zenodo.25369474) (all versions: [10.5281/zenodo.25369473](https://doi.org/10.5281/zenodo.25369473))
- **Paper:** *Unified Evaluation of Non-IID Skew, Poisoning, and Communication Cost in Lightweight Federated Intrusion Detection for IoT Edge Networks* (sole author: Nisar Ali)

## Method

A lightweight 1-D CNN (about 18,600 parameters) trained with a class-balanced FedProx objective, median-norm clipping with coordinate-wise trimmed-mean aggregation, top-k sparsification with 8-bit quantization and error feedback, and optional DP-SGD.

## Setup

CIC-IoT2023, class-balanced sample of 60 capture files (279,486 flows, 8 classes), 20 clients, 20 rounds, 6 seeds, Dirichlet label skew from IID to α = 0.1, label-flip and scaled sign-flip poisoning at 10–30% of clients. 276 runs, 0 failures.

## Reported results (6-seed means)

| Measure | Value |
|---|---|
| Centralized macro-F1 | 0.704 |
| Dirichlet 0.1: proposed vs FedAvg macro-F1 | 0.473 vs 0.412 (closes 21% of the gap; H1 criterion of 50% **not met**) |
| 20% malicious clients: proposed macro-F1 drop | 6.8 points (label flip and model poisoning); FedAvg drops 48.5 points under model poisoning (H2 5-point criterion **not met**) |
| Top-k 0.1, 32-bit | 5.0× smaller upload, 0.47-point cost; 8-bit default 8.0× (H3 supported) |
| False-positive rate, no attack | 0.435 (too high for unattended deployment) |
| Wilcoxon tests vs FedAvg/FedProx | Not significant at p < 0.05 |

## Verification (18 December 2026)

- **Archived check:** re-running `make_tables.py` on the 276 archived per-run JSON files regenerates every table, the abstract numbers and `all_runs.csv` byte-for-byte. The `all_runs.csv` in the Zenodo record is identical.
- **Fresh pipeline check:** the synthetic smoke sweep (132 runs) completes with 0 failures. Synthetic numbers are not results.
- **Not re-run:** the real-data sweep was not independently re-executed in this audit. It requires the CIC-IoT2023 download and several CPU hours. Command: see the README in the Zenodo archive.
- **Code review:** standard per-class Dirichlet partition, scaling and imputation fitted on training data only, and a standard trimmed-mean aggregator. No train/test leakage found.

## Limitations stated in the paper

One dataset only. Edge-IIoTset and Raspberry Pi latency, memory and energy measurements were **not** run. Client partitions are synthetic. DP accounting is conservative. The Flower app and Pi script were tested only on synthetic data or x86.

CIC-IoT2023 is not redistributed. Cite: Neto et al., *Sensors* 23(13):5941, 2023, doi:10.3390/s23135941.
