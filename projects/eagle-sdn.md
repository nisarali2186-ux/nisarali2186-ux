# EAGLE-SDN — Entropy-Aware Multipath Control

**Category:** Software-defined networking and IoT security  
**Status:** Research manuscript submitted and under peer review (per project records).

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

A local audit on 18 December 2026 compiled the anonymized LaTeX source with `latexmk -pdf` into a 9-page A4 PDF. The second pass resolved citation/reference warnings; minor layout warnings remain, including an overfull masthead/table line. The PDF metadata identifies the authors as anonymous.

The code/results ZIP was extracted to an isolated temporary workspace. Its 1,000-row core experiment was regenerated under Python 3.13.5 / NumPy 2.3.5 / NetworkX 3.6.1 and matched all cached numerical metrics exactly (maximum absolute difference 0 across the reported core metrics). `validate.py` passed. The follow-up script produced its 1,000-row output and verification record. The full `run_all.py` workflow did not finish within a five-minute execution window: detector generation and the core 1,000 runs completed, but the 6,600-run residual sweep was still executing when stopped. Thus the residual and sensitivity CSVs remain cached outputs, not newly reproduced results. The archive's pinned environment is Python 3.12.14 / NetworkX 3.7; the local check used different versions.

## Artifact status

An anonymized LaTeX manuscript package and a separate anonymized code/results ZIP are present in the author's Google Drive review-materials folder. The code/results bundle includes Python experiment scripts, detector and validation modules, environment metadata, result CSVs, generated figures, and an InSDN dataset archive. The limited checks above are not a complete reproduction or a security/licence audit for public release.

The bundles are intentionally not copied into this public repository while the manuscript is in peer review. Publishing from an identified GitHub account could compromise double-blind review. After the editorial decision, check the journal's policy, inspect the complete source and dataset licences, remove identifying metadata where required, fix the remaining layout warnings, reproduce all 10,200 runs in the pinned environment, and then publish a versioned code-only release with a DOI. Until then, this page remains a high-level project description.
