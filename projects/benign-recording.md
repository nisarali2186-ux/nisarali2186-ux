# How long should a benign recording be?

**Full title:** How long should a benign recording be? False-alarm budgets in network intrusion detection under bursty traffic

**Category:** Intrusion detection, network monitoring

**Status:** an extended version, *"Keeping a false-alarm budget in network intrusion detection: recording length, stricter targets, and online thresholds under bursty traffic"*, was submitted to the International Journal of Network Management (Wiley) on 30 December 2026; under review. This page covers the first study. Not accepted or published. The manuscript is not posted here.

**[Open the code, protocol and result tables](../research/benign-recording)**

## Question

Operators often record normal traffic at a site and set the alert threshold from it. How long must that recording be before false alarms stay within a budget?

## Main results

Share of deployments that exceeded a 5% false-alarm budget in the following week. 229 institutions of the Czech national research network, 40 weeks. The goal is at most 10%.

| Rule | 7-day recording | 14-day recording | 28-day recording |
|---|---|---|---|
| Certified threshold (assumes independent records) | 37.9% | 32.2% | 24.3% |
| Prediction bound from eight time blocks | 24.9% | 16.7% | 7.2% |
| Certified, aimed at half the budget (chosen after seeing results) | 8.9% | 6.3% | 2.6% |

![Share of deployments over budget by recording length, in real time order and shuffled](../docs/assets/benign-recording.png)

- With a 14-day recording, a rule that assumes independence failed in 28.1% of deployments in real time order and in 10.4% after the same scores were shuffled. Only the time order differs, so traffic bursts explain the failures.
- **Practical advice:** record at least one full week, aim at half the budget, and test in time order.

## What did not work

- One of three criteria fixed in advance was not met: the block rule failed in 16.7% of deployments at 14 days, not 10% or less.
- On the large dataset the block rule was no better than simply using a stricter target.
- At three IoT test sites, aiming at half the budget lowered attack recall by about six points (67.3% to 61.1%, four-hour recording).
- Failures cluster in the same weeks at most institutions. No rule based on past traffic removed this, so alarms still need monitoring.

The 40-week part uses a simple traffic-volume monitor and has no attack labels, so it measures false alarms, not detection.

Claude (Anthropic) was used to help design the study, write and run the code, and analyze the results.
