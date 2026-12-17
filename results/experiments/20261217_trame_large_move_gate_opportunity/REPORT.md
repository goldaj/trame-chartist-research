# Does the hourly large-move gate reveal fixable directional errors?

The separately fitted movement-size gate is locked: train years 2017–2019, 90th percentile training threshold, monitor years 2020–2021. Exactly 17,520 origins are common with CUT. The target direction and pre-close alignment are independently checked against Bitstamp minute bars. The closed 2022–2026 reserve is neither loaded nor used.

On the same origins, the frozen forecast bank supplies seven training-distinct, nonconstant direction votes, excluding CUT and the artificial prior tie control. A **possible repair** is a CUT error on which any alternative disagrees with CUT. A **possible harm** is a CUT hit on which any alternative disagrees. In a binary task, choosing any disagreeing expert makes the same sign flip. No selector is fitted. The same-count previous-move comparator ranks monitor risk retrospectively by year to match support; it is a descriptive counterfactual, not a deployable forecast.

| Region | Origins | CUT errors | Possible repairs | Possible harms | Maximum absolute BA lift |
|---|---:|---:|---:|---:|---:|
| Gate, 2020 | 329 | 149 | 60 | 68 | +0.683 pp |
| Gate, 2021 | 677 | 333 | 144 | 130 | +1.643 pp |
| Gate, pooled | 1,006 | 482 | 204 | 198 | +1.163 pp |
| Previous move, equal count pooled | 1,006 | 448 | 75 | 72 | +0.425 pp |
| Outside gate, pooled | 16,514 | 7,348 | 3,283 | 3,797 | +18.739 pp |

The gate finds more repair opportunities than the same-size comparator in both years, but it finds more harms too. Flipping every gated disagreement gives only +0.032 pp pooled, with opposite signs in the two years (−0.096 / +0.159 pp). Even a perfect hindsight selector restricted to this gate and roster caps the pooled result at **56.471%** versus CUT **55.308%**. The gate contains only 204 of the 3,487 reachable errors (5.85%); this isn't a viable route to 60% by itself. Don't optimize a router on the monitor. If pursued as a second-stage filter, require train-only chronological replication with independently sourced specialized votes; retain movement-risk prediction and directional prediction as separate tasks.

Reproduce with `OPENBLAS_NUM_THREADS=1 python audit.py PATH_TO_FORECAST_RECOVERY`. Inputs are the same minute archives and byte-locked forecast bank as the preceding large-move audit; only derived metrics are published.
