# Frozen Bitstamp minute candles: zeros, flat closes and data gaps

This is a data-quality audit, not a directional forecast. Read only the frozen 2018–2021 BTC/USD minute files. No target labels and no reserve were used.

| Year | Expected minute slots missing | Zero-volume minutes | Longest uninterrupted zero-volume run | Flat positive-volume minutes |
|---|---:|---:|---:|---:|
| 2018 | 0 | 19,827 (3.77%) | 16 | 41,043 |
| 2019 | 0 | 17,261 (3.28%) | 72 | 45,078 |
| 2020 | 0 | 8,146 (1.55%) | 287 | 25,586 |
| 2021 | 0 | 3,662 (0.70%) | 97 | 11,302 |

Every zero-volume candle is flat and carries the preceding consecutive close in the observed files. Flat by itself does not identify a zero-volume interval; many positive-volume candles are also flat. Zero-volume minutes can mean no recorded trades in the source or a source interruption; these files alone cannot distinguish the two. The 287-minute run shows that a continuous timestamp grid does not certify fresh price observations.

Practical consequence: when testing minute grammars, keep the target and the origin timestamps identical. Compare a chronological zero-volume mask, its count-only control, and a matched rotation; do not identify no trades by flat prices or simply erase the hours from the test. For a grammar based on active minutes also carry elapsed wall time. Investigate long stale spans before attributing any score to market behavior. See run.py and aggregate metrics.json.
