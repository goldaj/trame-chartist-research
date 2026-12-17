# Open interest does not improve the sampled H+1 gate

**Retrospective result only; no gain on CUT.** Followed the [frozen protocol](PROTOCOL.md) on 112 checksum-verified Binance archive days (days 1–7 per month, Sep 2020–Dec 2021). No missing daily archives, no conflicting exact hourly timestamp in the selected slots, and gaps were not filled. Timeline: 660 train hours (198 disagreements), 1,974 monitor hours (568 disagreements), 42 monitored days in each 2021 half-year. The 2022–2026 reserve was not opened. Only H+1 was run.

| Same monitor hours | Balanced accuracy | Δ vs CUT | Repairs / harms |
|---|---:|---:|---:|
| CUT | 54.750% | — | — |
| Price-only gate | 53.454% | −1.297 pp | 51 / 76 |
| Add one-hour open-interest quantity change | 53.471% | −1.280 pp | 56 / 81 |
| Add one-hour open-interest notional change | 53.869% | −0.881 pp | 64 / 81 |

The quantity gate loses in both half-years and its paired 95% difference versus CUT is [−2.340, −0.155] points. Against the weaker price-only gate, quantity is +0.017 points with interval [−0.728, +0.780]. Notional also loses to CUT in both halves, with interval [−2.162, +0.409], and its +0.416 points versus the price-only gate are uncertain ([−0.365, +1.278]). Paired intervals resample complete observed days within each half-year. The modest notional comparison does not establish a positioning signal, since the current price may enter the notional conversion and CUT remains better.

The two-hour buffer is a scenario, not a contemporaneous publication receipt. The [source-clock audit](../../../research/macro/20261217_binance_open_interest_duplicate_clock.md) is why these data should not be called an as-known feed. Do not retain or tune these gates on the same monitor. A different feed with time-qualified raw order-flow or positions would be a separate hypothesis.

[Replay](pilot.py) · [aggregate metrics](metrics.json) · [verified collector](collect.py). Original market rows remain private to the computation.
