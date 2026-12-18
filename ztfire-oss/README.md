# ZTFire-OSS — Zero-Trust Policy Engine (Reference Implementation)

**Status:** New, independently written reference prototype. It is not the recovered source code used in the original thesis experiments and does not claim to reproduce the thesis results.

ZTFire-OSS explores contextual, least-privilege access decisions for segmented network resources. This repository provides a small, testable policy engine and deterministic synthetic benchmark to establish a reproducible code baseline.

## Features

- Default-deny policy evaluation.
- Identity, role, device posture, MFA, network zone, resource sensitivity, and risk inputs.
- Explicit, explainable allow/deny reasons.
- No network access, firewall mutation, packet inspection, or production integrations.
- Synthetic benchmark data only.

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest -q
python -m ztfire.benchmark --requests 10000 --seed 42 --output results/benchmark.json
```

Python 3.10+ is required.

## Security boundary

This is a policy-decision demonstration, not a firewall, VPN gateway, identity provider, or production authorization service. Do not connect it to client systems or use it to enforce access without threat modelling, independent security review, integration testing, and operational controls.

## Continuous integration

GitHub Actions runs the pytest suite and a deterministic 10,000-request synthetic benchmark on changes to this directory. The benchmark JSON is retained as a workflow artifact. A successful CI run verifies this reference implementation only; it does not reproduce the thesis experiments.

## Reproducibility

The benchmark generates synthetic requests with a fixed seed. Results describe this local Python policy evaluator only; they are not network throughput, firewall performance, or the original thesis's reported results.

## Project relationship

The original M.Sc. thesis describes a broader architecture involving identity, segmentation, secure transport, inspection, and monitoring. This repository is an independently authored reference implementation pending recovery and verification of the original thesis source and raw experiment artifacts.

## License

MIT for the original code in this repository. Third-party components and datasets are not bundled.
