# Remembering complete vote patterns after each closed candle

**Decision: do not promote.** The ability to update on newly realised answers did not identify useful flips of CUT or TWIN. All trials use eight existing nonconstant forecasts, not new price features. The 2022–2026 reserve was not opened.

| BTC horizon | Test rows | Baseline | Online | Frozen memory | Seven-day lag |
|---|---:|---:|---:|---:|---:|
| H+1 | 17,520 | 55.308% | 55.241% | 55.298% | 55.241% |
| J+1 | 731 | 56.317% | 56.317% | 56.317% | 56.317% |

Metrics are balanced accuracy. H+1 online changed **162** decisions: **75** repairs, **87** harms, with pooled lift **−0.067 percentage point** and paired weekly-block 90% interval **[−0.184, +0.049]** (lower endpoint is the one-sided 95% bound). Its lift was negative in both years (−0.094 and −0.042 points). The lagged variant had identical pooled accuracy, not necessarily identical changed rows. J+1 never changed a decision under the predeclared support and likelihood criteria; it is a failure to activate, not evidence that the underlying direction is predictable or unpredictable.

The label becomes available at its own candle close and enters the history only at a subsequent prediction. This tests immediate feedback against frozen and delayed memory with the same prediction bank. A missing 24-hour stretch in the hourly bank is not imputed. Blocks follow observed rows and approximate calendar weeks; none of these research-period intervals is a final generalization claim.

One restrained follow-up, if tested on another chronological lot: compress the vote pattern to a few prespecified families and report eligibility before accuracy. This would test the support problem found at J+1 without simply reducing thresholds until the historical score improves.

[Predeclared protocol](PROTOCOL.md) · [Code](replay.py) · [Full metrics](metrics.json)
