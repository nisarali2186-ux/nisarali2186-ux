# Relationship to the M.Sc. Thesis

This repository is a new reference implementation, not the original thesis source archive.

The thesis describes a broader zero-trust architecture with identity-aware authorization, network segmentation, secure transport, threat inspection, and monitoring. The code currently in this directory implements only a small, standalone policy-decision model.

## Not yet reproduced

- The thesis's 24,000 labelled access-request experiment.
- Original baseline implementations and comparison modes.
- Original policy lookup and processing-cost measurements.
- Any firewall hardware throughput, packet-processing, or production performance claim.

## To make a faithful reproduction

1. Recover the exact thesis source tree and experiment scripts.
2. Recover the original dataset, label-generation logic, random seeds, and configuration.
3. Map every reported metric to a script and raw output.
4. Re-run the baseline and proposed modes in a pinned environment.
5. Preserve raw CSV/JSON outputs and generated figures.
6. Compare the reproduced results with the thesis and document all deviations.
7. Review publication rights and remove personal, institutional, and network-sensitive information before release.

Do not cite the synthetic benchmark in this repository as validation of the original thesis results.


## Parameters recovered from the submitted thesis PDF

The thesis PDF is available in the author's Google Drive as `Nisar_Ali_MS_Thesis_ZTFire_OSS_Computer_Networks.pdf`. The following settings were extracted from Chapter 4 and Appendix B/C. They are a reconstruction specification, not proof that the original executable source has been recovered.

### Access-request generation and policy

- Security-classification sample: 24,000 labelled requests.
- Authorization timing sample: 12,000 requests, 20 repetitions per mode.
- Policy modes: perimeter, microsegmentation, zero trust, and zero trust + IPS.
- Rule counts: 25, 50, 100, 250, 500, 1,000, 2,000, and 5,000.
- Rule lookup comparison: ordered linear scan versus indexed tuple/set lookup.
- Data-path stream: fixed 16 MiB byte stream, 1,500-byte chunks, eight repetitions per mode.
- Latency-model repetitions: 30 per mode.
- Statistical comparison: paired t-test against the perimeter model.
- Dataset seed: 2024.
- Context generation includes internal-origin probability 0.82, device-compliance probability 0.88, human MFA probability 0.90, malicious-payload probability 0.12 for internal and 0.25 for external requests, visible-signature proportion 0.78, and benign suspicious-text probability 0.008.
- Trust-score weights: identity 0.30, device 0.25, context 0.20, inverse risk 0.25; permit threshold 0.72; step-up lower threshold 0.55; benchmark hard risk-deny threshold 0.63.
- The documented zero-trust logic validates an HMAC token, role permission, device status, MFA, risk and time restrictions; IPS mode adds signature scanning.

### Metrics defined in the thesis

- Decision time in microseconds/request and p95.
- Authorization capacity = 1,000,000 / mean decision time in microseconds.
- Unauthorized exposure = FP / (FP + TN).
- Accuracy, precision, recall, specificity and F1 from TP/TN/FP/FN.
- Software data-path capacity = bytes × 8 / elapsed seconds / 10^6.
- One-core demand = mean decision time × request rate / 10^6 × 100.

### Reported headline values to verify, not hard-code

The abstract reports mean policy decision times of 0.110 µs (perimeter), 1.872 µs (zero trust), and 2.878 µs (zero trust + IPS), and unauthorized exposure of 80.82%, 8.15%, and 1.76% respectively. These are thesis-reported values, not measurements from the new reference implementation.

## Reproduction status and integrity

The Drive search located the thesis PDF but did not locate the original benchmark source ZIP, generated dataset, raw CSV files, or figure-generation scripts. Appendix D claims these artifacts were included with the thesis, but their absence from the currently located Drive search means the original results cannot yet be independently reproduced.

The next legitimate step is to recover the original artifact from the author/supervisor's retained files or reconstruct a new implementation from the written methodology. Any reconstructed implementation must be labelled as a reconstruction and its results must not be presented as the original thesis results. In particular, microsecond-scale values are sensitive to runtime, CPU, timer resolution, interpreter and measurement method; they must be freshly measured and never inserted as fixed targets.

## Source document

Author's thesis PDF (private Drive): https://drive.google.com/file/d/1AUfy0mC0gClc8MOwN9RUoYc1NpivPdgV/view
