<div align="center">

# Nisar Ali

**Network & Infrastructure Engineer · Network Security Researcher**

MS in Computer Engineering · Karachi, Pakistan

[![ORCID](https://img.shields.io/badge/ORCID-0009--0003--2308--8041-A6CE39?logo=orcid&logoColor=white)](https://orcid.org/0009-0003-2308-8041)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-engr--nisar--ali-0A66C2?logo=linkedin&logoColor=white)](https://www.linkedin.com/in/engr-nisar-ali-7629a9419/)
[![Email](https://img.shields.io/badge/Email-nisarali2186%40gmail.com-D14836?logo=gmail&logoColor=white)](mailto:nisarali2186@gmail.com)
[![Portfolio](https://img.shields.io/badge/Portfolio-research%20%26%20projects-24292F?logo=github)](https://nisarali2186-ux.github.io/nisarali2186-ux/)

</div>

At Microlinks, I manage enterprise networks, firewalls, servers and Oracle infrastructure. My research asks how networks stay dependable when something fails or someone attacks: cached permissions during outages, poisoned machine-learning updates, false alarms in intrusion detection, and routing during DDoS attacks. I test these questions with controlled experiments and simulations, and I publish the code and the results that did not work as well as those that did.

**Start here**

- **Newest study:** [How long should a benign recording be?](https://github.com/nisarali2186-ux/nisarali2186-ux/blob/main/projects/benign-recording.md), the first part of a paper now under review at the International Journal of Network Management (Wiley). It tests how well alert thresholds keep to a false-alarm budget. Code and result tables are public.
- **Also new:** [Federated intrusion detection for the Internet of Things under poisoning attacks, label skew, and label errors](https://github.com/nisarali2186-ux/federated-iot-ids), under review at Security and Privacy (Wiley). Code, data and all 410 run results are public.
- **Paper to read:** [Bounding Stale Access After Revocation During Authorization Service Outages](https://github.com/nisarali2186-ux/nisarali2186-ux/blob/main/papers/Revocation-Bounds.pdf) (author preprint, 10 pages).
- **Something to run:** [SmartOps Demo](https://github.com/nisarali2186-ux/smartops-demo), a complete monitoring stack with synthetic data.

---

## Research

### Papers under review

| Paper | What I found | Status | Open material |
|---|---|---|---|
| **How long should a benign recording be?** False-alarm budgets in network intrusion detection under bursty traffic | At 229 institutions over 40 weeks, a certified alert threshold broke its 5% false-alarm budget in 32% of deployments (goal: 10%). Aiming at half the budget cut this to 3–9%, at some cost in detection. | Extended version, *Keeping a false-alarm budget in network intrusion detection: recording length, stricter targets, and online thresholds under bursty traffic*, submitted to the International Journal of Network Management (Wiley), Dec 2026 | [Code and results](https://github.com/nisarali2186-ux/nisarali2186-ux/tree/main/research/benign-recording) · [Project](https://github.com/nisarali2186-ux/nisarali2186-ux/blob/main/projects/benign-recording.md) |
| **Federated intrusion detection for the Internet of Things under poisoning attacks, label skew, and label errors** | With 20% malicious sites, macro-F1 fell by at most 1.0 point, while standard averaging (FedAvg) collapsed. Without attackers, a simpler method did about as well. | Submitted to Security and Privacy (Wiley), Dec 2026 | [Code, data and 410 runs](https://github.com/nisarali2186-ux/federated-iot-ids) |
| **Bounding Stale Access After Revocation During Authorization Service Outages** | Two gateways with the same outage and denial rates can still allow different amounts of access after a permission is revoked. | Submitted to the Journal of Network and Systems Management, Dec 2026 | [Preprint PDF](https://github.com/nisarali2186-ux/nisarali2186-ux/blob/main/papers/Revocation-Bounds.pdf) · [Project](https://github.com/nisarali2186-ux/revocation-bounds) |
| **EAGLE-SDN**: entropy-guided multipath control for DDoS-resilient SDN | Studied in 10,200 fluid-model simulation runs, not on live switches. | Submitted to a journal, Dec 2026 | [Code](https://github.com/nisarali2186-ux/eagle-sdn-v2) · [Re-run report](https://github.com/nisarali2186-ux/eagle-sdn-v2/blob/main/VERIFICATION.md) · [DOI](https://doi.org/10.5281/zenodo.25393979) |
| **ZTFire-OSS**: open-source zero-trust microsegmentation | On 480,000 synthetic requests, zero trust allowed 7.48% of unauthorised requests, and 4.54% with signature checks. These figures come from the public reconstruction. | MS thesis completed 2026 · submitted to a journal, Dec 2026 | [Code](https://github.com/nisarali2186-ux/ztfire-oss) · [Benchmark](https://github.com/nisarali2186-ux/ztfire-oss/tree/main/evidence) |
| **SAT-HOPE**: explainable contextual-bandit handover for LEO satellite networks | Results are not public yet. | Submitted to IEEE ICC 2027, Aug 2026 | [Summary](https://github.com/nisarali2186-ux/nisarali2186-ux/blob/main/projects/sat-hope.md) |
| **ORBIT-X**: explainable contextual-bandit routing for LEO satellite networks | Results are not public yet. | Submitted to a journal, Aug 2026 | [Summary](https://github.com/nisarali2186-ux/nisarali2186-ux/blob/main/projects/orbit-x.md) |

*Submitted* means sent to the journal or conference. None of these submissions has been accepted yet.

<p align="center"><a href="https://github.com/nisarali2186-ux/federated-iot-ids"><img src="https://raw.githubusercontent.com/nisarali2186-ux/federated-iot-ids/main/experiment/results/robustness_two_datasets.png" width="90%" alt="Macro-F1 of five federated intrusion detection methods on two datasets, with no attack, label flipping and model poisoning. The proposed method keeps its score under attack."></a></p>
<p align="center"><em>Federated intrusion detection under attack: the new method keeps its score on both datasets, while averaging methods collapse. Bars are 95% confidence intervals over 10 seeds.</em></p>

### Other studies

- [**TRACE-IDS**](https://github.com/nisarali2186-ux/nisarali2186-ux/blob/main/projects/trace-ids.md): flow-based intrusion detection. Study completed, summary only.
- [**pfSense monitoring analysis**](https://github.com/nisarali2186-ux/nisarali2186-ux/blob/main/projects/pfsense-monitoring-analysis.md): what long-term firewall exports can and cannot tell you.

### Citable outputs

- Ali, N. (2026). *Bounding Stale Access After Revocation During Authorization Service Outages* [Author preprint]. [PDF](https://github.com/nisarali2186-ux/revocation-bounds/blob/main/Revocation-Bounds.pdf).
- Ali, N. (2026). *Code and results for: How long should a benign recording be? False-alarm budgets in network intrusion detection under bursty traffic* [Software]. [GitHub](https://github.com/nisarali2186-ux/nisarali2186-ux/tree/main/research/benign-recording).
- Ali, N. (2026). *Code and results for: Federated intrusion detection for the Internet of Things under poisoning attacks, label skew, and label errors* [Software]. [GitHub](https://github.com/nisarali2186-ux/federated-iot-ids).
- Ali, N. (2026). *EAGLE-SDN v2: code and results for a transparent entropy-guided multipath control loop for DDoS-resilient software-defined networks* (v2.0.0) [Software]. Zenodo. [doi:10.5281/zenodo.25393979](https://doi.org/10.5281/zenodo.25393979).
- Ali, N. (2026). *Code and results for: Unified Evaluation of Non-IID Skew, Poisoning, and Communication Cost in Lightweight Federated Intrusion Detection for IoT Edge Networks* (v1) [Software]. Zenodo. [doi:10.5281/zenodo.25369474](https://doi.org/10.5281/zenodo.25369474). First version of the federated study.

**Research interests:** zero-trust architecture · software-defined networking ·
IoT and edge security · intrusion detection · network telemetry and resilience ·
non-terrestrial networks · reproducible systems evaluation.

## Engineering projects

| Project | What it shows |
|---|---|
| [**SmartOps Demo**](https://github.com/nisarali2186-ux/smartops-demo) | Monitor synthetic database metrics and endpoint availability with Prometheus, Grafana, Alertmanager and Blackbox Exporter. Includes tests and a preconfigured dashboard. |
| [**ZTFire-OSS reference engine**](https://github.com/nisarali2186-ux/ztfire-oss) | [Compare four policies on 480,000 synthetic requests](https://github.com/nisarali2186-ux/ztfire-oss/tree/main/evidence) across 20 seeds. Includes raw counts, timings, reproduction commands and 22 automated tests in the project. |
| [Oracle & enterprise systems](https://github.com/nisarali2186-ux/nisarali2186-ux/blob/main/projects/oracle-enterprise-systems.md) | Oracle Database 19c, Forms/Reports 12c with WebLogic, Linux and Windows Server operations. |
| [Sindhi language chatbot](https://github.com/nisarali2186-ux/nisarali2186-ux/blob/main/projects/sindhi-chatbot.md) | Academic NLP project (2024). |

<p align="center"><img src="https://raw.githubusercontent.com/nisarali2186-ux/smartops-demo/main/docs/screenshots/grafana-overview.png" width="85%" alt="SmartOps demo dashboard with synthetic data"></p>

## Experience

**Network Administrator Engineer — Microlinks (Pvt.) Limited** · Aug 2023 – present
- Manage enterprise routing, VLANs, VPNs, pfSense firewalls and secure remote access.
- Operate Linux and Windows Server environments and host business applications.
- Maintain Oracle Database 19c and troubleshoot Oracle Forms and Reports 12c on WebLogic.
- Configure Prometheus exporters, Grafana dashboards and infrastructure alerts.
- Automate operations with Python, Bash, PowerShell, PHP and Node.js.

**PTCL — Trainee** · Feb – Mar 2023  
**Radio Pakistan — Intern** · Dec 2021 – Jan 2022

## Education

| Degree | Institution | Completed |
|---|---|---|
| MS Computer Engineering | Sir Syed University of Engineering & Technology (SSUET), Karachi | Sep 2026 |
| B.E. Telecommunication Engineering | Dawood University of Engineering & Technology (DUET), Karachi | Sep 2024 |

MS thesis: *ZTFire-OSS: Prototype Implementation and Performance Assessment of a Zero-Trust Microsegmentation Architecture Using Open-Source Firewall Technologies.*

## Skills

| Area | Tools |
|---|---|
| Networking & security | TCP/IP, routing, VLANs, VPNs, pfSense, firewalls, DNS, TLS |
| Systems | Red Hat / Oracle Linux, Windows Server, Podman, Docker |
| Observability | Prometheus, Grafana, Alertmanager, Node / Blackbox / Oracle exporters |
| Databases & middleware | Oracle Database 19c, SQL, PL/SQL, Oracle Forms & Reports 12c, WebLogic |
| Web infrastructure | Apache, Nginx, PHP-FPM, Redis, HAProxy |
| Programming & research | Python (NumPy, pandas, PyTorch, NetworkX), Bash, PowerShell, Node.js, PHP, LaTeX |

## How this repository is organised

[Browse all project summaries](https://github.com/nisarali2186-ux/nisarali2186-ux/blob/main/projects/README.md)

```
├── smartops-demo/      runnable monitoring demo (synthetic data, tests, CI)
├── ztfire-oss/         zero-trust policy engine and experiment reconstruction (tests, CI)
├── projects/           one page per research or engineering project, with evidence status
├── papers/             public preprint PDFs
├── research/           simulation code, results and citation metadata
└── docs/               portfolio website and audit log
```

No client data, credentials, internal IP addresses or production configuration
are published here. See the [release policy](https://github.com/nisarali2186-ux/nisarali2186-ux/blob/main/projects/release-readiness.md).
