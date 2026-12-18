# EAGLE-SDN — Entropy-Aware Multipath Control

**Category:** Software-defined networking and IoT security  
**Status:** Research manuscript submitted and under peer review (per project records).

## Overview

EAGLE-SDN investigates entropy-aware multipath control for joint DDoS mitigation and congestion management in software-defined IoT networks.

The research description combines traffic-entropy and flow-arrival signals with threat- and congestion-aware link costs, candidate-path evaluation, and multipath allocation.

## Evaluation approach

A Python-based simulation is described as comparing the proposed approach with shortest-path, ECMP, and static entropy-guard baselines under controlled traffic and attack intensities. Measures include detection and network-performance indicators.

## Limitations

Simulation results are not equivalent to packet-level or production network validation. The available project summary identifies packet-level validation as a limitation/future step.

## Artifact status

An anonymized LaTeX manuscript package and a separate anonymized code/results ZIP are present in the author's Google Drive review-materials folder. The code/results bundle includes Python experiment scripts, detector and validation modules, environment metadata, result CSVs, generated figures, and an InSDN dataset archive. These files have not yet been independently re-run or security/licence-audited for public release.

The bundles are intentionally not copied into this public repository while the manuscript is in peer review. Publishing from an identified GitHub account could compromise double-blind review. After the editorial decision, check the journal's policy, inspect the complete source and dataset licences, remove identifying metadata where required, reproduce the reported results, and then publish a versioned release with a DOI. Until then, this page remains a high-level project description.
