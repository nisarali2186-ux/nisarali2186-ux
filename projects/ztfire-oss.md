# ZTFire-OSS — Zero-Trust Microsegmentation

**Category:** Network security research and prototype  
**Context:** M.Sc. thesis, Computer Engineering (Computer Networks)  
**Status:** Thesis/prototype completed; publication and artifact release require final rights, source, and reproducibility checks.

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

## Reproducibility status

The project records identify a thesis and manuscript, but the complete retained source tree, raw data, execution environment, and experiment seeds have not been deposited in this GitHub repository. Add them only after verifying that the released files reproduce the reported results and contain no secrets.

## Security and licensing

No live firewall rules, keys, VPN configurations, credentials, or real network identifiers belong in this repository. Component trademarks remain the property of their respective owners.
