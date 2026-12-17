# Regional implied risk: no improvement over either BTC baseline

[Predeclared](PROTOCOL.md) same-panel out-of-training pilot, using Cboe VXEEM/VXEFA relative implied volatility with a VIX control. Cboe observations were at least two UTC calendar days old at each prediction origin. Data are retrospective publisher closes; the reserve stayed closed.

| Horizon | Monitoring | Frozen | Margin only | VIX only | Regional | Regional repairs/harms |
|---|---:|---:|---:|---:|---:|---:|
| H+1 | 17,520 hours | 55.308% CUT | 55.221% | 55.157% | 55.218% | 77/90 |
| J+1 | 731 days | 56.317% TWIN | 53.249% | 55.091% | 54.840% | 51/53 |

At H+1, the regional features beat the VIX-only arm by +0.061 pp (paired 95% interval [−0.051,+0.164]) but lose to CUT by −0.090 pp, with negative point estimates in both test years. They also fall slightly short of margin-only. At J+1 they trail TWIN by −1.477 pp ([−4.127,+1.009]) and VIX-only by −0.251 pp ([−1.274,+0.805]); the sign against VIX changes between years. Neither preregistered advance condition passes.

Sources: [VXEEM](https://cdn-api.cboe.com/api/global/us_indices/daily_prices/VXEEM_History.csv), [VXEFA](https://cdn-api.cboe.com/api/global/us_indices/daily_prices/VXEFA_History.csv), [VIX](https://cdn-api.cboe.com/api/global/us_indices/daily_prices/VIX_History.csv). [Reproduction code](pilot.py) and [input fingerprints and full metrics](metrics.json), no raw series redistributed.
