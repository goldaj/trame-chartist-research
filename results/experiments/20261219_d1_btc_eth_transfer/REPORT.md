# J+1: simple BTC OHLC model transfers to ETH in 2019; richer tokens do not help

[Protocol frozen](PROTOCOL.md) at `40c9c1741e05e91872def21811d44a18b79d0dab`. Fit 356 shared 2018 origins per source, test 364 common 2019 DEV origins per target, with one boundary excluded. Native BTC outcomes match all retained frozen Bitstamp labels exactly. The [public Bitstamp OHLC API](https://www.bitstamp.net/api/#tag/Market-info/operation/GetOhlcData) was date-bounded to 2018–19; only native historical bars were used.

| Target J+1 | Persistence | Own static | Own richer grammar | Other asset static | Other asset richer grammar |
|---|---:|---:|---:|---:|---:|
| BTC/USD | 48.846% | 57.870% | 56.788% | 52.067% from ETH | 52.122% from ETH |
| ETH/USD | 43.345% | 53.488% | 53.222% | **59.647% from BTC** | 56.347% from BTC |

The simple BTC→ETH transfer gains **6.159 points** over own ETH static, with 61 repairs / 42 harms and a paired lower bound of **+2.047 points**. The richer BTC→ETH transfer is poorer and its lower bound is negative (**−0.604**); neither richer arm meets the promotion criterion. ETH→BTC goes the other way: the static transfer loses **5.803 points** versus own BTC static. This is a market-specific, one-directional DEV result; neither independent confirmation nor the 60% BTC target. Do not select or retune widths on this 2019 result. A separately declared, independent ETH transfer replay of the fixed three-feature model is the appropriate next question.

Reproduce with `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py <btc_json_dir> <eth_json_dir> <daily_bank.npz>`. use `step=86400&limit=365` and inclusive UTC query bounds Jan 1 to Dec 31 23:59:59 for each year/market. Two matching [aggregate outputs](output.json); source SHA-256 `c466995409dc55837d737b22a5407ec6f20e2788eb8a8a44825078e53e434942`, output `75f62299c9578547d8805c44e66323cd234d8c588115381f05f43641151f5ca2`. No 2020/21 MONITOR scoring or 2022–26 reserve.
