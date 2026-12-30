# Release status and policy

A project page on GitHub is not a journal publication. This table states what
is public for each project and what still has to happen before a release.
Last reviewed 25 December 2026. The detailed history of audits is in
[docs/audit-log.md](../docs/audit-log.md).

| Project | Publication status | What is public | Next gate |
|---|---|---|---|
| [Authorization revocation](revocation-bounds.md) | Author preprint · submitted to the Journal of Network and Systems Management (Dec 2026) | [Paper](../papers/Revocation-Bounds.pdf) and study summary. The journal supplement is excluded from the public repository. | Editorial assessment and independent field validation |
| [Federated IoT IDS](federated-iot-ids.md) | Submitted to Computer Communications (Elsevier) (30 Dec 2026) | Code, prepared data and all 410 run results on [GitHub](https://github.com/nisarali2186-ux/federated-iot-ids); first version on [Zenodo](https://doi.org/10.5281/zenodo.25369474); manuscript withheld during review | Editorial decision |
| [Benign recording length](benign-recording.md) | Extended version submitted to the International Journal of Network Management (Wiley) (30 Dec 2026) | [Code, protocol and result tables](../research/benign-recording); public datasets are linked, not copied; manuscript withheld during review | Editorial decision |
| ZTFire-OSS | Thesis completed; journal manuscript submitted (Dec 2026) | Independent reference engine and reconstruction, 22 tests in CI; ground truth independent of the policy | Recover original source and raw data |
| EAGLE-SDN | Manuscript submitted (Dec 2026) | Code and per-seed results (10,200 runs, fully re-run) on [Zenodo](https://doi.org/10.5281/zenodo.25393979); manuscript withheld during review; InSDN data not redistributed | Editorial decision |
| ORBIT-X | Manuscript submitted (Aug 2026) | Description only | Recover simulator, seeds and raw results |
| [SAT-HOPE](sat-hope.md) | Submitted to IEEE ICC 2027 (Aug 2026) | Description only | Conference decision |
| TRACE-IDS | Study completed | Description only | Recover implementation, dataset provenance and evaluation outputs |
| Sindhi chatbot | Academic project (2024) | Description only | Recover source, data and evaluation |
| SmartOps | Professional architecture | Runnable [demo with synthetic data](../smartops-demo/README.md), tests and CI | none for the demo; production configuration stays private |
| Oracle / enterprise systems | Professional experience | Experience summary | Publish only generic examples with synthetic data |

## Release rules

1. Never publish credentials, API keys, tokens, private keys, client IPs, internal hostnames, customer data, database connection strings, proprietary employer code or production configurations.
2. Do not publish anonymized peer-review material from an identified account until the journal's review and anonymity rules allow it.
3. Do not call a paper accepted, published or peer-reviewed without a verifiable publisher record.
4. Do not call code, data or results reproducible until the released artefact has been executed and checked, and say whether a check was a fresh run or a regeneration from archived outputs.
5. Each research release includes a licence, version, environment, exact reproduction commands, raw outputs where lawful, dataset citations and a persistent DOI where appropriate.
