# H+1 source gate: independent-venue spot BTC/USDT minute archive

Precommitted source qualification only. Official [Binance public-data archive](https://github.com/binance/binance-public-data#k-lines) for spot BTC/USDT, only November and December 2019 monthly one-minute files. Verify publisher checksum, match each file to exactly its advertised UTC month, check contiguous unique 60-second open timestamps and 59,999 ms close offsets, and count only fully closed 60-minute UTC groups. Spot BTC/USDT is an alternate exchange/quote currency, not the Bitstamp USD target; no assumption of independent price moves or stable peg. Compare reported time semantics to official schema and record any missing or irregular minutes. Do not fetch any months in 2022–26; no price-direction result, forecasts or available-at proof from a historical downloadable archive. Preserve hashes and counts only in the public report.

## Archive audit result

Protocol commit: `a2512636e3738d8c59b21cd0fb27e58a15d37030`. Both downloads match their publisher-supplied SHA-256 files exactly. Open times are unique and close offset is **59,999 ms for every row** in both files.

| UTC month | Observed / calendar minutes | Missing | Whole UTC hours with all 60 minutes |
|---|---:|---:|---:|
| [November][1] | 42,937 / 43,200 | 263 | 714 / 720 |
| [December][2] | 44,640 / 44,640 | 0 | 744 / 744 |

November missing opening timestamps occur in three runs (UTC, inclusive): Nov 13 02:00–04:19 (140), Nov 13 05:30–05:32 (3), Nov 25 02:00–03:59 (120). Do not fill or infer prices from these holes. A month-level checksum is not a completeness guarantee. Complete hours are suitable for a later exact market-time pairing; it would still require both venue grids and a conservative information delay. No price values were used, no scored model, no claim of historical public receipt, no access to the 2022–26 reserve.

Reproduce by verifying the supplied checksum for each ZIP, parsing columns 0 and 6 as integer milliseconds, checking whole-month cardinality and counting UTC hour bins with exactly 60 distinct opens. ZIP SHA-256 values:
- November: `6a896c7a603a2c8deb12233e53c3f8fbc2676b8c0b7b85fcf53a3b57fad021d7`
- December: `bb30eef0f17336dccac395b3ff60df077160548485a3230c6fe62387f48fc79a`

[1]: https://data.binance.vision/data/spot/monthly/klines/BTCUSDT/1m/BTCUSDT-1m-2019-11.zip
[2]: https://data.binance.vision/data/spot/monthly/klines/BTCUSDT/1m/BTCUSDT-1m-2019-12.zip
