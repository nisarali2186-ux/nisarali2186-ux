# Federated intrusion detection for the Internet of Things under poisoning attacks, label skew, and label errors

**Category:** Federated learning, IoT security, security management

**Status:** submitted to Security and Privacy (Wiley) on 31 December 2026; under review. Not accepted or published.

**[Open the repository: code, data and all 410 run results](https://github.com/nisarali2186-ux/federated-iot-ids)**

## Question

How far can a small trusted data sample at the operator's server keep a federated intrusion detection service dependable when some sites are compromised, and what does that cost?

## Results (test macro-F1, 10 seeds, 20 simulated sites)

| Dataset | Method | No attack | Label flipping | Model poisoning |
|---|---|---|---|---|
| CICIoT2023 | Proposed | 0.648 | 0.638 | 0.640 |
| CICIoT2023 | FedAvg | 0.549 | 0.395 | 0.085 |
| CICIoMT2024 | Proposed | 0.697 | 0.699 | 0.700 |
| CICIoMT2024 | FedAvg | 0.450 | 0.316 | 0.100 |

Two of six pre-stated checks were narrowly missed. Without attackers the scheme is not significantly better than FedAvg given the same warm start. All sites were simulated.

## First version

An earlier study (276 runs, a different design and data sample) is archived on [Zenodo](https://doi.org/10.5281/zenodo.25369474). Its numbers cannot be compared directly with those above, and its hypotheses H1 and H2 were not supported. Its preprint was submitted to Preprints.org but was not posted. Details are in the [repository](https://github.com/nisarali2186-ux/federated-iot-ids#first-version-december-2026).
