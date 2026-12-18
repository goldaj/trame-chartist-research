# Same-quote Coinbase does not materially improve hourly label identity

[Protocol frozen](PROTOCOL.md) at `f1a111c65f1a56a90d4f4d49bb1a2b3d57c00ac0`. Coinbase returned 169 hourly records per request including one out-of-window entry per request; the 168 in-window opens in each are unique and complete. Triple-aligned observations require two consecutive Binance and Coinbase closes and the fixed Bitstamp target label. There are 329 eligible hours.

| Window | Matched hours | Binance USDT disagrees with Bitstamp USD | Coinbase USD disagrees with Bitstamp USD | Both disagree |
|---|---:|---:|---:|---:|
| Nov 11–18 | 162 | 12 | 12 | 6 |
| Dec 9–16 | 167 | 21 | 20 | 14 |
| Combined | 329 | 33 (10.03%) | 32 (9.73%) | 20 |

The same-quote venue produces only one fewer disagreement. In paired terms there are **13 Binance-only** and **12 Coinbase-only** mismatches against Bitstamp, so mismatches are not confined to the USDT quote. Both sources differ from each other on 25 already-finished hourly directions. This small panel cannot identify the cause of the differences or justify replacing frozen labels with either external source. No forecasts, orders, receipt-time claims or reserve access.

Reproduce `python run.py <binance_archive_dir> <coinbase_json_dir> <hourly_bank.npz>`; use native Coinbase `BTC-USD/candles?granularity=3600&start=...&end=...` on the two UTC bounds in protocol, save as `Nov.json` and `Dec.json`. Two [aggregate outputs](output.json) matched. Source SHA-256 `63f20ea9a4b9063f276be492193e053612c6da105ca3fcbe675aeace9ad0c543`; output `b36381e910fdd7a0e67b459fc823ea1eb55d45149b48ae86250ccf6b9de03f0f`.
