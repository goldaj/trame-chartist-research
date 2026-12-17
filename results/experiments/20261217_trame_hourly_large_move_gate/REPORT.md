# The hourly risk gate detects large moves, not their direction

The [frozen protocol](PROTOCOL.md) used 2017–2019 for all parameters and 17,520 2020–2021 monitor hours. A large move means the next absolute close-to-close return exceeds about **0.83%**, the existing TRAIN cutoff. All direction labels were independently checked against the minute aggregation. No decision was switched.

| Magnitude model | AUC | Brier loss | Flagged | Large among flagged | Large-move recall | CUT direction on flagged |
|---|---:|---:|---:|---:|---:|---:|
| TRAIN rate only | 0.500 | 0.1505 | — | — | — | — |
| Prior-hour absolute return | 0.643 | 0.1431 | 1,358 | 42.05% | 17.69% | 55.12% |
| Range, lagged volatility and relative volume | **0.735** | **0.1339** | 1,006 | **55.67%** | 17.35% | **52.01%** |

The extended model flagged 5.74% of monitor hours, and about 56% of those truly moved by the threshold (vs 18.42% unconditionally). Precision repeated in both years (55.32% and 55.83%); AUC improved against the lag witness in both years. In the flagged context CUT direction is **54.74% vs 56.83%** for all of 2020, and **50.68% vs 53.81%** in 2021. Thus the available context identifies some harder directional periods even though it catches only about one in six true large moves.

**Next use:** the model predicts magnitude, not direction. Preserve the existing direction target and nominate a separate specialist only if it repairs errors consistently on a chronologically fitted flagged subset. Inverting CUT just because the gate is active is not justified (CUT still scored 52.01% on the flagged subset). No direction lift, 60% achievement, statistical-confirmation claim, or reserve access. [Runner and input hash](run.py), [annual counts and scores](metrics.json).
