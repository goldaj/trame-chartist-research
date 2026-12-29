# World J+1 · Historical target-peer directional reliability fails matched controls

[Protocol](PROTOCOL.md) · [Code](run.py) · [Metrics](metrics.json). Preregistration commit `34730b368959fa1a23e01a5f6c0964c4971a5be0` precedes calculation. Same 16 pinned SHA, 456/456 parent BA exact, 64 new scores, 520 evaluations/replays. 6,344 parent fixtures and 188 prefixes, 283 new exact rational/permutation fixtures and 188 additional causal prefixes. Two complete runs 11.554 s and 11.310 s, raw replay output SHA-256 `22895db4337cdfe056deb64699d5dd92b04405631feb791bcb59b83c618b31f0`; exact byte equality, published metrics JSON reserialized. Same supports and targets as parent.

| Target and period | LAST | Forward 7 | Same 7 | Rotated 7 | Stale 7 | Forward 21 | Same 21 | Rotated 21 | Stale 21 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC 2019 | 51.005% | 49.425% | 49.026% | 51.303% | 50.439% | 47.763% | 52.251% | 48.909% | 51.020% |
| BTC 2020–21 | 57.362% | 57.543% | 57.500% | 56.091% | 56.213% | 56.565% | 57.926% | 56.290% | 57.316% |
| ETH 2019 | 56.510% | 55.011% | 54.669% | 54.981% | 54.070% | 55.120% | 53.777% | 55.766% | 53.728% |
| ETH 2020–21 | 55.271% | 57.896% | 56.625% | 56.405% | 56.722% | 56.141% | 55.768% | 56.570% | 56.694% |
| XRP 2019 | 58.100% | 58.643% | 57.986% | 58.793% | 59.600% | 56.697% | 54.578% | 57.089% | 56.554% |
| XRP 2020–21 | 56.684% | 55.457% | 56.524% | 56.150% | 54.488% | 55.031% | 56.394% | 55.727% | 53.665% |
| LTC 2019 | 53.709% | 54.767% | 55.068% | 56.734% | 53.941% | 52.868% | 55.360% | 55.548% | 52.620% |
| LTC 2020–21 | 53.245% | 51.083% | 51.265% | 50.760% | 52.280% | 53.199% | 52.391% | 53.248% | 53.008% |

### Meaning of the largest gains

- BTC 2020–21: REL7-FORWARD 57.543% versus LAST 57.362%, lower paired −2.342 pp. Class 0 repairs/damages 40/7, class 1 13/51. Lower versus COUNT −1.373, BODY −3.372 and VOL −1.809 pp; versus same-date −1.468, cyclic rank rotation 0.000 and stale −0.439. REL21-FORWARD 56.565%. 117 / 144 / 155 code differences for same-date / rotate / stale relative to 7-day forward, but no robust directional gain, and 2019 forward 49.425% vs LAST 51.005%.
- ETH 2020–21 REL7-FORWARD 57.896% vs LAST 55.271%; lower paired +0.281 pp, absolute lower 55.179%, class 0 33R/19D and class 1 40R/36D. However paired lower against COUNT −0.961, BODY −1.180, VOL −2.184; same-date −1.007, rotate −0.376, stale −0.908 pp. The only 1/64 positive lower bound against LAST fails all matched controls, and does not transport to 2019 (55.011% vs LAST 56.510%).
- XRP 2019 stale7 59.600% is the highest new nominal score, still below 60 and lower gain vs LAST −2.863 pp. No prospective confirmation.

**0/64 lower bounds positive against both LAST and COUNT; 0/64 controlled improvements; 0/64 nominal or absolute lower ≥60%.** There is no validated gain from weighting peer signs by their own immediately available historical success in this construction. The BTC class-asymmetric correction pattern persists; a local aggregate may rank one peer higher without isolating the right overrides. Do not select w from these results; current same-time, rotation, stale-witness comparisons do not support the proposed forward alignment. No new data, no reserve, no promotion.

Replay with `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python run.py <BTC2018-19> <BTC2020-21> <ETH2018-19> <ETH2020-21> <XRP> <LTC>`. Code and aggregate metrics only.
