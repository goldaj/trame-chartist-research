# BTC J+1: post-close feedback did not improve the two-vote gate

The [frozen protocol](PROTOCOL.md) was committed at `1c6e444a53f2adeff235ad7ae12c1c72570a4d42` before calculation. The replay recovered the 365 calendar origins of the 2020 pilot, 363 evaluation origins of the 2021 replication, and the original expert fit counts (727 / 1,093). The original 2021 boundary excludes January 1 because only 2021 prior-candle input was admitted there; 2020 uses its original prior-year boundary. A combined-clock diagnostic failed the cohort check before scores were computed; it was corrected to reproduce the original clocks, not optimized.

| Rule on the same 363 days | Balanced accuracy | Change vs TWIN | Repairs / harms |
|---|---:|---:|---:|
| TWIN | 55.711% | reference | 0 / 0 |
| Fixed two votes | 56.098% | +0.387 pt | 35 / 34 |
| Online four-cell gate | 55.408% | −0.302 pt | 20 / 21 |
| Frozen four-cell gate | 56.251% | +0.541 pt | 21 / 19 |
| Online shared gate | 56.098% | +0.387 pt | 35 / 34 |

The four-cell gate used revealed outcomes strictly before the prediction origin and tracked eligible opportunities even when it did not flip. It changed 41 calls, made one more mistake than it corrected, and underperformed its frozen counterpart by 0.843 point. Its paired UTC-week interval versus TWIN was [−3.802,+2.997] points; both the frozen and two-vote comparators also have intervals spanning zero. The first and second half effects of the online four-cell gate were −1.111 and +0.484 points. The online shared rule changed exactly the same 69 decisions as the fixed two-vote rule.

This is a negative exploratory result for this feedback gate, not evidence against all online learning. No model is promoted, no parameters were retuned, and the 2022–2026 reserve remained closed. Replay via `python replay.py <pinned-script-directory> <local-bitstamp-and-twin-corpus>`. It releases aggregate results only.
