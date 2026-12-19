# Bounding Stale Access After Revocation During Authorization Service Outages

**Nisar Ali** · [ORCID](https://orcid.org/0009-0003-2308-8041) · December 2026

[Read the full paper (PDF, 10 pages)](https://github.com/nisarali2186-ux/nisarali2186-ux/blob/main/papers/Revocation-Bounds.pdf)

**Author preprint.** Submitted to the *Journal of Network and Systems Management*. This version has not been peer reviewed or accepted for publication.

## Research question

Can two gateways report the same number of outages, failed checks and legitimate denials yet allow different amounts of access after a permission is revoked?

The paper derives the smallest and largest possible mean number of stale approvals for a specified cache policy. A gateway can calculate the mean for uniformly timed revocations by accumulating the age of each reused permission.

## Results and scope

| Test | Finding | Where to look |
|---|---|---|
| Two constructed schedules of 6,000 requests each | Both had 20% failed checks and 5% legitimate denials. Mean stale approvals per uniformly timed revocation were 0.301 and 0.450. | Table 1, p. 5 |
| Revocation at outage onset | Both schedules averaged three stale approvals. The timing assumption matters. | Section 5, p. 5 |
| 720 IPv4 and IPv6 loopback trials | Adding a six-round lease to targeted closure prevented 90 stale operations at the cost of 180 missed valid operations under the tested reconnection rule. | Table 4, p. 8 |

The 157 office firewall observations were used to select workload sizes. The revocation tests ran on local sockets with programmed delays. They do not measure production pfSense enforcement latency.

The PDF includes the research methods, AI disclosure and limitations. The separate replication archive submitted to the journal is outside this public release.

## Suggested citation

Ali, N. (2026). *Bounding Stale Access After Revocation During Authorization Service Outages* [Preprint]. [GitHub](https://github.com/nisarali2186-ux/nisarali2186-ux/blob/main/projects/revocation-bounds.md).

[Back to the research portfolio](https://github.com/nisarali2186-ux/nisarali2186-ux/blob/main/README.md#research)
