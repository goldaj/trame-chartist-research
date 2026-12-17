# H+1: the London clock alone did not improve CUT

The [calendar-only protocol](PROTOCOL.md) was frozen at 7050c2237d90a8fad55799166914bf276645e2fa. No fixing prices, trade tape or provider-receipt data were used. All arms evaluated on the matched 8,759 historical 2021 origins after training on 8,758 2020 origins. Each clock marks 365 active origins in each period.

| Rule | Balanced accuracy | Paired change vs CUT | Repairs / harms |
|---|---:|---:|---:|
| CUT | 53.813% | reference | 0 / 0 |
| 17:00 Europe/London | 53.590% | −0.223 pt | 81 / 98 |
| 16:00 UTC | 53.813% | 0.000 pt | 0 / 0 |
| 17:00 UTC | 53.813% | 0.000 pt | 0 / 0 |

London was negative in both half-years (−0.315 and −0.133 pts); paired UTC-week interval [−0.500,+0.032] pts. The fixed-UTC arms did not change any decision. The prespecified criterion fails. A distinctive clock can induce many changes without improving forecasts; this test does not evaluate the value of independently reconstructed venue prices. Reserve closed, no orders.

Replay `python replay.py /path/to/frozen/trame-artifacts`. Outputs are aggregate only.
