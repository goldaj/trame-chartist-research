# Native Bitstamp hourly closes reproduce all 334 frozen labels on these dates

[Protocol frozen](PROTOCOL.md) at `18fc4f64380eef893a897236ee35efbaa58bbcc8`. November 11–18 and December 9–16, 2019: each official BTC/USD request returned exactly 168 valid and unique open-hour records. Consecutive closes reproduce the frozen H+1 strict direction **334/334** across these windows.

| Restricted same 330 closures | Matches | Agreement |
|---|---:|---:|
| Native sign one hour earlier | 130 | 39.394% |
| Correct target-clock mapping | 330 | 100.000% |
| Native sign one hour later | 131 | 39.697% |

This confirms the chosen open-to-close mapping on these windows and gives a same-venue, bounded fallback for future historical verification. It contrasts with the ~10% mismatches from outside venues. It does not show that all dates will match or certify a historical real-time receipt; the shifted signs are retrospective falsifiers, not proposed forecast inputs or new evidence of an exploitable pattern.

Reproduce `python run.py <native_json_dir> <hourly_bank.npz>` with public BTC/USD OHLC step 3600, limit 168, Unix start on the first date and inclusive end at the last date 23:59:59 UTC (save `Nov.json` and `Dec.json`). Two [aggregate outputs](output.json) matched. Source SHA-256 `9c3c8cc7679a2e54c6696a38570d64ff607f687a93bc9b5ff12ac60bb6bebd5c`, output `a6084e733bedb754b4afd7201339fed4864111134824acd77f4aa58904118ff4`. No price rows, new fit, 2020/21 MONITOR scoring or 2022–26 reserve data.
