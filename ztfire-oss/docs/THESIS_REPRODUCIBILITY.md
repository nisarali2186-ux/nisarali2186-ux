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
