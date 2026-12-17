# Hourly forecast trajectories did not improve BTC J+1

| Gate | Balanced accuracy | Repairs / harms vs TWIN |
|---|---:|---:|
| Unchanged TWIN | 56.33% | 0 / 0 |
| Daily prediction margins only | 53.18% | 69 / 79 |
| Unordered hourly forecast summary | 52.68% | 65 / 82 |
| Ordered hourly trajectory | 52.50% | 64 / 83 |

The order feature loses 0.18 points to its unordered control (paired interval −1.23 to +0.95 points) and 3.83 points to unchanged TWIN (−6.91 to −0.80). It loses to TWIN in both years. There were 1,093 train and 729 monitor days (293 and 235 switchable disagreements). Within each example the 24 hourly forecasts were already issued at the daily origin and no realized hourly labels were features. The full hourly forecast grid is unavailable for four daily targets (UTC close 2017-01-01, 2017-01-02, 2020-04-27 and 2020-04-28). The same four are excluded for every arm. The combined gate is not retained and there is no evidence for the 60% goal.

## Reproduction and integrity

The scratch input banks were lost on one cloud attachment and restored from the pinned Bitstamp sources and public TRAME code. All eleven downloaded components matched the frozen Git blob and length metadata; the price readers stop at their pre-2022 cutoff. CUT/min15 reproduced the pinned NPZ byte-for-byte. The rebuilt daily NPZ has a different container hash, but the complete ordered prediction array fingerprint **9b43ac67…** is identical to the one published in [the TWIN benchmark](../20261206_s3r_d1_twin/metrics.json). The replay verifies that fingerprint when the legacy daily container hash does not match. This relaxes the container check only, not the underlying arrays or the preregistered split or model. No reserve selection/validation, no transaction and no PnL.

[Preregistration](PREREG.md) · [Code](pilot.py) · [Metrics](metrics.json).
