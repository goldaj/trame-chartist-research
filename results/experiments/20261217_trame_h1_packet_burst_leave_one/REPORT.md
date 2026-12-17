# BTC H+1: removing the largest packet did not improve direction

The [frozen protocol](PROTOCOL.md) was committed at `fb3a6d0adf9b84bf8a7b2e429d5b947807873ad5`. Each input was a fully completed Bitstamp hour cut into twelve fixed minute packets, and the rank bins were fitted on 8,758 2020 TRAIN origins. The 2021 historical MONITOR contained the same 8,759 origins for all rows.

| Rule | Balanced accuracy | Paired change | Repairs / harms |
|---|---:|---:|---:|
| CUT | 53.813% | reference | 0 / 0 |
| Sign only | 53.813% | 0.000 pt | 0 / 0 |
| Sign plus ordinary efficiency | 53.813% | 0.000 pt | 0 / 0 |
| Sign plus the two leave-one-packet ratios | 53.360% | −0.453 pt | 307 / 345 |

Both half-years were negative for the primary arm (−0.157 and −0.742 points), with paired UTC-week interval [−1.014,+0.117] points. More activated decisions did not produce more repairs than harms. We did not tune the bins, approve a forecast, use the reserve or place a trade.

Replay: `python replay.py /path/to/frozen/trame-artifacts`. The output gives the source hashes, fixed cohort sizes, fit-only terciles and aggregate scores.
