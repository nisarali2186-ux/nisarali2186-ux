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

Its 1,000-row core experiment was regenerated under Python 3.13.5 / NumPy 2.3.5 / NetworkX 3.6.1 and matched all cached numerical metrics exactly (maximum absolute difference 0 across the reported core metrics). `validate.py` passed. The follow-up script produced its 1,000-row output and verification record. The full `run_all.py` workflow did not finish within a five-minute execution window: detector generation and the core 1,000 runs completed, but the 6,600-run residual sweep was still executing when stopped. Thus the residual and sensitivity CSVs remain cached outputs, not newly reproduced results. The archive's pinned environment is Python 3.12.14 / NetworkX 3.7; the local check used different versions.

## Artifact status

The anonymized manuscript, simulation code and archived results exist and were
audited, but they are deliberately **not** published from this identified
account while the paper is under double-blind review. After the editorial
decision the plan is: check the journal's policy, complete the licence audit,
reproduce all 10,200 runs in the pinned environment, and publish a versioned
code-only release with a DOI. The InSDN dataset (CC BY-NC 4.0) will not be
redistributed; users will be pointed to its original source.
