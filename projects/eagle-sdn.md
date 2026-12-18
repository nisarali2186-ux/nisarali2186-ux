# EAGLE-SDN — Entropy-Guided Multipath Control for DDoS-Resilient SDN

**Category:** Software-defined networking and network security  
**Author:** Nisar Ali (sole author)  
**Status:** Manuscript under double-blind journal review (submitted December 2026). Not accepted or published.  
**Code and results:** [doi:10.5281/zenodo.25393979](https://doi.org/10.5281/zenodo.25393979) (all versions: [10.5281/zenodo.25393978](https://doi.org/10.5281/zenodo.25393978))

## Overview

EAGLE-SDN studies entropy-guided multipath control for joint DDoS mitigation and congestion management in software-defined networks.

The control loop combines traffic-entropy and flow-arrival signals with threat- and congestion-aware link costs, candidate-path evaluation, and multipath allocation. The experiments use a conditional fluid-model simulation on generated topologies, not live OpenFlow or packet-level validation.

## Evaluation approach

A Python simulation compares the proposed control loop with shortest-path, ECMP, and static entropy-guard baselines under controlled traffic and attack intensities. Measures include detection and network-performance indicators. The released package holds 10,200 routing-model runs across core, residual-sweep, sensitivity, candidate-pool, and lifetime-pinned studies.

## Limitations

- The mitigation schedule is conditional and uses labelled suspicious traffic; it is not driven by a validated online detector.
- The delay value is a bounded heuristic proxy, not measured packet/TCP latency.
- The detector's recall on the public InSDN test windows is 3/29 (10.34%); no strong generalization claim is made.
- The model is a fluid simulation. It does not validate a live OpenFlow controller, packet ordering, controller overhead, or production network behaviour.

## Artifact status

Code and per-seed results (no manuscript) were published on Zenodo on
18 December 2026 with Nisar Ali as sole author:
[doi:10.5281/zenodo.25393979](https://doi.org/10.5281/zenodo.25393979).
The same package is in [research/eagle-sdn-v2](../research/eagle-sdn-v2/README.md).

Before release, all 10,200 runs plus the follow-up studies were re-run in full
on 18 December 2026 (Python 3.13, NumPy 2.3.5, NetworkX 3.7); every one of the
26 result CSVs matched the archive exactly, apart from wall-clock timing
columns. See [VERIFICATION.md](../research/eagle-sdn-v2/VERIFICATION.md). The
manuscript itself stays unpublished while it is under double-blind review. The
InSDN dataset (CC BY-NC 4.0) is not redistributed.

The earlier partial checks (core runs only, LaTeX compile of the anonymous
source) are recorded in the [audit log](../docs/audit-log.md).
