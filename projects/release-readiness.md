# Research and Project Release Readiness

This page distinguishes public portfolio documentation from source-code release and formal publication. A project page on GitHub is not itself a journal publication.

| Project | Evidence located | Public GitHub status | Next release gate |
|---|---|---|---|
| ZTFire-OSS | M.Sc. thesis PDF in Drive; no original source archive found. Reconstruction ground truth made independent of the policy inputs (18 Dec 2026), because the earlier version gave zero-trust recall of 1.0 by construction. A new independent policy-engine reference implementation, tests, synthetic benchmark, and CI workflow have been added under `ztfire-oss/`. | Reference implementation published; original thesis reproduction pending | Recovered detailed benchmark parameters from thesis PDF; original benchmark ZIP, raw CSVs and figure scripts not found in Drive search. Recover original artifacts or conduct a clearly labelled independent reconstruction; verify rights and redact identifiers |
| EAGLE-SDN | Anonymized LaTeX source ZIP and anonymized code/results ZIP in a Drive folder named for manuscript review materials; core 1,000-run experiment regenerated with exact cached-metric agreement; validation passed; follow-up 1,000-row output produced; full residual/sensitivity rerun incomplete | Descriptive page only; source deliberately withheld | Wait for editorial decision; check double-blind policy; audit source, dataset licence and metadata; reproduce; then version and archive |
| Federated IoT IDS | Final manuscript, full code, 276 per-run JSON results (6 seeds); tables regenerate byte-for-byte from archived runs; synthetic pipeline run passes | Zenodo DOI 10.5281/zenodo.25369474 (code + all-runs table); Preprints.org ID 251357 | Independent real-data rerun on CIC-IoT2023; optional Zenodo v2 with per-run JSON files; Pi and second-dataset work remain future work |
| ORBIT-X | PakJET submission 5694 (Aug 2026) and pre-review notice by email; no manuscript/source bundle located | Descriptive page only | Locate full manuscript, simulator, seeds, topology and raw results |
| TRACE-IDS | Research described in CV; no source/data bundle located in reviewed Drive results | Descriptive page only | Locate implementation, dataset provenance, model and evaluation outputs |
| Sindhi Language Chatbot | Project description in existing portfolio; no source/data bundle located in reviewed Drive results | Descriptive page only | Locate source, dataset, language evaluation and deployment evidence |
| SmartOps | Existing architecture and professional implementation context; no sanitized public source archive located | Architecture page only | Build a clean-room demo with synthetic targets, dummy credentials and no client network details; test before release |
| Oracle / enterprise systems | Professional and lab experience documented | Experience summary only | Publish only generic reproducible examples using synthetic data; exclude employer/client code and secrets |

## Release rules

1. Never publish credentials, API keys, tokens, private keys, client IPs, internal hostnames, customer data, database connection strings, proprietary employer code or production configurations.
2. Do not publish anonymized peer-review material from an identified account until the journal's review and anonymity requirements allow it.
3. Do not claim that a paper is accepted, published or peer-reviewed without a verifiable publisher record.
4. Do not claim source code, data, hardware tests or numerical results are reproducible until the released artifact has been executed and checked.
5. For each public research release, include a licence, version, environment/requirements, exact reproduction commands, raw outputs where lawful, dataset citations, and a persistent DOI where appropriate.

## Current audit result

The Drive search located one complete anonymized EAGLE-SDN source/results package. The supplied LaTeX compiled locally into a 9-page PDF; minor layout warnings remain. The 1,000-run core output regenerated and matched all cached numerical metrics exactly, and `validate.py` passed. The follow-up script produced a 1,000-row output and verification record. The full `run_all.py` run exceeded the five-minute execution window during the residual sweep, so the 6,600 residual and 1,600 sensitivity runs were not newly reproduced. The local environment (Python 3.13.5 / NetworkX 3.6.1) differs from the pinned environment (Python 3.12.14 / NetworkX 3.7). The archive reports detector recall of 3/29 (10.34%), uses idealized labelled attack information, and reports delay as a heuristic proxy rather than packet-level measurement. The included InSDN dataset is marked CC BY-NC 4.0, so it must not be redistributed without licence review. The other project files reviewed in Drive were thesis/CV/manuscript documentation rather than verified complete source archives. A full Drive-wide inventory is not implied by keyword searches; additional folders or differently named archives may still exist.


## ZTFire independent reconstruction CI — 18 December 2026

The GitHub Actions run for commit `9797c60cfc34310538614106796337661ff5747c` completed successfully. Pytest passed, the full configured reconstruction ran with 24,000 synthetic security requests and 12,000 timing requests over 20 repetitions, and the workflow uploaded artifact `ztfire-independent-reconstruction` (JSON and CSV outputs). This confirms that the current reconstruction executes in the GitHub Actions Ubuntu/Python 3.12 environment; it does not establish exact reproduction of the thesis.

Initial generated metrics show the four modes execute and produce distinct zero-trust results. The perimeter and microsegmentation modes currently produce identical classifications under this reconstructed request generator, so the microsegmentation model and dataset topology need refinement before drawing comparative conclusions. All performance numbers are environment-specific synthetic Python measurements, not physical firewall throughput. The artifact is retained by GitHub until 18 March 2027.

The GitHub profile README was also updated with the user's education and professional experience: M.Sc. Computer Engineering (Computer Networks), SSUET (8 September 2026); B.E. Telecommunication Engineering, DUET (2024); Network Administrator Engineer at Microlinks (August 2023–present); PTCL trainee (February–March 2023); Radio Pakistan intern (December 2021–January 2022).


## Follow-up model refinement — 18 December 2026

The first CI run exposed a modelling defect: perimeter and microsegmentation had identical classifications because the generated dataset only used a single generic internal zone. The reconstruction now generates distinct corp, research, finance, IoT, and guest source zones and applies an explicit zone-to-service allow-list for microsegmentation. A regression test now asserts that microsegmentation allows fewer requests than the coarse perimeter model. This is a methodology refinement, not a thesis result. The updated commit is awaiting a fresh GitHub Actions run; the earlier successful CI run applies to the previous implementation only.


## EAGLE-SDN publication deposit preparation — 18 December 2026

Prepared a clean deposit candidate with anonymous manuscript PDF, LaTeX source, code, archived results, audit report, SHA-256 manifest, CITATION.cff and Zenodo metadata draft. The third-party InSDN dataset archive was excluded because the supplied notice identifies it as CC BY-NC 4.0; its attribution/licence notice remains. A matching metadata/checklist directory was committed under `research/eagle-sdn-deposit/`.

**Not yet published:** no Zenodo DOI has been minted and no journal submission has been made. The current manuscript remains anonymous and needs human confirmation of complete author list/order, affiliations, corresponding author, contributions, funding, conflicts, data/ethics statements and final AI-assistance disclosure. These must not be guessed from the profile. The connected tools available in this session do not provide a Zenodo deposit/upload action or GitHub Release-asset publishing action, so the package is prepared but not uploaded to Zenodo. No journal has been selected or submitted.
