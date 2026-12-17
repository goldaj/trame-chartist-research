# BTC H+1: minute return–volume alignment did not improve CUT

One fixed test on the 2020–21 monitoring panel, per [protocol](PROTOCOL.md). The last 60 fully closed minute candles are tokenized into 12 five-minute components. The same causal price shape is used in each feature arm; the placebo rotates volume by 30 minutes inside that already completed hour. This tests minute-body/volume alignment, not aggressor side. The 2022–26 reserve was not used.

| Method | Balanced accuracy | 2020 Δ vs CUT (pp) | 2021 Δ vs CUT (pp) | Repairs / harms |
|---|---:|---:|---:|---:|
| CUT | 55.306% | 0 | 0 | 0 / 0 |
| Margins | 55.224% | −0.096 | −0.070 | 160 / 167 |
| Price shape | 55.283% | −0.007 | −0.037 | 408 / 402 |
| Minute volume aligned | 55.239% | −0.209 | +0.076 | 473 / 474 |
| Rotated-volume placebo | 55.173% | −0.337 | +0.070 | 505 / 519 |

The aligned arm trails CUT by 0.067 pp (95% paired week-block interval [−0.416,+0.294]) and price shape by 0.044 pp ([−0.236,+0.149]). Its small +0.066 pp against the rotated placebo is uncertain ([−0.233,+0.377]). The preregistered advance condition fails. The positive 2021 difference alone is not evidence to advance: the rotated arm has a similar 2021 result. This does not test signed trade prints or other independent microstructure sources.

The 26,232 training rows and 17,517 matched monitoring rows include respectively 8,403 and 5,197 CUT/min15 disagreements. Minute-grid UTC checks and the exact label realignment to raw hourly closes passed on every retained row. See [code](pilot.py) and [full metrics and input hashes](metrics.json).
