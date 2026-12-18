# Binance and Bitstamp agree on 90.5% of labels, not enough to swap targets

[Protocol frozen](PROTOCOL.md) at `69f24010b483381a1e83ca3eb381c22f9b99603c`. Both sides of the comparison refer to the **same already-finished hour**. On 1,454 matched November/December 2019 closures there are **138 sign disagreements** (9.49%); balanced agreement **90.513%**. The mismatch is not materially one-sided: 73 Binance increases versus Bitstamp non-increases, 65 in the other direction. No Binance ties in this fixture.

| Absolute Binance log move after close | Closures | Mismatches |
|---|---:|---:|
| 0–<5 bp | 192 | 85 (44.27%) |
| 5–<10 bp | 195 | 32 (16.41%) |
| 10–<25 bp | 461 | 21 (4.56%) |
| ≥25 bp | 606 | 0 in this fixture |

**Do not use the Binance series as an exact substitute for frozen Bitstamp labels.** Most disagreements are on small realized moves, but the magnitude is known only after close, so filtering on it would change the target using future information. Zero disagreements above 25 bp here is not a guarantee outside these dates, and exchange and USD/USDT effects cannot be separated from this design.

CUT on the exact matched panel is **58.758% balanced**; it is an actual forecast bank comparison on this small development window, unlike target agreement. No model was fit and no 2020/21 MONITOR or 2022–26 reserve scored. [Aggregates](output.json) matched across two runs; run `python run.py <archive_dir> <hourly_bank.npz>`. SHA-256 source `0a461274978272a5c80d77a65c3a7110164d4e0328d79061ea84708f2ea74359`, output `5b656a403fa4ab967690432c942daf56c4674f5a75f87944ff076269610efc02`.
