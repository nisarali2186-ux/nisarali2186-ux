# EAGLE-SDN — Entropy-Aware Multipath Control

**Category:** Software-defined networking and IoT security  
**Status:** Manuscript under journal review (resubmitted December 2026 after an earlier rejection). Not accepted or published.

## Overview

EAGLE-SDN investigates entropy-aware multipath control for joint DDoS mitigation and congestion management in software-defined IoT networks.

The research description combines traffic-entropy and flow-arrival signals with threat- and congestion-aware link costs, candidate-path evaluation, and multipath allocation. The retained v2 code bundle describes its current experiment as a conditional fluid-model simulation on generated topologies, not live OpenFlow or packet-level validation.

## Evaluation approach

A Python-based simulation is described as comparing the proposed approach with shortest-path, ECMP, and static entropy-guard baselines under controlled traffic and attack intensities. Measures include detection and network-performance indicators.

## Evaluation caveats from the retained v2 artifact

The code/results archive reports 10,200 experiment rows across core, residual, sensitivity, candidate-pool, and lifetime-pinned studies. Its own README explicitly limits interpretation:

- The mitigation schedule is conditional and uses labelled suspicious traffic; it is not driven by a validated online detector.
- The delay value is a bounded heuristic proxy, not measured packet/TCP latency.
- The detector's reported recall on the described public InSDN test windows is 3/29 (10.34%); the archive makes no strong generalization claim.
- The model is a fluid simulation. It does not validate a live OpenFlow controller, packet ordering, controller overhead, or production network behaviour.
- The dataset archive is marked CC BY-NC 4.0. A public code release should not redistribute the dataset without confirming the licence and should instead document how users obtain and cite it.

An audit on 18 December 2026 compiled the anonymized LaTeX source with `latexmk -pdf` into a 9-page A4 PDF. The second pass resolved citation/reference warnings; minor layout warnings remain, including an overfull masthead/table line. The PDF metadata identifies the authors as anonymous.

Its 1,000-row core experiment was regenerated under Python 3.13.5 / NumPy 2.3.5 / NetworkX 3.6.1 and matched all cached numerical metrics exactly (maximum absolute difference 0 across the reported core metrics). `validate.py` passed. The follow-up script produced its 1,000-row output and verification record. The full `run_all.py` workflow did not finish within a five-minute execution window: detector generation and the core 1,000 runs completed, but the 6,600-run residual sweep was still executing when stopped. Thus the residual and sensitivity CSVs remain cached outputs, not newly reproduced results. The archive's pinned environment is Python 3.12.14 / NetworkX 3.7; the local check used different versions. This partial check was superseded the same day by the full rerun described under Artifact status.

## Artifact status

Code and per-seed results (no manuscript) were published on Zenodo on
18 December 2026 with Nisar Ali as sole author:
[doi:10.5281/zenodo.25393979](https://doi.org/10.5281/zenodo.25393979)
(all versions: [10.5281/zenodo.25393978](https://doi.org/10.5281/zenodo.25393978)).
The same package is in [research/eagle-sdn-v2](../research/eagle-sdn-v2/README.md).

Before release, all 10,200 runs plus the follow-up studies were re-run in full
on 18 December 2026 (Python 3.13, NumPy 2.3.5, NetworkX 3.7); every one of the
26 result CSVs matched the archive exactly, apart from wall-clock timing
columns. See [VERIFICATION.md](../research/eagle-sdn-v2/VERIFICATION.md). The
manuscript itself stays unpublished while it is under double-blind review. The
InSDN dataset (CC BY-NC 4.0) is not redistributed.
