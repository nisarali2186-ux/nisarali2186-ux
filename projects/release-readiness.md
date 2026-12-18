# Research and Project Release Readiness

This page distinguishes public portfolio documentation from source-code release and formal publication. A project page on GitHub is not itself a journal publication.

| Project | Evidence located | Public GitHub status | Next release gate |
|---|---|---|---|
| ZTFire-OSS | M.Sc. thesis PDF in Drive; no source archive found in the reviewed Drive search | Descriptive page only | Recover source, raw results, seeds and environment; verify thesis/publication rights; redact personal identifiers; reproduce |
| EAGLE-SDN | Anonymized LaTeX source ZIP and anonymized code/results ZIP in a Drive folder named for manuscript review materials; limited local validation and 1,000 follow-up runs passed | Descriptive page only; source deliberately withheld | Wait for editorial decision; check double-blind policy; audit source, dataset licence and metadata; reproduce; then version and archive |
| Federated IoT IDS | Manuscript draft in Drive; no source bundle located | Research summary published | Resolve manuscript's own pre-submission tasks; recover code and run outputs; verify references and reported metrics; perform missing hardware/dataset work only if actually completed |
| ORBIT-X | Research described in CV; no manuscript/source bundle located in reviewed Drive results | Descriptive page only | Locate full manuscript, simulator, seeds, topology and raw results |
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

The Drive search located one complete anonymized EAGLE-SDN source/results package. Its own results report detector recall of 3/29 (10.34%), idealized labelled attack information in the conditional simulation, and a heuristic delay proxy rather than packet-level measurements. The limited local check ran `validate.py` successfully and completed `followup.py` with 1,000 runs; it did not rerun the full 10,200-run `run_all.py` workflow. The included InSDN dataset is marked CC BY-NC 4.0, so it must not be redistributed without licence review. The LaTeX bundle's README says the supplied source was not successfully compiled in its retained environment. The other project files reviewed in Drive were thesis/CV/manuscript documentation rather than verified complete source archives. A full Drive-wide inventory is not implied by keyword searches; additional folders or differently named archives may still exist.
