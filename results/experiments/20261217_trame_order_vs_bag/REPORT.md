# Minute order: better than shuffled on J+1, not better than simple references

The actual sequence of minute returns did not improve CUT/TWIN or reliably beat the same return bag. One useful distinction: on J+1 the true order does beat randomly shuffled order, but that is not an increase versus doing without these order features.

| BTC horizon | Matched rows | Unchanged reference | Reference refit | Return bag | Bag + actual order | Bag + shuffled order |
|---|---:|---:|---:|---:|---:|---:|
| H+1 | 17,520 | 55.308% | 55.308% | 54.449% | 54.406% | 54.481% |
| J+1 | 731 | 56.317% | 55.722% | 55.324% | 55.266% | 51.745% |

* **H+1:** actual order changes 927 decisions versus CUT (383 repairs, 544 harms). Its incremental lift over the bag is −0.043 percentage point, paired weekly-block 90% interval [−0.243,+0.147]. Versus shuffled it is −0.074 point, with an interval crossing zero.
* **J+1:** actual order beats shuffled by **+3.521 points** [ +1.182, +5.826 ], with a positive sign in both years. But versus the bag the pooled difference is **−0.058 point** [−2.085,+1.990], with opposite signs in the two years, and actual order is −1.051 points vs unchanged TWIN. Shuffling makes these added variables worse; outperforming that negative control is not enough to promote them.

All joins end the last minute path at the forecast origin. Every retained BTC row on the two research years had a fully contiguous minute path; missing forecast timestamps were never inserted. Permuting returns within an already-closed candle preserves the count, drift, and realized variation. This is a fixed exploratory control, not a simulator of price paths. The 2022–2026 reserve remains closed.

[Predeclared protocol](PROTOCOL.md) · [Code](replay.py) · [Metrics and input hashes](metrics.json)
