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

1. Recover the exact source and configuration used for the six-seed runs.
2. Verify dataset sampling, split logic, feature preprocessing, and client partitions.
3. Re-run the reported experiments and retain raw outputs.
4. Validate references, author/affiliation details, conflict statement, and acknowledgments.
5. Add Edge-IIoTset and Raspberry Pi experiments only if actually performed.
6. Publish code, data-generation scripts, environment lockfile, and results with a clear license.

No private traffic, client data, credentials, or employer systems are included.
