# EAGLE-SDN v2: code and results

Code, configuration and per-seed results for **EAGLE-SDN: A Transparent Entropy-Guided Multipath Control Loop for DDoS-Resilient Software-Defined Networks**.

- Author: Nisar Ali, Department of Computer Engineering, Sir Syed University of Engineering & Technology, Karachi, Pakistan. ORCID [0009-0003-2308-8041](https://orcid.org/0009-0003-2308-8041)
- Archived on Zenodo: [doi:10.5281/zenodo.25393979](https://doi.org/10.5281/zenodo.25393979) (version 2.0.0; all versions: [10.5281/zenodo.25393978](https://doi.org/10.5281/zenodo.25393978)). The Zenodo file `eagle-sdn-v2-release.zip` (md5 3eb2794fcf59b828d9acec1316e57b7c) is byte-identical to `../eagle-sdn-v2-release.zip` here.
- The associated manuscript is under peer review. This deposit holds code and results only.

## What this is and is not

All results come from a **conditional fluid-model simulation** in Python. Nothing here is a packet-level, Mininet/Open vSwitch, OpenFlow controller or production measurement. No live attack traffic was generated.

- The routing model uses ideal (injected) attack labels for risk and suppression, independent of the detector.
- Delay is a bounded heuristic proxy, not a measured queueing delay.
- The entropy/rate detector is tested separately on minute-aggregated InSDN capture windows. Its raw-score ROC-AUC is 0.9625, but the fixed operating point (threshold 0.64, two-window persistence) detects only 3 of 29 flood windows (recall 10.34%). No strong detector generalisation is claimed.

## Contents

| Path | Content |
|---|---|
| `experiment.py` | Core, residual-sweep and sensitivity experiments (1,000 + 6,600 + 1,600 runs) |
| `followup.py`, `experiment_original.py` | Candidate-pool (800) and lifetime-pinned (200) runs; consistency check against the core |
| `detector.py` | InSDN capture-window detector evaluation (needs the InSDN archive, see below) |
| `validate.py` | Determinism, capacity-conservation, PDR-bound and confusion-matrix checks |
| `figures.py`, `build_results.py` | Figures and LaTeX result tables |
| `results/` | All per-seed outputs (10,200 routing-model runs), summaries, paired tests, traces, topologies, detector windows, environment records |
| `figures/` | Figures used in the manuscript |
| `verification/` | Independent clean-room re-implementation of the core model from the paper text, with comparison table |
| `VERIFICATION.md` | Audit and fresh-rerun report |

The 10,200 routing-model runs are 1,000 core, 6,600 residual-sweep, 1,600 sensitivity, 800 candidate-pool and 200 lifetime-pinned runs. They are not 10,200 distinct parameter settings: the five-candidate follow-up runs repeat 200 core conditions as a consistency check.

## Reproduce

```bash
python -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt          # tested with Python 3.12 (original) and 3.13 (rerun, pandas 3.1.2)
# optional, for the detector: place InSDN_DatasetCSV.zip in data/ (see data/README.md)
python detector.py && python experiment.py && python validate.py && python followup.py && python figures.py
```

`experiment.py` takes about one minute on a laptop-class CPU. `build_results.py` writes `manuscript/generated_results.tex` and `manuscript/all_intensities.tex`. It then expects `manuscript/preamble.tex` and `manuscript/body.tex`, which are not distributed, so it stops with an error after the two tables are written. This is expected.

## Data

The InSDN dataset is **not redistributed** here. See `data/README.md` for the source, SHA-256 checksum and citation. `results/insdn_windows.csv` and the other `results/insdn_*` files are minute-level aggregates derived from InSDN (no IP addresses). They remain subject to InSDN's CC BY-NC 4.0 licence.

## Licence

- Code: MIT (see `LICENSE`).
- Generated results and figures: CC BY 4.0, except the InSDN-derived files noted above (CC BY-NC 4.0).

## Citation

See `CITATION.cff`. Please also cite the InSDN dataset paper when using the detector results:
M. S. Elsayed, N.-A. Le-Khac and A. D. Jurcut, "InSDN: A Novel SDN Intrusion Dataset," IEEE Access, vol. 8, pp. 165263-165284, 2020, doi:10.1109/ACCESS.2020.3022633.

## AI assistance

Generative AI (ChatGPT) assisted with developing the experimental code, analysis and figures. Claude assisted with the independent re-implementation, the fresh rerun and the release packaging. The author is responsible for the content.
