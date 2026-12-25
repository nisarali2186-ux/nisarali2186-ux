# ZTFire-OSS — Zero-Trust Microsegmentation

**Category:** Network security research and prototype  
**Context:** MS thesis in Computer Engineering, *ZTFire-OSS: Prototype Implementation and Performance Assessment of a Zero-Trust Microsegmentation Architecture Using Open-Source Firewall Technologies*  
**Status:** MS thesis completed (2026); journal manuscript submitted December 2026. Original source archive not yet recovered; an independent reference implementation is published in [the ZTFire-OSS repository](https://github.com/nisarali2186-ux/ztfire-oss).

## Overview

ZTFire-OSS explores a reproducible, open-source zero-trust microsegmentation framework with contextual policy evaluation. The architecture maps identity-aware authorization, least privilege, segmentation, secure transport, threat inspection, and monitoring to open-source components.

The documented design includes a contextual policy service, Keycloak, FreeRADIUS, OPNsense, WireGuard, Suricata, and centralized monitoring.

## Evaluation described in the research

- 24,000 synthetically labelled access requests.
- Comparison across perimeter, microsegmentation, contextual zero-trust, and zero-trust-plus-inspection modes.
- Evaluation of policy decisions, rule lookup, and software-level processing costs.
- Reported results include reduced unauthorized exposure under the tested software scenarios.

## Important interpretation

The reported microbenchmark and in-memory processing values are software measurements. They must not be interpreted as physical firewall throughput or as a guarantee of production performance. Hardware-based and long-duration validation are identified as further work.

## Ground truth in the reconstruction (fixed 18 December 2026)

Earlier versions of the reconstruction checked the same attributes in the zero-trust decision and the synthetic ground truth, so zero-trust recall was 1.0 **by construction**. The ground truth now uses two hidden attributes that no policy can read: the true risk (policies see a noisy estimate, SD 0.10) and a 3% share of sessions with stolen but valid credentials. Both are reconstruction assumptions, not thesis parameters. Regression tests enforce the separation.

With seed 2024 and 24,000 requests, unauthorized exposure is 81.5% (perimeter), 27.8% (microsegmentation), 7.4% (zero trust) and 4.6% (zero trust + IPS), and zero-trust recall is 0.929. These are reconstruction outputs on synthetic data and must not be cited as thesis results.

## Multi-seed comparison

The [20-seed benchmark](https://github.com/nisarali2186-ux/ztfire-oss/tree/main/evidence) extends the single-seed example above. Across 480,000 synthetic requests, zero trust allowed 7.48% of unauthorised requests. Adding signature checks lowered this to 4.54% and increased median processing time from 227 to 576 ns per decision on the test host. The generator uses the filter’s signature list, so the improvement depends on that assumption.

## Reproducibility status

The project records identify a thesis and manuscript, but the complete retained source tree, raw data, execution environment, and experiment seeds have not been deposited in this GitHub repository. Add them only after verifying that the released files reproduce the reported results and contain no secrets.

## Security and licensing

No live firewall rules, keys, VPN configurations, credentials, or real network identifiers belong in this repository. Component trademarks remain the property of their respective owners.
