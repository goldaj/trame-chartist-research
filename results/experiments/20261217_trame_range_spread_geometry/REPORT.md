# Adjacent high–low range geometry does not beat CUT or TWIN

[Protocol frozen before execution](PROTOCOL.md). Fit on 2017–2019; test 2020–2021 only. Two fully closed contiguous candles supplied features at each forecast origin. Both arms used the same target and horizons. No reserve data were read. The alpha formula reduces to (hypot(r1,r2)−joined log range)/(sqrt(2)−1), so it records the overlap/extension of the price intervals. It is not a measurement of tradeable spread.

| Input added to fixed baseline log odds | H+1 (17,520) | J+1 (731) |
|---|---:|---:|
| None | CUT 55.308% | TWIN 56.317% |
| Two ranges and signs | 55.021% | 51.499% |
| Plus signed alpha | 55.031% | 51.272% |
| Plus alpha clipped at zero | 55.061% | 51.649% |

Every challenger is below its unchanged reference in both monitor years. Clipped alpha somewhat offsets the loss versus the range-plus-sign control (+0.040 pp H+1, +0.150 pp J+1); it still loses **0.247 pp at H+1** (paired interval −0.574 to +0.076, 509 repairs and 532 harms) and **4.668 pp at J+1** (paired interval −7.965 to −1.114, 125 repairs and 136 harms). The score is balanced by outcome class, not raw net correct count. Alpha was positive on about two thirds of both monitor panels. The proxy uses trade-derived OHLC and does not qualify as independent order-book information.

Do not promote. Reproduce with `OPENBLAS_NUM_THREADS=1 python pilot.py /path/to/forecast-bank-root`. Code validates both forecast-bank hashes and only loads six annual minute files (2016 warmup through 2021). No raw prices or per-origin forecasts are published. Runner SHA-256 `f6575f28fff79f4db30ba1f4603efafea8816eaac89ada8ffba9854016a46c55`; metrics `d4cb447613353ca38d1890d21d15d4e9ec99925094a524d701d705855f220cd8`.
