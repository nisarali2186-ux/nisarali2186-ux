# Lightweight Federated Intrusion Detection for IoT Edge Networks

**Category:** Federated learning, IoT security, edge intrusion detection  
**Status:** Research manuscript draft; implementation and independent reproduction package not verified as publicly available.

## Research question

How can a lightweight federated intrusion detector balance non-IID client data, poisoning resilience, communication cost, and edge-device constraints without relying on expensive cryptographic aggregation?

## Proposed method

The manuscript draft describes a framework combining:
- A lightweight one-dimensional CNN for flow-level features.
- Class-balanced local training and a proximal regularization term.
- Update norm clipping and trimmed-mean aggregation.
- Top-k sparsification and 8-bit quantization.
- Optional differential privacy.

## Reported draft evaluation

The manuscript reports experiments on a class-balanced CIC-IoT2023 sample of 279,486 flows, using 20 clients, 20 communication rounds, and six random seeds. It reports:
- Centralized macro-F1: 0.704.
- At Dirichlet 0.1, proposed method macro-F1: 0.473 versus 0.412 for FedAvg.
- At 20% malicious clients, the proposed method's macro-F1 decreases by 6.8 points in the described attacks.
- Top-k sparsification with 32-bit values reduces upload size by 5x at a reported 0.47-point macro-F1 cost; the draft states 8-bit quantization reduces upload size by 8x.

These are manuscript-reported results, not independently reproduced in this repository.

## Manuscript audit (18 December 2026)

The Drive search located the Word manuscript draft but did not locate an accompanying code/results ZIP, trained weights, run logs, or Raspberry Pi measurement archive. The draft is not submission-ready as currently written. Specific blockers include:

- The abstract and results describe six seeds, while the statistical protocol says five seeds.
- The contributions section promises two datasets and physical Raspberry Pi measurements, but the results and limitations explicitly say Edge-IIoTset and Raspberry Pi experiments were not run.
- The paper describes a unified protocol and open-source release as contributions, but its Data and Code Availability section still contains `[Add repository link.]` and says code will be released on acceptance.
- The ethics/conflict statement says `[Confirm and edit.]`, and acknowledgments still contain `[Add funding and supervisor acknowledgments.]`.
- The literature review itself instructs the author to refresh recent work and verify publisher metadata. It also notes that several references are not yet verified against full texts/publisher records.
- The paper reports a high no-attack false-positive rate (0.4349), severe-skew performance below its stated success criterion, and no statistically significant improvement under the reported six-seed tests. These negative findings must remain visible rather than being removed for presentation.

These issues need reconciliation against the actual experiment logs and source code before the paper is submitted or results are advertised as reproducible.

## Explicit limitations in the manuscript

- Edge-IIoTset experiments were not run.
- Raspberry Pi latency, memory, and energy measurements were not run.
- The draft reports a false-positive rate of 0.43 in the no-attack condition, which is too high for unattended deployment.
- Statistical tests with six seeds did not reach the stated p < 0.05 threshold.
- The manuscript itself contains unresolved pre-submission tasks, including reference verification, author statements, acknowledgments, and a code repository link.

## Release and reproducibility status

A Word manuscript draft was located in the author's connected Drive. No corresponding verified source archive, trained weights, raw run outputs, dataset-processing scripts, or Raspberry Pi measurements were located during the Drive review.

Accordingly, this page records the research direction and draft-reported findings only. It does not claim that the implementation is complete, that the results have been independently reproduced, or that the manuscript has been accepted or published.

## Next release requirements

1. Recover the exact source, configuration, raw logs, and six-seed outputs used for the draft.
2. Resolve the five-versus-six-seed inconsistency from the run records and update every table and statement consistently.
3. Verify dataset sampling, source-file split logic, feature preprocessing, client partitions, and leakage controls.
4. Re-run the reported experiments and retain raw outputs; do not fabricate missing runs.
5. Reframe uncompleted contributions: remove or clearly mark Edge-IIoTset and Raspberry Pi work as future work unless actually measured.
6. Verify every reference against publisher records and current literature; confirm the ethics/conflict and funding/acknowledgment statements.
7. Replace the repository-link placeholder only after a tested, licensed source release exists.
8. Publish code, data-generation scripts, environment lockfile, and results with a clear license only after provenance and privacy checks.

No private traffic, client data, credentials, or employer systems are included.
