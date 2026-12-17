# BTC H+1: alternating minute streams did not change a decision

The [frozen protocol](PROTOCOL.md) was written before execution at `e788b9e8d90f644a7fd72f331285ebf4250e8617`. The two streams alternate within the same fully completed Bitstamp hour; the token is symmetric under labelling those streams odd/even or even/odd. Imbalance is the absolute difference of their signed cumulative log moves divided by total absolute minute variation. The weaker stream contributes its sign agreement with the hour, zero on ties.

Fit-only terciles and conditional tables used 8,758 hourly TRAIN origins in 2020. All three 2021 historical MONITOR arms used the same 8,759 origins. **All scored exactly CUT's 53.813% balanced accuracy** with zero changed calls: the interleaved token, the analogous chronological two-half token, and the hour-sign-only control. Thus there were no repairs or introduced errors under this frozen trigger. The paired interval is exactly zero because every forecast was identical to CUT, not because the representation was proven useless in all settings.

No retuning, no reserve, no transactions. Replay via `python replay.py /path/to/frozen/trame-artifacts`; it emits aggregate metrics and source hashes only.
