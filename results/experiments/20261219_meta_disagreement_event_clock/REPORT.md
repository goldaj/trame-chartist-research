# Settled-disagreement clock: small hourly lift, not robust; no daily gain

[Protocol frozen](PROTOCOL.md) at `32e425d68b3544e21a1d937f4363c28e32550221`. 2019 DEV only: 8,760 H+1 and 365 J+1 origins. Exact frozen pre-2022 prediction bank checks passed after private checkpoint recovery. No 2020/21 MONITOR scoring or 2022–26 reserve data. The test inherits the prediction banks' assumptions; it is not an independent prospective replication.

| Variant | H+1 BA | H+1 repairs / harms | J+1 BA | J+1 repairs / harms |
|---|---:|---:|---:|---:|
| Frozen reference | 57.282% | 0 / 0 | 52.500% | 0 / 0 |
| Event clock | 57.395% | 113 / 103 | 51.935% | 1 / 3 |
| Wall clock | 57.279% | 175 / 175 | 51.587% | 6 / 9 |
| Extra seven-period delay | 57.325% | 112 / 108 | 51.919% | 2 / 4 |
| No DEV updates | 57.282% | 0 / 0 | 52.500% | 0 / 0 |

**H+1:** forgetting per informative mistake makes fewer overrides than wall time, but the apparent **+0.113 point** versus CUT has paired lower bound **−0.133 point**. Delaying the labels preserves much of the small point estimate. **J+1:** four event-clock overrides are too sparse and worsen the reference. No promotion or tuning on 2019.

At every origin, only labels strictly before that origin can move state. In a future-answer mutation fixture, all four arm prefixes stay identical. Reproduce `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py hourly.npz daily.npz`; the two [aggregate outputs](output.json) matched byte for byte. Source SHA-256 `10158340cfcb471f0bac8586a4653d660c0eaa4379cf4d7d84d50182d6336426`; output `18f0c0c2f95986f24766c2812dfb1079bc6b6284b0df1cf08fe0c9372b5f5311`.
