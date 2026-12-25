# Protocol, fixed before the full run (25 December 2026)

A pilot on the three IoT sites (one seed, every 20th start, 5% budget) was seen before this file was written. The IoT part is therefore exploratory. The CESNET part has not been looked at and is the confirmation.

**Question.** How long must a recording of normal traffic be before a detection threshold set on it keeps the false-alarm rate of the next period within a budget?

**Miss.** The false-alarm rate of the evaluation period exceeds the budget. Goal: at most 10% of deployments miss (delta = 0.10).

**Rules.** plain (split-conformal quantile), certified (order statistic for independent scores), thinned (certified on one score per minute), iid-pred (prediction bound that assumes independence), block (prediction bound from 8 equal time blocks, t distribution with 7 df). The number of blocks (8) was chosen in the pilot and is not tuned further; 4, 6, 12 and 16 are reported as sensitivity.

**A. Simulation.** Alarm indicators with known dependence (hidden autoregressive level, correlation time 0, 5, 20, 60, 180 min), 2,000 deployments per setting.

**B. IoT sites.** Benign recordings of CICIoT2023, CICIoMT2024 and CIC IIoT 2025 (IoT-PRISM windows). Detectors are trained on the other two sites only: gradient boosting, logistic regression, isolation forest (benign only). 5 seeds. Recording lengths 15, 30, 60, 120, 240, 480 min; budgets 1% and 5%; evaluation 120 min after a 10 min gap; starts every 10 min. Control: the same scores in random order, 4 shuffles per seed.

**C. CESNET-TimeSeries24.** Institutions with at least 95% of 10-minute points present. Score: a causal volume-anomaly score (absolute deviation of log flows, packets and bytes from the median of the same time of day over the previous 7 days, scaled by its median absolute deviation). Recording lengths 1, 2, 4, 8, 16 days... in 10-minute points; evaluation: the next 7 days; budget 5% and 1%; non-overlapping deployments only. There are no attack labels, so only false alarms are studied and unlabelled anomalies count as normal traffic.

**Confirmation criteria (C, 5% budget, 14-day recording).**
C1. certified misses in more than 10% of deployments (lower 95% bound, institutions resampled, above 10%).
C2. block misses less often than certified (95% interval of the difference below 0).
C3. block misses in at most 10% of deployments (upper 95% bound at most 10%).
All three are reported whatever the outcome.
